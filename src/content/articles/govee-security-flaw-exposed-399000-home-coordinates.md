---
title: "Govee security flaw exposed home coordinates for 399,000 accounts"
excerpt: "A researcher in Barcelona found he could control 37 million Govee smart home devices and read precise home coordinates for about 399,000 accounts, according to The Verge. Govee says it has fixed the main flaw."
category: "Technology & AI"
categorySlug: "technology-ai"
date: "December 17, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "Govee Strip Light 2 Pro"
heroTone: "linear-gradient(135deg,#1a1033,#4a2a7a)"
heroImage: "/images/articles/govee-security-flaw-exposed-399000-home-coordinates.webp"
sourceName: "Digital Trends"
sourceUrl: "https://www.digitaltrends.com/home/govees-security-flaw-exposed-location-of-thousands-of-homes-and-is-yet-to-be-patched/"
---

*Photo: Govee Strip Light 2 Pro. (Govee via Digital Trends)*

Smart home company Govee has fixed a security flaw that could have let a stranger control 37 million of its devices and read the precise home coordinates of about 399,000 customers, The Verge reported on Thursday. The flaw was found in October by Sammy Azdoufal, a security researcher in Barcelona, Spain, according to Digital Trends.

Azdoufal told The Verge that Govee protected its cloud service with a hard-coded secret key. The key was the name of the company's own app, GoveeHome, he said. Anyone who found the key could pose as a customer, according to the report.

To prove the point, Azdoufal took control of devices belonging to two reporters at The Verge, with their permission, Digital Trends reported. He spelled the words "I See You" on backyard lights at one reporter's home, then turned the outdoor lights off, according to the report. At the second reporter's home, he turned on a garden hose through a Govee Smart Water Timer, Digital Trends reported. He also switched on a smart kettle that held no water, according to the report.

Azdoufal said he added himself to the reporters' devices through Govee's sharing feature, and neither reporter received an alert, The Verge reported. He said he could have collected 14.7 million customer email addresses and could have taken over accounts through a weak password reset feature, according to the report.

The home coordinates came from location data that Govee stores so lights can follow sunrise and sunset times, The Verge reported. Azdoufal said he could read one reporter's home location to within a metre, according to the report. The accounts he examined included more than 1,500 United States government email addresses and hundreds of devices at SpaceX facilities in Texas, Digital Trends reported.

Govee said it fixed the root cause three days after The Verge pressed the company for a reply, and resolved most of the serious findings nine days later, according to the report. The company has published security advisories that include CVE-2026-127225 and CVE-2026-127226, The Verge reported.

Connie Liu, a Govee public relations manager, told The Verge that the company has found no evidence that the flaws were exploited or that customer data was accessed without permission. The company said the hard-coded key was an oversight in its development process, according to the report. Govee said work on the remaining findings continues, with fixes due by the end of the first quarter of 2027, The Verge reported.

## Sources

- [Digital Trends: A Govee security bug exposed 399,000 home coordinates](https://www.digitaltrends.com/home/govees-security-flaw-exposed-location-of-thousands-of-homes-and-is-yet-to-be-patched/)
