---
title: "AI scans flag about 750 science papers with data matching random number generators"
excerpt: "Two researchers said on December 15 that artificial intelligence tools had flagged about 750 published papers whose data match strings from random number generators, including a Nature paper co-authored by Nobel Prize winner David Baker."
category: "Science & Environment"
categorySlug: "science-environment"
date: "December 16, 2026"
author: "Zentra Daily Newsroom"
heroLabel: "David Baker, the University of Washington biochemist who shared the 2024 Nobel Prize in Chemistry"
heroTone: "linear-gradient(135deg,#1c222b,#3a4656)"
heroImage: "/images/articles/ai-scan-flags-750-papers-random-number-data.webp"
sourceName: "Science"
sourceUrl: "https://www.science.org/content/article/ai-sniffs-out-hundreds-papers-data-cooked-random-number-generators"
---

*Photo: David Baker, professor of biochemistry and director of the Institute for Protein Design at the University of Washington. (Christopher Michel via the Institute for Protein Design)*

Two researchers have used artificial intelligence tools to flag about 750 published science papers whose reported data match strings produced by random number generators, the journal Science reported on Tuesday, December 15. The flagged papers include one in Nature co-authored by David Baker, the University of Washington biochemist who shared the 2024 Nobel Prize in Chemistry.

Derik Kauffman of Blacklight Science, a firm building AI tools for scientific integrity, tagged 500 papers as suspicious after searching about 1 million papers, Science reported. Dan Elton of the Metascience Observatory, a nonprofit doing similar work, flagged 389 papers after searching roughly 8 million works in Europe PubMed Central, an open access database of biomedical and life sciences papers. About 150 papers appeared on both lists, according to Science.

The two men said they are not accusing any author of misconduct. Elton said some cases were minor, Science reported, including one where simulated data showed what a radiation detector output should look like. At least one paper flagged by Elton is already being retracted, according to Science, and both men said they were still sharing their findings with journals.

Random number generators do not produce truly random numbers. Each one starts from a starting value called a seed and follows fixed rules, so the same seed always gives the same sequence. Kauffman and Elton generated strings with popular generators and common seeds, then asked Anthropic's AI model Claude to search published data for matches, Science reported. Kauffman said the odds of real data matching a string dozens of numbers long are less than one in 1 quintillion.

The searches worked in part because many authors appear to have used common seeds. Papers from 2021 or earlier often contain a sequence from MATLAB, whose generator seed resets to zero at the start of each session, Science reported. Since 2021, Elton said, many suspect papers used the Python generator with the seed 42.

Baker said in an online statement that he was very concerned. "We are currently investigating these matters thoroughly and will provide a detailed report on how these errors arose," Baker said, according to Science. Gizmodo reported that Baker's team had published new measurements and made the data available for review. The flagged graphic contained measurements said to come from an electron microscope, Gizmodo reported.

In both searches, Nature Communications had the highest number of flagged papers. Elton said that was because the journal has strict rules on providing the data behind figures, which made the checks possible, according to Science.

Kauffman said many more papers may have escaped the search, because a generator run without a fixed seed cannot be traced this way. "It's never been a worse time to make up data," Kauffman said, according to Science.

## Sources

- Science: [AI sniffs out hundreds of papers with data cooked up by random number generators](https://www.science.org/content/article/ai-sniffs-out-hundreds-papers-data-cooked-random-number-generators)
- Gizmodo: [AI startup claims hundreds of scientific papers used random number generators to produce data](https://gizmodo.com/ai-startup-claims-hundreds-of-scientific-papers-used-random-number-generators-to-produce-data-including-one-from-a-nobel-prize-winner-2000853018)
- Institute for Protein Design: [David Baker, PhD](https://www.ipd.uw.edu/david-baker/)
