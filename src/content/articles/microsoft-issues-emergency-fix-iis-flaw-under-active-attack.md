---
title: "Microsoft issues emergency fix for IIS flaw under active attack"
excerpt: "Microsoft released an emergency update outside its normal schedule to fix a critical flaw in its IIS web server software, which the company said attackers are already exploiting."
category: "Technology & AI"
categorySlug: "technology-ai"
date: "December 10, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "Building 92 at Microsoft headquarters in Redmond, Washington"
heroTone: "linear-gradient(135deg,#0f2027,#2c5364)"
heroImage: "/images/articles/microsoft-issues-emergency-fix-iis-flaw-under-active-attack.webp"
sourceName: "Reuters"
sourceUrl: "https://www.reuters.com/business/microsoft-issues-emergency-fix-critical-flaw-under-active-attack-2026-12-10/"
sourceName2: "CISA"
sourceUrl2: "https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching"
sourceName3: "ThreatDown"
sourceUrl3: "https://support.threatdown.com/hc/en-us/articles/58477968341139-Critical-NET-Framework-vulnerability-NemesIIS-CVE-2026-142748"
---

*Photo: Building 92 at Microsoft headquarters in Redmond, Washington. (Coolcaesar via Wikimedia Commons, CC BY-SA 4.0)*

Microsoft said on Thursday it is releasing an emergency security update outside its regular monthly schedule to fix a critical flaw in its Internet Information Services web server software, which the company said attackers are already exploiting.

The flaw could let attackers get around access restrictions in applications, steal sensitive data, knock systems offline, or take control of affected servers from a distance, Microsoft said. The update covers supported versions of Windows 10 and Windows 11, along with several editions of Windows Server, according to Reuters.

The emergency release came two days after Microsoft shipped a fix for a separate flaw in the same software, tracked as CVE-2026-142748 and known to researchers as NemesIIS. That flaw affects ASP.NET on .NET Framework, and lets an attacker run code on a server by sending one crafted web request, with no sign-in needed, according to the U.S. Cybersecurity and Infrastructure Security Agency, known as CISA.

CISA added CVE-2026-142748 to its catalog of known exploited vulnerabilities on December 9, and urged organizations to patch at once, starting with servers that face the internet. The agency said the flaw affects .NET Framework versions 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8, and 4.8.1, depending on the Windows release.

Attacks began within a day of the December 8 fix going public, researchers said. Security firm Huntress counted 3,247 compromised servers in about 2,945 organizations by the afternoon of December 10, and said it had seen about 100 servers compromised in ten minutes during a new wave that morning.

Security firm ThreatDown said the December 10 emergency update covers a second exploited IIS flaw, tracked as CVE-2026-105519, and warned that servers already patched for NemesIIS still need it. Microsoft has not said how many servers are affected by the new flaw, and it is not yet clear who is behind the attacks.

CISA told organizations to install the December 8 updates and restart affected systems, then rotate ASP.NET machine keys and restart IIS, so keys stolen before the patch cannot be used to get back in. The agency said a web application firewall can block known attack attempts for now, but it does not replace the patch.

Internet Information Services, or IIS, is the web server software built into Windows Server and some versions of Windows. It runs websites and web applications for businesses, schools, and government offices, which is why security firms say even servers that only run default applications can be at risk.

## Sources

- [Reuters: Microsoft issues emergency fix for critical flaw under active attack](https://www.reuters.com/business/microsoft-issues-emergency-fix-critical-flaw-under-active-attack-2026-12-10/)
- [CISA: Critical Vulnerability Impacting ASP.NET and .NET Framework Requires Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching)
- [ThreatDown: Critical .NET Framework vulnerability (NemesIIS): CVE-2026-142748](https://support.threatdown.com/hc/en-us/articles/58477968341139-Critical-NET-Framework-vulnerability-NemesIIS-CVE-2026-142748)
