**I’m the technical co-founder of [GeMorph](https://www.gemorph.com/). We study what DNA can reveal about 3D facial shape and pigmentation.** I co-designed the experiments behind our award-winning NUST prototype and built its 3D evaluation tools and reporting app.

I also helped build an investigative AI platform. I co-designed the search system that lets investigators reconstruct events, compare conflicting accounts and trace claims to the case file.

- **Research** · [GeMorph and 3D vision](#user-content-gemorph--modeling-3d-facial-shape-from-genomic-data) · [Publications](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications)
- **Applied AI** · [Investigative AI](#user-content-investigative-ai--reconstructing-events-from-conflicting-accounts) · [Solar power](#user-content-industrial-ml--when-does-a-solar-plant-need-inspection)
- **Data and products** · [Client work](#user-content-client-data-engineering--property-research-across-42-million-rows) · [Pricegram](https://github.com/Me-AU/Me-AU/blob/main/README.md#pricegram--one-laptop-search-across-five-pakistani-retailers) · [Automation and markets](https://github.com/Me-AU/Me-AU/blob/main/README.md#automation-and-financial-analytics)

<a name="syed-ahsan-ullah-tanweer"></a><a name="selected-work"></a><a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a><a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a><a name="gemorph--modeling-facial-shape-from-genomic-data"></a><a name="gemorph--what-can-dna-tell-us-about-facial-shape"></a>

<a name="gemorph--can-genomic-data-improve-on-a-reference-face"></a><a name="geomorph--can-genomic-data-improve-on-a-reference-face"></a>

<a name="geomorph"></a>

### [GeMorph · Modeling 3D facial shape from genomic data](https://github.com/Me-AU/GeMorph)

When a DNA search finds no match, could facial traits offer investigators a lead? Our [three-person NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) explored that question through computational genomics and 3D computer vision.

I built a reference face from aligned meshes and mapped where reconstructions lost detail. The reference gave us a baseline for asking whether genomic data improves on an average face. Individual prediction accuracy remains an open question.

In a [separate 3D experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment), adding four principal components reduced average error on all 32 synthetic surfaces. The worst error grew on 17.

I also built the [Flutter and FastAPI reporting workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) so users could submit a request, close the app and return for the report.

Our prototype won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). In 2026, the Punjab Information Technology Board selected GeMorph for [Accelerate Punjab](https://www.gemorph.com/).

[Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Explore the 3D experiment](https://me-au.github.io/engineering-case-studies/story-geomorph.html)

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a><a name="investigative-ai--reconstructing-events-from-conflicting-records"></a>

<a name="investigations"></a>

### [Investigative AI · Reconstructing events from conflicting accounts](https://me-au.github.io/engineering-case-studies/story-investigation.html)

I co-designed a search planner that adapts as it finds evidence. I connected SQL queries, graph traversal and text retrieval so investigators can follow a timestamp to an event, its reports and the passages where accounts disagree.

Our AI reviewer sometimes added new claims while correcting an answer. I restricted it to checking claims already in the draft. Investigators could keep a verified timeline even when the cause remained disputed.

[How the search works](https://me-au.github.io/engineering-case-studies/story-investigation.html#search) · [Explore a fictional investigation](https://me-au.github.io/engineering-case-studies/story-investigation.html#dispute) · [What 38 tests with simulated reviews covered](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested)

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a><a name="data-engineering--real-estate-research-and-market-intelligence"></a><a name="data-engineering--market-research-across-42-million-rows"></a>

<a name="data"></a>

### [Client data engineering · Property research across 4.2 million rows](https://me-au.github.io/engineering-case-studies/story-data.html)

For a lender comparing markets, I delivered filterable property and mortgage files with **4.2 million rows** across two potentially overlapping groups. A stalled collection job could resume from saved URLs without interrupting other states. [Filter a fictional sample](https://me-au.github.io/engineering-case-studies/story-data.html#state-file).

**[Marketplace intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md)** · An effects pedal could sell and disappear from active listings. I started with the product directory and collected transaction histories so the client could rank pedals by units sold and revenue. **3,225 of 6,718** distinct product links showed a sale over 30 days.

[Client projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work)

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a><a name="industrial-machine-learning--detecting-shortfalls-in-solar-power"></a><a name="industrial-ml--detecting-shortfalls-in-solar-power"></a>

<a name="solar"></a>

### [Industrial ML · When does a solar plant need inspection?](https://me-au.github.io/engineering-case-studies/story-solar.html)

Weeks of poor output can teach a model to expect too little power. I trained a behavioral digital twin on healthy periods in solar plant SCADA data. Operators could then spot shortfalls that weather alone might not explain. A random forest had the lowest mean absolute percentage error of the five models I compared.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a><a name="pricegram--comparing-laptops-across-five-pakistani-retailers"></a>

<a name="pricegram"></a>

### [Pricegram · One laptop search across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

As Pricegram’s founding data engineer, I [built five retailer integrations](https://github.com/Me-AU/pricegram-crawler#the-team-project) that preserved model numbers, specifications and seller terms. Our [search engine](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product) ranked laptops against seven combinations of three requirements, then checked the shortlisted models field by field. We reached the NUST FICS 2023 finals.

<a name="automation"></a>

## Automation and financial analytics

- **[Executive email](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md)** · My Gmail and Calendar assistant filed routine messages and drafted replies. The executive retained approval over outgoing replies.
- **[Futures research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md)** · My dashboard used Interactive Brokers data so a trader could compare hourly and daily moves and export a watchlist.
- **[Opportunity monitoring](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md)** · My monitor kept track of missed searches and filtered out repeat listings. [Replay the recovery in SQLite](https://github.com/Me-AU/persistent-job-scheduler).

## Selected publications

[Publication records and research background](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

**[A Cross-Modal Playbook](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)** · Review preprint · Co-first author with Navaira Rehman · [Publisher](https://www.preprints.org/manuscript/202612.0984)

If a model reconstructs an image from brain activity, which details came from the recording? We reviewed how 25 studies across brain imaging, WiFi sensing and molecular data tested the contribution of the input.

**[Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)** · GeMorph white paper · Co-author

Who can authorize a new use of genomic data when that decision also affects relatives? We compared approaches to consent and oversight in the US, EU and China.

<a name="from-the-engineering-case-studies"></a><a name="geometric-learning--making-model-behavior-easier-to-check"></a><a name="more-projects"></a><a name="try-the-work"></a>

[Code & tests](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Interactive portfolio](https://me-au.github.io/engineering-case-studies/) · [Project index](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md) · [Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

For collaborations on computational genomics, 3D vision, investigative AI, model evaluation or data engineering, [reach me on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
