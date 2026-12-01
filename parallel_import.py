"""Parallel Blogger importer for Zentra Daily.

The sequential blogger_api_import.py posts ~15 entries/min (one HTTPS
round-trip per post through the egress proxy). This wrapper runs N workers
in parallel over disjoint shards of the remaining entries, each with its
own shard state file, then merges everything back into the shared
import-state.json so a later plain --import still skips what is posted.

Usage:
  python3 parallel_import.py worker <shard> <nshards>   # post one shard
  python3 parallel_import.py merge                       # merge shards into import-state.json
  python3 parallel_import.py reconcile                   # match live blog posts by title,
                                                         # fill any state record missed
                                                         # (e.g. a post that landed while
                                                         #  a worker was killed mid-flight)
"""
import fcntl
import json
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blogger_api_import as imp

CRED_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".credentials")
LOCK_FILE = os.path.join(CRED_DIR, "token-refresh.lock")


def shard_state_path(shard):
    return os.path.join(CRED_DIR, "import-state-shard-%d.json" % shard)


def fresh_tokens(cfg, tokens):
    """Return valid tokens, refreshing under a file lock if expired.

    The access token normally lives an hour and a parallel run finishes in
    minutes, so this path should not trigger; it exists so a slow run does
    not have five workers racing a refresh and clobbering the token file.
    """
    if not imp.token_is_expired(tokens):
        return tokens
    with open(LOCK_FILE, "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            disk_tokens = imp.load_tokens()
            if disk_tokens and not imp.token_is_expired(disk_tokens):
                return disk_tokens
            return imp.refresh_access_token(cfg, disk_tokens or tokens)
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)


def cmd_worker(shard, nshards):
    cfg = imp.load_config()
    tokens = imp.load_tokens()
    if tokens is None:
        sys.exit("No tokens saved. Run --auth first.")
    entries = imp.parse_import_file()
    state = imp.load_state()
    todo = [e for e in entries if e["id"] not in state["posted"]]
    mine = todo[shard::nshards]
    print("worker %d/%d: %d entries in this shard (of %d remaining)"
          % (shard, nshards, len(mine), len(todo)), flush=True)
    shard_state = {"posted": {}, "failed": {}}
    posted_now = 0
    for entry in mine:
        tokens = fresh_tokens(cfg, tokens)
        try:
            post_id, url = imp.post_entry(cfg, tokens, entry)
        except RuntimeError as exc:
            msg = str(exc)
            if msg.startswith("AUTH FAILED"):
                print("worker %d STOPPING: %s" % (shard, msg), flush=True)
                sys.exit(2)
            shard_state["failed"][entry["id"]] = {
                "error": msg[:500], "title": entry["title"]}
            imp.save_json(shard_state_path(shard), shard_state)
            print("worker %d FAILED %s: %s" % (shard, entry["title"], msg),
                  flush=True)
            continue
        shard_state["posted"][entry["id"]] = {
            "blogger_post_id": post_id,
            "url": url,
            "title": entry["title"],
            "posted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        shard_state["failed"].pop(entry["id"], None)
        imp.save_json(shard_state_path(shard), shard_state)
        posted_now += 1
        print("worker %d posted %d/%d: %s"
              % (shard, posted_now, len(mine), entry["title"]), flush=True)
    print("worker %d done: posted %d, failed %d"
          % (shard, posted_now, len(shard_state["failed"])), flush=True)


def cmd_merge():
    state = imp.load_state()
    merged = 0
    for name in sorted(os.listdir(CRED_DIR)):
        if not (name.startswith("import-state-shard-")
                and name.endswith(".json")):
            continue
        shard_state = imp.load_json(os.path.join(CRED_DIR, name))
        for entry_id, rec in shard_state.get("posted", {}).items():
            if entry_id not in state["posted"]:
                state["posted"][entry_id] = rec
                merged += 1
        for entry_id, rec in shard_state.get("failed", {}).items():
            if entry_id not in state["posted"]:
                state["failed"][entry_id] = rec
    imp.save_json(imp.STATE_FILE, state)
    entries = imp.parse_import_file()
    done = sum(1 for e in entries if e["id"] in state["posted"])
    print("Merged %d new posted records. Total posted: %d/%d. "
          "Remaining: %d." % (merged, done, len(entries), len(entries) - done))


def cmd_reconcile():
    """Match live blog posts by exact title; fill state for any that landed
    without a record (killed mid-flight). Titles are unique in the file."""
    cfg = imp.load_config()
    tokens = imp.load_tokens()
    access_token, _ = imp.get_access_token(cfg, tokens)
    url = "%s/blogs/%s/posts" % (imp.API_BASE, imp.BLOG_ID)
    live = {}
    page_token = None
    while True:
        params = {"fields": "items(id,title,url),nextPageToken",
                  "maxResults": 500, "status": "live"}
        if page_token:
            params["pageToken"] = page_token
        resp = requests.get(url, params=params,
                            headers={"Authorization": "Bearer " + access_token},
                            timeout=imp.REQUEST_TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        for item in data.get("items", []):
            live[item["title"]] = item
        page_token = data.get("nextPageToken")
        if not page_token:
            break
    print("Live posts on blog: %d" % len(live))
    entries = imp.parse_import_file()
    state = imp.load_state()
    fixed = 0
    for e in entries:
        if e["id"] in state["posted"]:
            continue
        item = live.get(e["title"])
        if item:
            state["posted"][e["id"]] = {
                "blogger_post_id": item["id"],
                "url": item.get("url", ""),
                "title": e["title"],
                "posted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            }
            state["failed"].pop(e["id"], None)
            fixed += 1
    if fixed:
        imp.save_json(imp.STATE_FILE, state)
    done = sum(1 for e in entries if e["id"] in state["posted"])
    print("Reconciled %d unrecorded live posts. Total posted: %d/%d. "
          "Remaining: %d." % (fixed, done, len(entries), len(entries) - done))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "worker":
        cmd_worker(int(sys.argv[2]), int(sys.argv[3]))
    elif len(sys.argv) >= 2 and sys.argv[1] == "merge":
        cmd_merge()
    elif len(sys.argv) >= 2 and sys.argv[1] == "reconcile":
        cmd_reconcile()
    else:
        sys.exit("usage: parallel_import.py worker <shard> <nshards> | "
                 "merge | reconcile")
