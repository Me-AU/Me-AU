**At [GeMorph](https://www.gemorph.com/), we study what DNA can reveal about facial shape and pigmentation.** I co-led the computational research behind DNA-to-Face (D2F), the award-winning NUST prototype that became our company.

My team and I also built investigative AI. I designed checks that let investigators verify when an event happened even when reports disagree about why.

[D2F study](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Code & tests](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Portfolio](https://me-au.github.io/engineering-case-studies/) · [Index](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md)

- **Research** · [GeMorph and 3D vision](#user-content-gemorph--modeling-3d-facial-shape-from-genomic-data) · [Publications](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications)
- **Applied AI** · [Investigative AI](#user-content-investigative-ai--reconstructing-events-from-conflicting-accounts) · [Solar power](#user-content-industrial-ml--when-does-a-solar-plant-need-inspection)
- **Data and products** · [Client work](#user-content-client-data-engineering--property-research-across-42-million-rows) · [Pricegram](https://github.com/Me-AU/Me-AU/blob/main/README.md#pricegram--one-laptop-search-across-five-pakistani-retailers) · [Automation and markets](https://github.com/Me-AU/Me-AU/blob/main/README.md#automation-and-financial-analytics)

<a name="syed-ahsan-ullah-tanweer"></a><a name="selected-work"></a><a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a><a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a><a name="gemorph--modeling-facial-shape-from-genomic-data"></a><a name="gemorph--what-can-dna-tell-us-about-facial-shape"></a>

<a name="gemorph--can-genomic-data-improve-on-a-reference-face"></a><a name="geomorph--can-genomic-data-improve-on-a-reference-face"></a>

<a name="geomorph"></a>

### [GeMorph · Modeling 3D facial shape from genomic data](https://github.com/Me-AU/GeMorph)

When a DNA search finds no match, could facial traits offer investigators a lead? Our [three-person NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) explored that question through computational genomics and 3D computer vision.

Our reconstructions were closer to the measured faces when we supplied the right group’s average face as a starting point. But we couldn’t reliably choose that group from DNA alone. I built a shared reference from aligned meshes and mapped where our reconstructions lost detail. How much DNA adds beyond an average face remains an open question.

I built and tested the [Flutter and FastAPI reporting workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md). A saved request ID let users close the app during processing and return for the same report.

Our prototype won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). In 2026, the Punjab Information Technology Board selected GeMorph for [Accelerate Punjab](https://www.gemorph.com/).

In a [separate 3D experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment) on 32 synthetic surfaces, adding four principal components lowered average error on every surface. On 17, the largest local error grew.

[![A cross section and error map show a narrow peak lost during reconstruction of a synthetic surface.](https://raw.githubusercontent.com/Me-AU/mesh-fit-diagnostics/main/experiment/results.svg)](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment)

*On this synthetic surface, a lower average error masked the loss of a narrow peak.*

[Study results and limits](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Explore the 3D study](https://me-au.github.io/engineering-case-studies/story-geomorph.html) · [Our 25-study review · How much comes from the input?](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications)

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a><a name="investigative-ai--reconstructing-events-from-conflicting-records"></a>

<a name="investigations"></a>

### [Investigative AI · Reconstructing events from conflicting accounts](https://me-au.github.io/engineering-case-studies/story-investigation.html)

A timestamp can settle when an event happened while reports disagree about why. We built a search planner that adapts to what it finds. I connected SQL queries, graph traversal and text retrieval so investigators can follow a timestamp to an event, its reports and the passages where accounts diverge.

During testing, our AI reviewer sometimes introduced new claims while correcting an answer. I restricted it to checking claims already in the draft. Investigators could keep a verified timeline and leave the cause open.

[How the search works](https://me-au.github.io/engineering-case-studies/story-investigation.html#search) · [Explore a fictional investigation](https://me-au.github.io/engineering-case-studies/story-investigation.html#dispute) · [What 38 tests with simulated reviews covered](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested)

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a><a name="data-engineering--real-estate-research-and-market-intelligence"></a><a name="data-engineering--market-research-across-42-million-rows"></a>

<a name="data"></a>

### [Client data engineering · Property research across 4.2 million rows](https://me-au.github.io/engineering-case-studies/story-data.html)

A lender needed to compare property investors market by market. I designed the collection pipeline and delivered 24 filterable files with **4.2 million property and mortgage rows** across two potentially overlapping groups. The lender could filter one state at a time. If collection stalled in one state, it could resume from saved URLs while the others kept running. [Filter a fictional sample](https://me-au.github.io/engineering-case-studies/story-data.html#state-file).

**[Marketplace intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md)** · An effects pedal could sell and disappear from active listings. I started with the product directory and collected transaction histories so the client could rank pedals by units sold and revenue. **3,225 of 6,718** distinct product links showed a sale over 30 days.

[Client projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work) · [How I coordinated two contributors and handed off a sports news workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md)

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a><a name="industrial-machine-learning--detecting-shortfalls-in-solar-power"></a><a name="industrial-ml--detecting-shortfalls-in-solar-power"></a>

<a name="solar"></a>

### [Industrial ML · When does a solar plant need inspection?](https://me-au.github.io/engineering-case-studies/story-solar.html)

Weeks of poor output can teach a model to expect too little power. I screened solar plant SCADA readings and trained a behavioral digital twin on healthy operating periods. Operators could compare actual output with what the plant should generate in the same weather. Of the five models I evaluated, a random forest had the lowest mean absolute percentage error.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a><a name="pricegram--comparing-laptops-across-five-pakistani-retailers"></a>

<a name="pricegram"></a>

### [Pricegram · One laptop search across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

Two laptops can match the same processor, memory and storage requirements and still be different models. As Pricegram’s founding data engineer, I developed the comparison service with four teammates. I [built five retailer integrations](https://github.com/Me-AU/pricegram-crawler#the-team-project) that kept model numbers, specifications and seller terms together.

Our [search engine](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product) ranked laptops across seven combinations of three requirements, then checked shortlisted models field by field. We reached the NUST FICS 2023 finals. In a follow-up study, we tested the crawler’s handling of invalid inputs and asked students to find saved products and price history.

<a name="automation"></a>

## Automation and financial analytics

- **[Executive email](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md)** · I built a Gmail and Calendar assistant that filed routine messages and drafted replies. After the executive flagged drafts addressed to herself, I revised how it interpreted threads and adjusted the length and format of replies. She kept final approval.
- **[Futures research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md)** · I built an Interactive Brokers dashboard so a trader could spot contracts rising over the last hour but down for the day, inspect indicators and export a watchlist.
- **[Opportunity monitoring](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md)** · I tracked missed searches separately from seen listings so the monitor could catch up without saving repeat results. [Replay the recovery in SQLite](https://github.com/Me-AU/persistent-job-scheduler).

## Selected publications

[Publication records and research background](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

**[A Cross-Modal Playbook](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)** · Review preprint · Co-first author with Navaira Rehman · [Summary & citation](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md#selected-publications) · [Publisher](https://www.preprints.org/manuscript/202612.0984) · [Crossref](https://api.crossref.org/works/10.20944/preprints202612.0984.v1)

If a model reconstructs an image from brain activity, which details came from the recording? We reviewed how 25 studies across brain imaging, WiFi sensing and molecular data tested the contribution of the input.

**[Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)** · GeMorph white paper · Co-author

Who can authorize a new use of genomic data when that decision also affects relatives? We compared approaches to consent and oversight in the US, EU and China.

<a name="from-the-engineering-case-studies"></a><a name="geometric-learning--making-model-behavior-easier-to-check"></a><a name="more-projects"></a><a name="try-the-work"></a>

[Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) · [All 37 engineering cases](https://github.com/Me-AU/engineering-case-studies)

For collaborations on computational genomics, 3D vision, investigative AI, model evaluation or data engineering, [reach me on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
