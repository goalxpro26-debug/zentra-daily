---
title: "Apple patches iPhone flaw that may have been used in targeted attacks"
excerpt: "Apple released iOS 27.3.1 and iPadOS 27.3.1 on Monday to fix a flaw in the backup system that the company said may have been exploited in an extremely sophisticated attack against specific targeted individuals, The Hacker News reported."
category: "Technology & AI"
categorySlug: "technology-ai"
date: "December 22, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "An iPhone"
heroTone: "linear-gradient(135deg,#101820,#3a4a5a)"
heroImage: "/images/articles/apple-patches-iphone-zero-day-targeted-attacks.webp"
sourceName: "The Hacker News"
sourceUrl: "http://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html"
---

*Photo: An iPhone. (The Hacker News)*

Apple released iOS 27.3.1 and iPadOS 27.3.1 on Monday, December 21, to fix a security flaw that the company said may have been used in attacks on specific people, The Hacker News reported. The updates are available now for supported iPhones and iPads, according to Apple.

The flaw is tracked as CVE-2026-145459, The Hacker News reported. It sits in MobileBackup, the part of the system that handles device backups. Apple said a specially built SQLite database could allow an attacker to run code on a device when the database is processed during a backup, according to The Hacker News.

Apple said it fixed the problem by restricting the folders where SQLite databases are processed during backup, The Hacker News reported.

"Apple is aware of a report that this issue may have been exploited in an extremely sophisticated attack against specific targeted individuals on versions of iOS before iOS 27.3," the company said in its advisory, according to The Hacker News.

Apple did not name the people targeted or say who carried out the reported attack, SecurityWeek reported. The company also did not say how a malicious database would reach a phone, according to SecurityWeek.

Apple credited Maddie Stone of OpenAI and Bill Marczak of the Citizen Lab at the University of Toronto's Munk School with finding and reporting the flaw, The Hacker News reported. The Citizen Lab studies digital surveillance and threats against civil society, according to SecurityWeek. Stone described the flaw on X as an in-the-wild zero-day, SecurityWeek reported. No link to a spyware company has been confirmed, according to SecurityWeek.

The same updates fix two other flaws, The Hacker News reported. One, tracked as CVE-2026-145443, is in WebKit, the engine behind the Safari browser. Apple said a website could use it to learn a user's IP address even when Private Relay is turned on, according to The Hacker News. Researchers Talal Haj Bakry and Tommy Mysk reported that flaw, The Hacker News reported.

The third flaw, tracked as CVE-2026-114015, is a certificate checking error in BoringSSL, The Hacker News reported. Apple said an attacker in a privileged position on a network could use it to intercept traffic, according to The Hacker News. Apple said it addressed the error with improved certificate validation, The Hacker News reported. That fix was released across Apple's product line, including macOS, watchOS, tvOS, visionOS and Safari, according to The Hacker News.

Apple did not say that the WebKit or BoringSSL flaws had been exploited, SecurityWeek reported.

Users can install the update through Settings, then General, then Software Update. SecurityWeek reported that the patch for the backup flaw is included in iOS 27.3.1 and iPadOS 27.3.1. Advisories for older versions published the same day do not list that flaw and do not say whether those versions are affected, according to SecurityWeek.

## Sources

- [The Hacker News: Apple Patches iPhone Zero-Day Vulnerability Suspected of Exploitation in Targeted Attacks](http://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html)
- [SecurityWeek: Apple Resolves iOS Zero-Day Linked to Highly Targeted Attack](https://www.securityweek.com/apple-resolves-ios-zero-day-linked-to-highly-targeted-attack/)
