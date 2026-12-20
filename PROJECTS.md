# Project index

[Profile](https://github.com/Me-AU/) · [Five project stories](https://me-au.github.io/engineering-case-studies/) · [Try 12 demos](https://me-au.github.io/engineering-case-studies/#demos) · [Run the code](WORK-SAMPLES.md) · [Research and entrepreneurship](CASE-STUDIES.md)

I co-led the computational research behind GeMorph’s DNA-to-Face prototype and built its reporting workflow. On our investigative platform, I co-designed how the system searches case records and checks its answers. I work with my team from the initial research question through implementation, testing and delivery.

[Recognition and project teams](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md#awards-and-recognition) · [Fintech data engineering](#fintech-data-engineering)

| Area | Selected work |
|---|---|
| [GeMorph](#machine-learning-research-and-3d-vision) | DNA-to-Face (D2F), pigmentation, local ancestry and 3D reporting |
| [Investigative AI](#ai-agents-and-intelligent-systems) | Case search and claim review across conflicting records |
| [Industrial AI](#industrial-ai-and-computer-vision) | Solar performance and thermal inspection |
| [Client work](#client-work) | Property research and marketplace sales histories |
| [Data engineering](#data-engineering-and-intelligence) | Resumable collection and change tracking |
| [Products](#product-and-software-engineering) | Pricegram retail search and CloudSnap photo sharing |
| [Automation and markets](#financial-analytics-and-automation) | Futures analysis, scheduled searches and an [email assistant](#automation-and-analytics) |
| [Publications](CASE-STUDIES.md#selected-publications) | A 25-study review preprint and a genomic governance white paper |

<a name="research-and-geometric-learning"></a>

## Machine learning research and 3D vision

**[From research to GeMorph](https://me-au.github.io/engineering-case-studies/story-geomorph.html)** · [GeMorph](https://github.com/Me-AU/GeMorph) · [NUST project record](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) · [Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Explore the 3D surface](https://me-au.github.io/engineering-case-studies/geometry.html)

Our [NUST prototype](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) won first place in the industry category at SEECS Open House 2025. I co-led the computational work on DNA-to-Face, from representing facial shape to evaluating reconstructions. Our team built the reporting prototype. I built [tools for evaluating reconstructions](https://github.com/Me-AU/mesh-fit-diagnostics). In related geometric deep learning work, I checked whether the evaluator could recover a known displacement after restoring the original coordinate scale in [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) and model interfaces in [3D-CGAN](https://github.com/Me-AU/3D-CGAN).

**[Local ancestry inference](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#ancestry-research)** · In a separate study I compared variants of SALAI-Net with the original architecture. See [our team’s public fork](https://github.com/Me-AU/SALAI-Net) for the data preparation work.

[Reproduce the held-out surface experiment](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment) · [Check triangle ordering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md)

- [GeMorph’s research application](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) · Flutter submission, FastAPI processing, status checks and report retrieval.
- [3D reconstruction error analysis](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-diagnostics.md) · An OBJ comparison tool and a map of displacement at each vertex.
- [Geometric correspondence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) · A workflow for building a reference mesh from aligned surfaces.
- [3D appearance and texture mapping](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) · Two approaches to surface appearance using indexed regions and Blender UV maps.
- [3D rendering compatibility](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/renderer-python3.md) · An isolated batch-loop check for a legacy face renderer.

<a name="evidence-and-review"></a>

## AI agents and intelligent systems

[Why a search can fail](https://me-au.github.io/engineering-case-studies/story-investigation.html#diagnosis) · Compare a skipped search with a useful record that never makes it into the answer.

**[See an investigation unfold](https://me-au.github.io/engineering-case-studies/story-investigation.html)** · [Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer) · [Review the sources](https://me-au.github.io/engineering-case-studies/evidence.html)

I developed GeMorph’s investigative AI platform with my team, from search design through response evaluation. We combined structured records, graph traversal and text retrieval. I built the review logic that ties a statement back to its source. [Inspect the independent evidence evaluation](https://github.com/Me-AU/claim-evidence-tracer/tree/main/evaluation).

- [Investigative AI and evidence review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) · Search planning across SQL, graphs and text, with citations tied to individual claims.
- [Executive inbox automation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) · A Python workflow for Gmail attachments, labels, draft replies and Calendar availability.
- [Creative AI and design review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/visual-review-workspace.md) · A React review workspace with history for every design revision.
- [Document retrieval for banking support](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/coursework-document-retrieval.md) · A university project connecting document upload, vector retrieval and answer generation.
- [Teaching Python with email APIs](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) · An email decoding lesson that runs without a live mailbox.

## Client work

I planned the backend of a sports news app, coordinated two contributors and handed off the collection workflow. For an industrial client, I delivered nested catalog specifications and 453 linked documents as CSVs within eight hours. The client gave the project five stars and hired me again.

For a lender, the deliverable was a set of property files that could be filtered by market. For a trader, it was a [futures dashboard](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) that put conflicting signals on the same screen. For an executive, it was an assistant that could prepare a reply and leave the decision to her.

[Explore automation and analytics](https://me-au.github.io/engineering-case-studies/#automation) · [See how I recover interrupted searches](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) · [Review a project handoff](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md)

| Client question | What I delivered |
|---|---|
| How can a lender compare markets? | Filterable state files with **4,210,184 property and mortgage rows** across two cohorts. Collection could resume by state. [Filter a fictional state file](https://me-au.github.io/engineering-case-studies/story-data.html#state-file) |
| Which pedals led in units and revenue? | Product histories included expired listings. **3,225 of 6,718** distinct links showed a sale in 30 days. [How I measured demand](https://me-au.github.io/engineering-case-studies/story-data.html#marketplace) |
| What can an executive delegate? | Gmail filing, threaded drafts and Calendar suggestions. She retained approval. [Design and scheduling limits](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) |

The two cohorts in the property files can overlap. The music study counts distinct links. Interactive examples use fictional data.

### Automation and analytics

**Executive automation.** A draft addressed to the executive herself exposed a problem in how the assistant interpreted a thread. I revised that behavior along with reply length and formatting after her feedback. The project notes describe a manual review of 100 emails, with no acceptance rate recorded. The [interactive inbox](https://me-au.github.io/engineering-case-studies/inbox.html) shows the intended scheduling behavior. The [original helper](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) can still suggest a time that has passed.

**Financial analytics.** A futures contract can rise in the last hour while closing below yesterday’s price. I mapped Interactive Brokers contracts to exchanges, calculated indicators over multiple timeframes and added a CSV export so a trader could investigate those reversals. The archive contains **7,177 observations across nine symbols**. [Try a fictional watchlist](https://me-au.github.io/engineering-case-studies/market.html) or read about the [separate chart detection prototype](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md).

**Recurring searches.** My [opportunity monitor](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) kept separate histories of searches due and listings seen. When the same listing turns up in two overdue searches, both searches need to finish and the listing only needs to be saved once. [Replay the SQLite transaction](https://github.com/Me-AU/persistent-job-scheduler).

<a name="applied-vision-projects"></a>

## Industrial AI and computer vision

Two questions guide this work. When does a drop in power warrant inspection? Which regions in a thermal image deserve a closer look?

**[How the solar model works](https://me-au.github.io/engineering-case-studies/story-solar.html)** · [Telemetry Baselines](https://github.com/Me-AU/telemetry-baselines) · [Inspect one day of generated readings](https://me-au.github.io/engineering-case-studies/solar.html)

For solar power, I used weather and inverter telemetry to model healthy operation and identify unexplained shortfalls. In [thermal inspection](https://me-au.github.io/engineering-case-studies/regions.html), I ran segmentation experiments to identify regions for review. Two overlapping detections can be separate components. Removing one too early can hide it from the inspector. For temporal action segmentation and instructional video, I wrote a [VisionRD training notebook](https://github.com/Me-AU/VRD-AI-Hackathon24) and adapted the [Bridge-Prompt loader](https://github.com/Me-AU/Bridge-Prompt).

- [Solar PV behavioral digital twin](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md) · Use healthy operating periods to identify shortfalls that weather alone might not explain.
- [SCADA time-series engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-telemetry.md) · Timestamp checks and feature windows for solar forecasting.
- [Industrial thermal inspection](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/image-region-extraction.md) · Follow two neighboring components from a synthetic thermal image to a mask and overlapping detections.
- [Temporal action segmentation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/action-segmentation-batching.md) · A temporal convolution training loop with variable-length video batches.
- [Interior segmentation samples](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md) · Proposal samples with hand-labeled room masks and separate review overlays.
- [Drone imagery annotation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/aerial-annotation-overlap.md) · An internship annotation task and a proposed check for the same object in neighboring images.

<a name="reproducible-data-demos"></a>

## Data engineering and intelligence

**[Two client engagements](https://me-au.github.io/engineering-case-studies/story-data.html)** · [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo) · [Interrupt a job](https://me-au.github.io/engineering-case-studies/batch.html) · [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff)

For the collection system I split work by state and resumed from URLs saved to disk. In a [separate SQLite experiment](https://github.com/Me-AU/batch-recovery-demo), I interrupted a batch and compared every recovered row with an uninterrupted run.

<a name="engineering-case-studies"></a><a name="reconciling-records"></a><a name="research-and-communication"></a>

### Research pipelines and market analysis

- [Real estate research by state](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) · Concurrent collection by state and file-based recovery across 4,210,184 saved rows.
- [Effects pedal sales and revenue](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md) · A sales analysis covering 6,718 product links, with comparisons by units and dollar volume.
- [Data preparation for credit research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/early-data-preparation.md) · I prepared marketplace profile data for a team studying credit scoring for freelancers.

### Property changes and reliable delivery

- [Property data engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parcel-change.md) · In a live-source demonstration, I fetched 75 parcel IDs and saw zero changes on repeat. I simulated delivery retries.
- [Incremental data delivery](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/recurring-record-exports.md) · Simulate a county feed outage without losing the last complete export.

### Retail catalogs and stock by size

- [Retail inventory by size](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/size-level-inventory.md) · Seven apparel exports covering 287 distinct product links.
- [Product catalog engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/model-specification-tables.md) · Model specifications in CSV and Excel with listing-to-detail checks.

### Identity, matching and attribution

- [Investor research and email verification](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/candidate-provenance.md) · Of 3,878 records, 1,666 had a candidate address. I kept each verification result tied to its source.
- [Mortgage lending directories](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/directory-identity.md) · Reconcile 615 rows with 614 distinct populated license IDs and one unresolved record.
- [Recruiting research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/opportunity-research-joins.md) · All 100 posting URLs kept their original order as candidate information was added.
- [Conference outreach](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/campaign-response-ledger.md) · Trace replies to invitations and flag ambiguous matches for review.
- [Businesses for sale by region](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/regional-listing-reports.md) · Four reports covered 1,234 regional entries. Cross-region overlap limits any count of unique businesses.

### Coverage and retries

- [Automated screenshot collection](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/capture-run-accounting.md) · Identify which pages still need a capture after a batch finishes.
- [Content audit across 332 dated rows](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/publication-date-audit.md) · Reconcile search-result dates with unresolved URLs. Original publication dates need separate verification.

### Preserving context across sources

- [Multi-source event aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/event-normalization.md) · Publisher-specific parsers feeding one event format.
- [Context in social research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/contextual-record-review.md) · Discussion records with dates, group references and parent posts.

<a name="products-and-systems"></a>

## Product and software engineering

**[Inside Pricegram](https://me-au.github.io/engineering-case-studies/story-pricegram.html)** · [Pricegram](https://github.com/Me-AU/pricegram) · [Retailer code](https://github.com/Me-AU/pricegram-crawler) · [Compare two offers](https://me-au.github.io/engineering-case-studies/price.html)

My teammates and I took Pricegram from product design to a working comparison service and reached the NUST FICS 2023 finals. I built the retail data pipeline. We followed up with [crawler and usability tests](https://github.com/Me-AU/pricegram#testing-pricegram). On another team project, I co-developed [CloudSnap](https://github.com/Me-AU/CloudSnap), a five-service photo gallery. I implemented and tested its [bandwidth and email service](https://github.com/Me-AU/usage-monitoring-microservice).

- [E-commerce price intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md) · Pricegram’s offer model and a separate study of retailer terms.
- [Sports news aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) · I planned the backend, coordinated two contributors and handed off a workflow for collecting news from team channels.
- [Discrete-event simulation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parking-flow-simulation.md) · An AnyLogic model of arrivals, parking and departures.



### Fintech data engineering

- **[Aawaz AI](https://www.linkedin.com/posts/nustofficial_nust-iamnust-startups-activity-7047086909780561920-x8JO)** · I led the collection and cleaning of more than 50,000 data points for a project on financial inclusion. Our team won the Asian Development Bank’s Tech4Women Challenge.
- **[Finantler](https://www.youtube.com/watch?v=AWRb_mbQO6k)** · I built the crawler, data pipeline and warehouse for freelancer credit scoring. The team placed third in the 2022 NIC Fintech Hackathon with Allied Bank.

## Financial analytics and automation

**[Explore the market screen](https://me-au.github.io/engineering-case-studies/market.html)** · [Persistent Job Scheduler](https://github.com/Me-AU/persistent-job-scheduler)

My market dashboard connected exchange and contract mapping with price histories, indicator calculations and exports. A researcher could [inspect a reversal](https://me-au.github.io/engineering-case-studies/market.html) across time windows. My opportunity monitor handled a different problem, filtering new listings and preparing notifications even after searches were interrupted.

- [Futures analytics and chart research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · The archive held 7,177 observations across nine symbols. Try a fictional watchlist and read about the separate chart detector.
- [Persistent monitoring and alerts](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) · A recurring opportunity monitor with replayable scheduling and deduplication.

## University projects and exercises

- [OpenHouseManagement](https://github.com/Me-AU/OpenHouseManagement) · Laravel and Blade views for evaluator preferences and assigned projects at NUST SEECS.
- [SemesterScribe](CASE-STUDIES.md#semesterscribe) · A React catalog with an Express API and Mongoose book records.
- **Data engineering** · SQL query plans, MongoDB schema validation and feature encoding.
- **Sorting algorithms** · Nine Python implementations and a comparison report.
- [PHP web spider](https://github.com/Me-AU/web-crawler) · Early PHP exercise with a local form and an unfinished crawl loop.
