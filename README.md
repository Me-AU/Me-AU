**I’m the technical co-founder of [GeMorph](https://www.gemorph.com/). We study what DNA can reveal about facial shape and pigmentation.** I co-led the computational research behind our award-winning DNA-to-Face prototype at NUST.

My team and I also built AI to reconstruct events from conflicting records. I co-designed the search system and built checks that trace each claim to its source.

[D2F findings](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#what-our-team-studied) · [Code](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Demos](https://me-au.github.io/engineering-case-studies/#demos) · [All projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md)

| Selected work | What I worked on |
|---|---|
| [GeMorph](#user-content-gemorph--modeling-3d-facial-shape-from-genomic-data) | 3D facial models and genomic data |
| [Investigative AI](#user-content-investigative-ai--reconstructing-events-from-conflicting-accounts) | Search planning and claim verification |
| [Client work](#user-content-client-data-engineering--property-research-across-42-million-rows) | 4.2 million property and mortgage rows |
| [Industrial ML](#user-content-industrial-ml--when-does-a-solar-plant-need-inspection) | A digital twin for solar power |
| [Pricegram](https://github.com/Me-AU/Me-AU/blob/main/README.md#pricegram--one-laptop-search-across-five-pakistani-retailers) | Product search across five retailers |
| [Automation](https://github.com/Me-AU/Me-AU/blob/main/README.md#automation-and-financial-analytics) | Email, trading tools and scheduled jobs |
| [Publications](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications) | A 25-study review and a white paper |

<a name="syed-ahsan-ullah-tanweer"></a><a name="selected-work"></a><a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a><a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a><a name="gemorph--modeling-facial-shape-from-genomic-data"></a><a name="gemorph--what-can-dna-tell-us-about-facial-shape"></a>

<a name="gemorph--can-genomic-data-improve-on-a-reference-face"></a><a name="geomorph--can-genomic-data-improve-on-a-reference-face"></a>

<a name="geomorph"></a>

### [GeMorph · Modeling 3D facial shape from genomic data](https://github.com/Me-AU/GeMorph)

When a DNA search finds no match, could physical traits offer investigators a lead? Our [three-person NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) studied 3D facial shape and pigmentation in separate cohorts. We compared ways to represent a face, looked for genetic associations and tested models for individual traits.

**The starting face changed the result.** Reconstruction error fell when we supplied the correct group’s average face. We couldn’t reliably choose that group from DNA alone for a new person. I built a shared reference from aligned meshes and mapped where each reconstruction lost detail.

**What did the DNA add?** We still need to compare predictions with the unchanged reference on people held out of training. In [our review of 25 studies](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications), Navaira Rehman and I examined how researchers separate the contribution of the input signal from details a model can generate on its own. We share first authorship of the preprint.

I built and tested the [Flutter and FastAPI reporting workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md). A saved request ID let users close the app during processing and return for the same report.

That prototype became the basis for GeMorph. It won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). In 2026, the Punjab Information Technology Board selected GeMorph for [Accelerate Punjab](https://www.gemorph.com/).

In a [separate mesh experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment) on 32 synthetic surfaces, adding four principal components lowered average error on every surface. On 17, the largest local error grew.

[![A cross section and error map show a narrow peak lost during reconstruction of a synthetic surface.](https://raw.githubusercontent.com/Me-AU/mesh-fit-diagnostics/main/experiment/results.svg)](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment)

*On this synthetic surface, a lower average error masked the loss of a narrow peak. This test measures reconstruction from a known surface.*

[Research findings and limitations](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Compare starting faces](https://me-au.github.io/engineering-case-studies/story-geomorph.html#starting-face) · [Full project story](https://me-au.github.io/engineering-case-studies/story-geomorph.html)

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a><a name="investigative-ai--reconstructing-events-from-conflicting-records"></a>

<a name="investigations"></a>

### [Investigative AI · Reconstructing events from conflicting accounts](https://me-au.github.io/engineering-case-studies/story-investigation.html)

At GeMorph, we built an investigative platform that can change its next search as evidence comes in. I connected SQL queries, graph traversal and text retrieval. A timestamp can lead to an event, then to related reports and the passages where accounts diverge. [Follow the search from question to finding](https://me-au.github.io/engineering-case-studies/story-investigation.html#workflow).

Our AI reviewer sometimes introduced new claims while correcting a draft. I restricted it to checking claims already in the answer. In our fictional example, the records establish a 14-minute delay. The cause remains disputed.

[How the search works](https://me-au.github.io/engineering-case-studies/story-investigation.html#search) · [Explore a fictional investigation](https://me-au.github.io/engineering-case-studies/story-investigation.html#dispute) · [What 38 tests with simulated reviews covered](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested)

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a><a name="data-engineering--real-estate-research-and-market-intelligence"></a><a name="data-engineering--market-research-across-42-million-rows"></a>

<a name="data"></a>

### [Client data engineering · Property research across 4.2 million rows](https://me-au.github.io/engineering-case-studies/story-data.html)

I delivered **4.2 million property and mortgage rows in 24 filterable files** so a lender could compare investors across markets. The two groups may overlap. I designed the pipeline so each state could resume from saved URLs while the others kept running. [Filter a fictional sample](https://me-au.github.io/engineering-case-studies/story-data.html#state-file).

**[Marketplace intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md)** · An effects pedal could sell and disappear from active listings. I started with the product directory and collected transaction histories so the client could rank pedals by units sold and revenue. **3,225 of 6,718** distinct product links showed a sale over 30 days.

[Client projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work) · [How I coordinated two contributors and handed off a sports news workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md)

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a><a name="industrial-machine-learning--detecting-shortfalls-in-solar-power"></a><a name="industrial-ml--detecting-shortfalls-in-solar-power"></a>

<a name="solar"></a>

### [Industrial ML · When does a solar plant need inspection?](https://me-au.github.io/engineering-case-studies/story-solar.html)

A solar plant can underperform for so long that a model learns to treat the shortfall as normal. I screened SCADA readings and trained a behavioral digital twin on healthy periods to estimate what the plant should produce in the same weather. A persistent gap gives operators a reason to inspect the plant. Of five models I evaluated, a random forest had the lowest mean absolute percentage error.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a><a name="pricegram--comparing-laptops-across-five-pakistani-retailers"></a>

<a name="pricegram"></a>

### [Pricegram · One laptop search across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

As founding data engineer, I developed Pricegram with four teammates to help shoppers in Pakistan compare offers. I [built five retailer integrations](https://github.com/Me-AU/pricegram-crawler#the-team-project). Two laptops could match every requested specification and still be different models, so we kept model numbers and seller terms beside each offer.

Our [search engine](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product) ranked laptops across seven combinations of three requirements, then checked shortlisted models field by field. We reached the NUST FICS 2023 finals. In 2024, we tested the crawler’s handling of invalid inputs and asked students to find saved products and price history.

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

[Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) · [All 37 engineering cases](https://github.com/Me-AU/engineering-case-studies) · [Interactive portfolio](https://me-au.github.io/engineering-case-studies/)

I’m interested in collaborations on computational genomics, 3D vision, investigative AI and data engineering, especially where a team needs to evaluate a model and build software around it. [Reach me on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
