# Project index

[Profile](https://github.com/Me-AU/) · [Five project stories](https://me-au.github.io/engineering-case-studies/) · [Try 12 demos](https://me-au.github.io/engineering-case-studies/#demos) · [Run the code](WORK-SAMPLES.md) · [Research and entrepreneurship](CASE-STUDIES.md)

[AI agents](#ai-agents-and-intelligent-systems) · [3D research](#machine-learning-research-and-3d-vision) · [Industrial AI](#industrial-ai-and-computer-vision) · [Data engineering](#data-engineering-and-intelligence) · [Products](#product-and-software-engineering) · [Market analytics](#financial-analytics-and-automation)

## Client work

| What the team needed | What I delivered | Inspect an example |
|---|---|---|
| Compare demand for music equipment by units sold and dollar volume | A sales history analysis covering 6,718 distinct product links in the selected category. Of those, 3,225 showed at least one sale in the 30-day window. | [Market analysis](https://me-au.github.io/engineering-case-studies/story-data.html#marketplace) |
| Collect research records across states without starting over after each interruption | Concurrent collection with per-state recovery and 4,210,184 saved rows across two cohorts | [How recovery worked](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) |
| Track property changes through uneven updates | A SQLite pipeline and parcel-level change reports | [Snapshot comparison](https://github.com/Me-AU/parcel-snapshot-diff) |

The counts describe saved records or distinct links. The public code examples use synthetic inputs.

### Automation and analytics

For an executive inbox, I connected Gmail and Calendar and separated automatic filing from replies that need approval. The [interactive inbox](https://me-au.github.io/engineering-case-studies/inbox.html) shows the intended scheduling behavior. The [original helper](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) still needs a correction for elapsed time slots.

My [financial research dashboard](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) maps futures contracts to exchanges, calculates indicators across timeframes and exports a filtered watchlist. The saved histories covered nine symbols and 7,177 observations. [Try a watchlist with fictional instruments](https://me-au.github.io/engineering-case-studies/market.html).

For recurring searches, I designed an [opportunity monitor](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) that tracks due work separately from saved listings. [Replay the SQLite transaction](https://github.com/Me-AU/persistent-job-scheduler).

<a name="evidence-and-review"></a>

## AI agents and intelligent systems

**[See an investigation unfold](https://me-au.github.io/engineering-case-studies/story-investigation.html)** · [Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer) · [Review the sources](https://me-au.github.io/engineering-case-studies/evidence.html)

On our investigation platform, my team and I combined structured records, graph traversal and text retrieval. I built the review logic that ties a statement back to its source. [Inspect the independent evidence evaluation](https://github.com/Me-AU/claim-evidence-tracer/tree/main/evaluation).

- [Investigative AI and evidence review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) · Search planning across SQL, graphs and text, with citations tied to individual claims.
- [AI assistance for executive email](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) · A Python assistant for Gmail attachments, drafts, labels and calendar availability.
- [Creative AI and design review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/visual-review-workspace.md) · A React review workspace with history for every design revision.
- [Document retrieval for banking support](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/coursework-document-retrieval.md) · A university project connecting document upload, vector retrieval and answer generation.
- [Teaching Python with email APIs](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) · An email decoding lesson that runs without a live mailbox.

<a name="research-and-geometric-learning"></a>

## Machine learning research and 3D vision

[Reproduce the held-out surface experiment](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment) · [Check triangle ordering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md)

**[From research to GeMorph](https://me-au.github.io/engineering-case-studies/story-geomorph.html)** · [GeMorph](https://github.com/Me-AU/GeMorph) · [NUST project record](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) · [Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Explore the 3D surface](https://me-au.github.io/engineering-case-studies/geometry.html)

Our [NUST prototype](https://www.gemorph.com/) won first place in the industry category at SEECS Open House 2025. I co-designed the study, worked on modeling and built [tools for evaluating reconstructions](https://github.com/Me-AU/mesh-fit-diagnostics). In related geometric deep learning work, I tested the scale of reconstruction error in [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) and model interfaces in [3D-CGAN](https://github.com/Me-AU/3D-CGAN).

- [GeMorph’s research application](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) · Flutter submission, FastAPI processing, status checks and report retrieval.
- [3D reconstruction error analysis](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-diagnostics.md) · An OBJ comparison tool and a map of displacement at each vertex.
- [Geometric correspondence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) · A workflow for building a reference mesh from aligned surfaces.
- [3D appearance and texture mapping](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) · Two approaches to surface appearance using indexed regions and Blender UV maps.
- [3D rendering compatibility](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/renderer-python3.md) · An isolated batch-loop check for a legacy face renderer.

<a name="applied-vision-projects"></a>

## Industrial AI and computer vision

**[How the solar model works](https://me-au.github.io/engineering-case-studies/story-solar.html)** · [Telemetry Baselines](https://github.com/Me-AU/telemetry-baselines) · [Inspect one day of generated readings](https://me-au.github.io/engineering-case-studies/solar.html)

For solar power, I used weather and inverter telemetry to model healthy operation and identify unexplained shortfalls. My [thermal imagery work](https://me-au.github.io/engineering-case-studies/regions.html) focused on segmentation and selecting regions for inspection. For temporal action segmentation and instructional video, I wrote a [VisionRD training notebook](https://github.com/Me-AU/VRD-AI-Hackathon24) and adapted the [Bridge-Prompt loader](https://github.com/Me-AU/Bridge-Prompt).

- [Solar PV behavioral digital twin](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md) · A weather-adjusted operating model built from solar plant telemetry.
- [SCADA time-series engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-telemetry.md) · Timestamp checks and feature windows for solar forecasting.
- [Industrial computer vision](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/image-region-extraction.md) · Segmentation experiments and region selection for thermal image review.
- [Temporal action segmentation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/action-segmentation-batching.md) · A temporal convolution training loop with variable-length video batches.
- [Segmentation data delivery](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md) · Hand-labeled room masks and separate overlays for visual inspection.
- [Aerial imagery annotation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/aerial-annotation-overlap.md) · A computer vision internship and a proposal for reviewing duplicate annotations.

<a name="reproducible-data-demos"></a>

## Data engineering and intelligence

**[Two client engagements](https://me-au.github.io/engineering-case-studies/story-data.html)** · [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo) · [Interrupt a job](https://me-au.github.io/engineering-case-studies/batch.html) · [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff)

For the collection system I split work by state and resumed from URLs saved to disk. In a [separate SQLite experiment](https://github.com/Me-AU/batch-recovery-demo), I interrupted a batch and compared every recovered row with an uninterrupted run.

<a name="engineering-case-studies"></a><a name="reconciling-records"></a><a name="research-and-communication"></a>

### Research pipelines and market analysis

- [Multi-million-row data acquisition](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) · Concurrent collection by state and file-based recovery across 4,210,184 saved rows.
- [Marketplace sales intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md) · A sales analysis covering 6,718 product links, with comparisons by units and dollar volume.
- [Research dataset preparation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/early-data-preparation.md) · Restartable data collection and tabular cleanup in my first professional role.

### Property changes and reliable delivery

- [Property data engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parcel-change.md) · SQLite snapshot tracking and field-level changes for parcel feeds.
- [Incremental record delivery](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/recurring-record-exports.md) · A three-day simulation with downloadable daily change files.

### Retail catalogs and stock by size

- [Retail inventory by size](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/size-level-inventory.md) · Seven apparel exports covering 287 distinct product links.
- [Product catalog engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/model-specification-tables.md) · Model specifications in CSV and Excel with listing-to-detail checks.

### Identity, matching and attribution

- [Candidate matching and batch verification](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/candidate-provenance.md) · Batch lookups that retain the source behind each candidate.
- [Directory data quality](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/directory-identity.md) · A directory export checked for missing and colliding registration numbers.
- [Job market research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/opportunity-research-joins.md) · Company research joined to the original sequence of job postings.
- [Outreach operations](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/campaign-response-ledger.md) · Conference prospect research, deduplication and reply tracking.
- [Regional business listings](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/regional-listing-reports.md) · Regional workbooks with a common seven-column schema.

### Coverage and retries

- [Capture operations](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/capture-run-accounting.md) · A screenshot pipeline with a retry report for incomplete captures.
- [Publication date reconciliation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/publication-date-audit.md) · A second lookup pass tied to each page in the original exception list.

### Preserving context across sources

- [Multi-source event aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/event-normalization.md) · Publisher-specific parsers feeding one event format.
- [Context in social research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/contextual-record-review.md) · Discussion records with dates, group references and parent posts.

<a name="products-and-systems"></a>

## Product and software engineering

**[Inside Pricegram](https://me-au.github.io/engineering-case-studies/story-pricegram.html)** · [Pricegram](https://github.com/Me-AU/pricegram) · [Retailer code](https://github.com/Me-AU/pricegram-crawler) · [Compare two offers](https://me-au.github.io/engineering-case-studies/price.html)

I co-designed Pricegram on the founding team and built its retail data pipeline. We reached the NUST FICS 2023 finals. For [CloudSnap](https://github.com/Me-AU/CloudSnap), I co-designed the gallery architecture and built its [bandwidth and email service](https://github.com/Me-AU/usage-monitoring-microservice).

- [E-commerce price intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md) · Pricegram’s offer model and a separate study of retailer terms.
- [Sports news aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) · A prototype plan and backend handoff for two contributors.
- [Discrete-event simulation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parking-flow-simulation.md) · An AnyLogic model of arrivals, parking and departures.



## Financial analytics and automation

**[Explore the market screen](https://me-au.github.io/engineering-case-studies/market.html)** · [Persistent Job Scheduler](https://github.com/Me-AU/persistent-job-scheduler)

My market dashboard connected exchange and contract mapping with price histories, indicator calculations and exports. A researcher could [inspect a reversal](https://me-au.github.io/engineering-case-studies/market.html) across time windows. My opportunity monitor handled a different problem, filtering new listings and preparing notifications even after searches were interrupted.

- [Financial market analytics](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · A Python dashboard backed by 7,177 dated observations across nine symbols.
- [Persistent monitoring and alerts](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) · A recurring opportunity monitor with replayable scheduling and deduplication.

## University projects and exercises

- [OpenHouseManagement](https://github.com/Me-AU/OpenHouseManagement) · Laravel and Blade views for evaluator preferences and assigned projects at NUST SEECS.
- [SemesterScribe](CASE-STUDIES.md#semesterscribe) · A React catalog with an Express API and Mongoose book records.
- **Data engineering** · SQL query plans, MongoDB schema validation and feature encoding.
- **Sorting algorithms** · Nine Python implementations and a comparison report.
- [PHP web spider](https://github.com/Me-AU/web-crawler) · Early PHP exercise with a local form and an unfinished crawl loop.
