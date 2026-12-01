#!/usr/bin/env python3
"""
Zentra Daily -- Blogger API bulk importer
==========================================

Posts every article from blogger-import.xml to the Zentra Daily Blogger blog
(blog ID 5791451479325314145) through the Blogger API v3, instead of the
Blogger web import. Reads the import file only; it never re-converts markdown.

SETUP ORDER (do these in order, do not skip ahead)
---------------------------------------------------
1. Google Cloud Console (owner, in the browser):
   a. Create or pick a project, enable the Blogger API.
   b. Configure the OAuth consent screen (External, app name Zentra Daily).
   c. Create an OAuth client ID of type "Desktop app".
   d. Copy the client ID and client secret into
      .credentials/blogger-oauth-config.json (copy the .example.json first).
      The redirect URI stays http://localhost.
2. Authenticate (once, in this terminal):
       python3 blogger_api_import.py --auth
   Open the printed URL, sign in as goalxpro26@gmail.com, paste the code
   shown in the browser address bar back into the terminal. Tokens are saved
   to .credentials/blogger-tokens.json with mode 0600. Tokens are never
   printed.
3. Test with one post:
       python3 blogger_api_import.py --import --limit 1
   Check the post on https://zentradaily.blogspot.com/ before going further.
4. Full run:
       python3 blogger_api_import.py --import
   The run resumes from .credentials/import-state.json, so it can be stopped
   and re-run safely; already posted entries are skipped.

OTHER MODES
-----------
  --dry-run   Parse the import file and report what would be posted.
              Makes no network call and needs no token.
  --status    Report posted / failed / remaining counts from the state file.

SECURITY
--------
- No credential, token, client secret or password is ever printed, logged or
  put in a command argument. The config and token files live under
  .credentials/, which is gitignored. Keep .credentials/ out of git, backups
  shared with anyone, and chat.
- Tokens refresh automatically from the saved refresh token. A 401 that
  survives one refresh stops the run with a clear message; re-run --auth.
"""

import argparse
import json
import os
import random
import sys
import time
import xml.etree.ElementTree as ET

import requests

# ---------------------------------------------------------------- constants
BLOG_ID = "5791451479325314145"
BLOG_URL = "https://zentradaily.blogspot.com/"
IMPORT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "blogger-import.xml")
CRED_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        ".credentials")
CONFIG_FILE = os.path.join(CRED_DIR, "blogger-oauth-config.json")
TOKEN_FILE = os.path.join(CRED_DIR, "blogger-tokens.json")
STATE_FILE = os.path.join(CRED_DIR, "import-state.json")

SCOPE = "https://www.googleapis.com/auth/blogger"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
API_BASE = "https://blogger.googleapis.com/v3"

ATOM_NS = "http://www.w3.org/2005/Atom"
LABEL_SCHEME = "http://www.blogger.com/atom/ns#"
KIND_SCHEME = "http://schemas.google.com/blogger/2008/kind"

MAX_RETRIES = 5
BACKOFF_BASE_SECONDS = 2.0
BACKOFF_MAX_SECONDS = 60.0
REQUEST_TIMEOUT = 30


# ---------------------------------------------------------------- file io
def load_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save_json_private(path, data):
    """Write JSON and lock the file down to owner-only (mode 0600)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
    os.chmod(path, 0o600)


def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


# ---------------------------------------------------------------- import file
def parse_import_file(path=IMPORT_FILE):
    """Parse blogger-import.xml into a list of entry dicts, in file order."""
    tree = ET.parse(path)
    root = tree.getroot()
    ns = {"a": ATOM_NS}
    entries = []
    for el in root.findall("a:entry", ns):
        entry_id = (el.findtext("a:id", default="", namespaces=ns) or "").strip()
        title = (el.findtext("a:title", default="", namespaces=ns) or "").strip()
        content_el = el.find("a:content", ns)
        content = content_el.text or "" if content_el is not None else ""
        published = (el.findtext("a:published", default="", namespaces=ns)
                     or "").strip()
        updated = (el.findtext("a:updated", default="", namespaces=ns)
                   or "").strip()
        label = ""
        for cat in el.findall("a:category", ns):
            if cat.get("scheme") == LABEL_SCHEME:
                label = cat.get("term") or ""
                break
        entries.append({
            "id": entry_id,
            "title": title,
            "content": content,
            "published": published,
            "updated": updated,
            "label": label,
        })
    return entries


def check_entries(entries):
    """Return a list of problems (empty when the file is clean)."""
    problems = []
    seen_ids = set()
    for i, e in enumerate(entries):
        where = "entry %d (%s)" % (i + 1, e["id"] or "no id")
        if not e["id"]:
            problems.append(where + ": missing id")
        elif e["id"] in seen_ids:
            problems.append(where + ": duplicate id")
        seen_ids.add(e["id"])
        if not e["title"]:
            problems.append(where + ": missing title")
        if not e["content"]:
            problems.append(where + ": missing content")
        if not e["published"]:
            problems.append(where + ": missing published date")
        if not e["label"]:
            problems.append(where + ": missing label")
    return problems


# ---------------------------------------------------------------- state
def load_state():
    if not os.path.exists(STATE_FILE):
        return {"blog_id": BLOG_ID, "posted": {}, "failed": {}}
    state = load_json(STATE_FILE)
    state.setdefault("blog_id", BLOG_ID)
    state.setdefault("posted", {})
    state.setdefault("failed", {})
    return state


def record_posted(state, entry, post_id, url):
    state["posted"][entry["id"]] = {
        "blogger_post_id": post_id,
        "url": url,
        "title": entry["title"],
        "posted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    state["failed"].pop(entry["id"], None)
    save_json(STATE_FILE, state)


def record_failed(state, entry, error):
    state["failed"][entry["id"]] = {
        "error": str(error)[:500],
        "title": entry["title"],
    }
    save_json(STATE_FILE, state)


# ---------------------------------------------------------------- oauth
def load_config():
    if not os.path.exists(CONFIG_FILE):
        sys.exit(
            "Config file not found: %s\n"
            "Copy .credentials/blogger-oauth-config.example.json to %s\n"
            "and fill in client_id and client_secret from Google Cloud Console."
            % (CONFIG_FILE, CONFIG_FILE)
        )
    cfg = load_json(CONFIG_FILE)
    for key in ("client_id", "client_secret", "redirect_uri"):
        if not cfg.get(key) or str(cfg[key]).startswith("YOUR_"):
            sys.exit("Config value %r is missing or still a placeholder in %s"
                     % (key, CONFIG_FILE))
    return cfg


def load_tokens():
    if not os.path.exists(TOKEN_FILE):
        return None
    return load_json(TOKEN_FILE)


def token_is_expired(tokens):
    if not tokens or not tokens.get("access_token"):
        return True
    expires_at = tokens.get("expires_at") or 0
    return time.time() > expires_at - 60  # refresh a minute early


def refresh_access_token(cfg, tokens):
    """Exchange the refresh token for a new access token. Returns new tokens."""
    resp = requests.post(TOKEN_URL, data={
        "grant_type": "refresh_token",
        "refresh_token": tokens["refresh_token"],
        "client_id": cfg["client_id"],
        "client_secret": cfg["client_secret"],
    }, timeout=REQUEST_TIMEOUT)
    if resp.status_code != 200:
        raise RuntimeError("Token refresh failed (HTTP %d). Re-run --auth."
                           % resp.status_code)
    data = resp.json()
    new_tokens = dict(tokens)
    new_tokens["access_token"] = data["access_token"]
    new_tokens["expires_at"] = int(time.time()) + int(data.get("expires_in", 3600))
    # Google only returns a new refresh token if it rotated; keep the old one.
    if data.get("refresh_token"):
        new_tokens["refresh_token"] = data["refresh_token"]
    save_json_private(TOKEN_FILE, new_tokens)
    return new_tokens


def get_access_token(cfg, tokens, force_refresh=False):
    """Return a valid access token, refreshing first when needed."""
    if tokens is None:
        sys.exit("No tokens saved. Run --auth first.")
    if force_refresh or token_is_expired(tokens):
        if not tokens.get("refresh_token"):
            sys.exit("Saved tokens have no refresh token. Re-run --auth.")
        tokens = refresh_access_token(cfg, tokens)
    return tokens["access_token"], tokens


def do_auth(code=None):
    cfg = load_config()
    params = {
        "client_id": cfg["client_id"],
        "redirect_uri": cfg["redirect_uri"],
        "response_type": "code",
        "scope": SCOPE,
        "access_type": "offline",
        "prompt": "consent",
    }
    url = AUTH_URL + "?" + "&".join(
        "%s=%s" % (k, requests.utils.quote(str(v), safe=""))
        for k, v in params.items()
    )
    print("Open this URL in the browser and sign in as aimanzahoor2020@gmail.com:")
    print()
    print(url)
    print()
    print("Google will redirect to %s and the page will fail to load."
          % cfg["redirect_uri"])
    print("Copy the code= value from the address bar.")
    if code is None:
        code = input("Paste the authorization code: ").strip()
    if not code:
        sys.exit("No code given. Nothing saved.")
    resp = requests.post(TOKEN_URL, data={
        "grant_type": "authorization_code",
        "code": code,
        "client_id": cfg["client_id"],
        "client_secret": cfg["client_secret"],
        "redirect_uri": cfg["redirect_uri"],
    }, timeout=REQUEST_TIMEOUT)
    if resp.status_code != 200:
        sys.exit("Code exchange failed (HTTP %d). The code may be expired or "
                 "already used; run --auth again for a fresh code."
                 % resp.status_code)
    data = resp.json()
    if not data.get("refresh_token"):
        sys.exit("Google returned no refresh token. Re-run --auth and make "
                 "sure you pick the Zentra Daily account and accept.")
    tokens = {
        "access_token": data["access_token"],
        "refresh_token": data["refresh_token"],
        "token_type": data.get("token_type", "Bearer"),
        "scope": data.get("scope", SCOPE),
        "expires_at": int(time.time()) + int(data.get("expires_in", 3600)),
        "obtained_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    save_json_private(TOKEN_FILE, tokens)
    print("Tokens saved to %s (mode 0600). Access token expires in %d "
          "seconds; it refreshes automatically." % (TOKEN_FILE,
                                                    data.get("expires_in", 3600)))
    print("Next step: python3 blogger_api_import.py --import --limit 1")


# ---------------------------------------------------------------- posting
def backoff_sleep(attempt):
    delay = min(BACKOFF_BASE_SECONDS * (2 ** attempt), BACKOFF_MAX_SECONDS)
    delay += random.uniform(0, 1)
    time.sleep(delay)


def post_entry(cfg, tokens, entry):
    """Post one entry. Returns (post_id, url). Raises on unrecoverable error.

    Retries 429 / 403-rate-limit / 5xx / network errors with exponential
    backoff. On 401 it refreshes the token once and retries once, then the
    caller stops the run.
    """
    url = "%s/blogs/%s/posts" % (API_BASE, BLOG_ID)
    body = {
        "kind": "blogger#post",
        "title": entry["title"],
        "content": entry["content"],
        "labels": [entry["label"]] if entry["label"] else [],
        "published": entry["published"],
    }
    access_token, tokens = get_access_token(cfg, tokens)
    refreshed = False
    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = requests.post(
                url,
                params={"isDraft": "false"},
                json=body,
                headers={"Authorization": "Bearer " + access_token,
                         "Content-Type": "application/json"},
                timeout=REQUEST_TIMEOUT,
            )
        except requests.RequestException as exc:
            if attempt == MAX_RETRIES:
                raise RuntimeError("network error after %d retries: %s"
                                   % (MAX_RETRIES, exc))
            backoff_sleep(attempt)
            continue
        if resp.status_code in (200, 201):
            data = resp.json()
            return data.get("id", ""), data.get("url", "")
        if resp.status_code == 401 and not refreshed:
            # One refresh, then one retry with the new token.
            refreshed = True
            access_token, tokens = get_access_token(cfg, tokens,
                                                    force_refresh=True)
            continue
        if resp.status_code == 401:
            raise RuntimeError("AUTH FAILED (401) even after token refresh. "
                               "Re-run --auth and try again.")
        if resp.status_code in (429, 500, 502, 503) or (
                resp.status_code == 403
                and "rateLimitExceeded" in resp.text):
            if attempt == MAX_RETRIES:
                raise RuntimeError("HTTP %d after %d retries: %s"
                                   % (resp.status_code, MAX_RETRIES,
                                      resp.text[:300]))
            backoff_sleep(attempt)
            continue
        raise RuntimeError("HTTP %d posting %r: %s"
                           % (resp.status_code, entry["title"],
                              resp.text[:300]))
    raise RuntimeError("unreachable")


# ---------------------------------------------------------------- modes
def cmd_dry_run():
    entries = parse_import_file()
    problems = check_entries(entries)
    labels = {}
    for e in entries:
        labels[e["label"]] = labels.get(e["label"], 0) + 1
    print("Dry run -- nothing was sent to Google.")
    print("Entries in %s: %d" % (IMPORT_FILE, len(entries)))
    if entries:
        print("First: %s (%s)" % (entries[0]["title"],
                                   entries[0]["published"]))
        print("Last:  %s (%s)" % (entries[-1]["title"],
                                   entries[-1]["published"]))
    print("Labels:")
    for label in sorted(labels):
        print("  %s: %d" % (label, labels[label]))
    if problems:
        print("PROBLEMS (%d):" % len(problems))
        for p in problems[:20]:
            print("  - " + p)
        sys.exit(1)
    print("All entries have id, title, content, published date and label.")


def cmd_status():
    entries = parse_import_file()
    state = load_state()
    posted = state["posted"]
    failed = state["failed"]
    total = len(entries)
    posted_count = sum(1 for e in entries if e["id"] in posted)
    failed_count = sum(1 for e in entries if e["id"] in failed)
    remaining = total - posted_count
    print("Blog: %s (%s)" % (BLOG_URL, BLOG_ID))
    print("Total entries: %d" % total)
    print("Posted:        %d" % posted_count)
    print("Failed:        %d" % failed_count)
    print("Remaining:     %d" % remaining)
    if failed_count:
        print("Failed entries (retried on the next --import run):")
        for e in entries:
            if e["id"] in failed:
                print("  - %s: %s" % (e["title"],
                                       failed[e["id"]].get("error", "")))


def cmd_import(limit=None):
    cfg = load_config()
    tokens = load_tokens()
    if tokens is None:
        sys.exit("No tokens saved. Run --auth first.")
    entries = parse_import_file()
    problems = check_entries(entries)
    if problems:
        print("Import file has problems; fix them before importing:")
        for p in problems[:20]:
            print("  - " + p)
        sys.exit(1)
    state = load_state()
    todo = [e for e in entries if e["id"] not in state["posted"]]
    if limit is not None:
        todo = todo[:limit]
    total = len(entries)
    already = total - len([e for e in entries if e["id"] not in state["posted"]])
    print("Total %d entries, %d already posted, %d to post now."
          % (total, already, len(todo)))
    posted_now = 0
    for i, entry in enumerate(todo):
        try:
            post_id, url = post_entry(cfg, tokens, entry)
        except RuntimeError as exc:
            msg = str(exc)
            if msg.startswith("AUTH FAILED"):
                print("STOPPING: " + msg)
                print("Posted this run: %d. Re-run --auth, then re-run "
                      "--import to resume." % posted_now)
                sys.exit(2)
            record_failed(state, entry, msg)
            print("FAILED %s: %s" % (entry["title"], msg))
            continue
        record_posted(state, entry, post_id, url)
        posted_now += 1
        print("posted %d/%d: %s -> %s"
              % (already + posted_now, total, entry["title"], url),
              flush=True)
    state = load_state()
    done = sum(1 for e in entries if e["id"] in state["posted"])
    print("Done. Posted this run: %d. Total posted: %d/%d. Remaining: %d."
          % (posted_now, done, total, total - done))
    if total - done:
        print("Re-run --import to continue (already posted entries are "
              "skipped).")


# ---------------------------------------------------------------- main
def main():
    parser = argparse.ArgumentParser(
        description="Zentra Daily Blogger API bulk importer.")
    parser.add_argument("--auth", action="store_true",
                        help="Run the OAuth flow and save tokens.")
    parser.add_argument("--code",
                        help="Authorization code for --auth (non-interactive).")
    parser.add_argument("--dry-run", action="store_true",
                        help="Report what would be posted; no network calls.")
    parser.add_argument("--import", dest="do_import", action="store_true",
                        help="Post entries to Blogger.")
    parser.add_argument("--limit", type=int, default=None,
                        help="With --import, post at most N entries.")
    parser.add_argument("--status", action="store_true",
                        help="Report posted / failed / remaining counts.")
    args = parser.parse_args()
    if args.auth:
        do_auth(code=args.code)
    elif args.dry_run:
        cmd_dry_run()
    elif args.do_import:
        cmd_import(limit=args.limit)
    elif args.status:
        cmd_status()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
