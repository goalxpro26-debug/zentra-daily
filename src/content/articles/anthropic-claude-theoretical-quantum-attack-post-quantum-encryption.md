---
title: "Anthropic says Claude found a theoretical crack in quantum-proof encryption, but no real threat"
excerpt: "Anthropic said its unreleased Claude models found a quantum algorithm that can, in theory, attack the math behind two post-quantum encryption standards. An independent group of 21 cryptographers found no practical threat to systems in use today."
category: "Technology & AI"
categorySlug: "technology-ai"
date: "December 1, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "A theoretical crack in quantum-proof math, and no threat to systems in use today"
heroTone: "linear-gradient(135deg,#14181d,#3d4a58)"
heroImage: "/images/articles/anthropic-claude-theoretical-quantum-attack-post-quantum-encryption.webp"
sourceName: "The Hacker News"
sourceUrl: "https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html"
sourceName2: "Al Jazeera"
sourceUrl2: "https://www.aljazeera.com/economy/2026/12/1/anthropic-unveils-algorithm-that-could-theoretically-break-post-quantum-enc"
---

*Photo: Digital billboards advertise Anthropic in Times Square, New York, on the day of its IPO, November 19, 2026. (Seth Wenig/AP)*

Anthropic said on Monday that its unreleased Claude models found a quantum algorithm that can, in theory, solve some of the math problems behind two encryption standards built to resist future quantum computers, ML-KEM and ML-DSA. The company said the finding poses no practical threat to systems in use today.

The two schemes were finalized by the US National Institute of Standards and Technology in August 2024 as FIPS 203 and FIPS 204. ML-KEM sets up encryption keys, and ML-DSA signs data. Both rest on structured lattices, math researchers believed would hold against quantum machines.

The algorithm is the main result in four theoretical papers Anthropic released on Monday, with machine-checked proofs. It runs in quasi-polynomial time on a quantum computer and targets certain module-lattice problems, including some forms of Ring-LWE and Module-LWE.

A group of 21 cryptographers, the Cryptography Incident Review Group, assessed the work and found no practical threat. At key sizes in real use, the attack costs far more to run than the best attacks already known, the group said, calling the scale of the new attack "galactic". Even 2^1000 quantum operations would fall far short of the cost of attacking the smallest parameter sets, ML-KEM-512 and ML-DSA-44, according to a footnote in the assessment.

What changed is the long-term view. Anthropic said the results lower its long-term confidence in structured lattices and signal that more weaknesses could turn up. The other three papers, the company said, raise its confidence in cryptography built on unstructured lattices.

Anthropic shared drafts with outside cryptographers and the US government first. Several members of the review group received the results on November 16. The papers and their Lean 4 proofs, 132 main statements checked down to the proof assistant's kernel, are in a public research repository.

Experts quoted by Al Jazeera urged calm. Chris Peikert, a cryptography expert at the University of Michigan, said the algorithm would need a galaxy-sized computer that was "perfectly efficient" to break the standards. Daniele Micciancio, a researcher at the University of California, San Diego, said people should not panic or delay upgrading their systems. He warned that slowing the move to post-quantum encryption would be the bigger mistake, since older systems like RSA are far easier for a future quantum computer to break.

The release followed days of speculation after word of a planned announcement spread. Anthropic and the review group both recommend that the move to post-quantum cryptography continue, with hybrid setups and systems that can swap one method out fast if a flaw turns up. In July, an earlier attack derived with a Claude model recovered a working signing key from a challenge version of the HAWK scheme, and the HAWK team withdrew it the next day.

## Sources

- [The Hacker News: Claude AI Finds Quantum Attack on ML-KEM and ML-DSA Math, but It Is Far From Practical](https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html)
- [Al Jazeera: Anthropic unveils method to theoretically break post-quantum encryption](https://www.aljazeera.com/economy/2026/12/1/anthropic-unveils-algorithm-that-could-theoretically-break-post-quantum-enc)
