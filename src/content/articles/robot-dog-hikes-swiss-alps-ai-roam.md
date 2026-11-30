---
title: "A robot dog hiked 10 kilometres through the Swiss Alps — almost entirely on its own"
excerpt: "ANYmal D, guided by a navigation system called ROAM, completed a 10.1-kilometre mountain trail near Zermatt with humans stepping in only twice — a sign that choosing where to step, not walking itself, is now the frontier for legged robots."
category: "Science & Environment"
categorySlug: "science-environment"
date: "November 30, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "A four-legged robot picked its own path over rock, grass and lakeshore in the Swiss Alps"
heroTone: "linear-gradient(135deg,#1b1e22,#565d66)"
heroImage: "/images/articles/robot-dog-hikes-swiss-alps-ai-roam.webp"
sourceName: "Tech Xplore"
sourceUrl: "https://techxplore.com/news/2026-11-ai-robot-dog-solo-hike.html"
sourceName2: "Science Robotics"
sourceUrl2: "https://doi.org/10.1126/scirobotics.aee1549"
---

A four-legged robot has walked a 10-kilometre trail through the Swiss Alps, picking its own way over rock, grass and lakeshore with only occasional help from its human minders.

The robot, a quadruped called ANYmal D, completed the 6.3-mile route near Zermatt, starting at more than 3,000 metres above sea level. It chose where to step for 96.7% of the hike, with people stepping in twice for safety. A second, shorter hike — 2.38 kilometres around Lake Seealpsee — ran at 97.5% autonomy, though handlers intervened several times, including when the robot wandered too close to the water's edge and when it met a turnstile it could not get through.

The hikes were carried out in 2024 and are described in a paper published in the journal Science Robotics. The work comes from researchers at ETH Zurich and Apple.

What makes the walks notable is not the walking itself. Four-legged robots can already handle rough ground under remote control. The hard part has been deciding where to go: which ground is safe, which is a dead end, and which is someone else's field. The team built a navigation system called ROAM — Robust Open-world Autonomous Mobility — to answer that question.

ROAM pairs a vision-language model, a version of GPT-4 that can read images and text, with two smaller control systems. The model looks at images from the robot's cameras, identifies features such as gravel paths, grass and water, and scores each patch of ground for risk. One control system then chooses the route over the next few metres; the other drives the legs. The system was trained in computer simulations using reinforcement learning before it was put on the real robot, which also carries cameras, lidar and satellite navigation.

On the Seealpsee loop, the robot showed it could apply judgement, not just follow a line: it recognised that it should stay out of private pastures. On the Zermatt route it handled rocky sections, steep slopes and a lakeshore.

The researchers are clear that full independence is still some way off. ROAM's high-level reasoning currently depends on an internet connection, and long routes still need a preplanned path. In remote mountains without a signal, that is a real limit.

Even so, the result shifts the bottleneck for legged robots. Movement is no longer the hardest problem; choosing where to step is. Machines that can make that choice could one day scout dangerous ground, inspect remote infrastructure or help in search and rescue — places where sending a person first is slow or unsafe.

*Illustration — not a photograph.*

## Sources

- [Tech Xplore — "AI helps a robot dog go on a solo hike in the Swiss Alps"](https://techxplore.com/news/2026-11-ai-robot-dog-solo-hike.html)
- [Science Robotics — Takahiro Miki et al., "Bridging vision-language reasoning and learned control for legged navigation in the wild"](https://doi.org/10.1126/scirobotics.aee1549)
