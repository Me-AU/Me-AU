# Project index

[AI agents](#ai-agents-and-intelligent-systems) · [3D research](#machine-learning-research-and-3d-vision) · [Industrial AI](#industrial-ai-and-computer-vision) · [Data engineering](#data-engineering-and-intelligence) · [Software](#product-and-software-engineering) · [Markets and automation](#financial-analytics-and-automation)

## Client work

### Property and mortgage research

A lender needed to compare property investors across markets. I delivered **24 files organized by state**. The team could filter by property and mortgage details before reviewing individual profiles. Each file also recorded where to resume after an interruption. The pipeline saved **4,210,184 rows** across two groups that may overlap. [Filter a fictional sample](https://me-au.github.io/engineering-case-studies/story-data.html#state-file).

### Marketplace sales and revenue

Which effects pedals sold the most units, and which generated the most revenue? Active listings can miss products that sold and disappeared. I started with the product directory and collected transaction histories. The client could rank pedals both ways. **3,225 of 6,718** distinct product links showed a sale over 30 days. [See how I counted sales](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md).

### Automation and analytics

**Executive email** · An executive delegated inbox triage while retaining approval of replies. I built a Python assistant for Gmail and Google Calendar. Her feedback led me to revise draft length, formatting and how the assistant handled messages she had sent herself. The project notes cover 100 manually reviewed emails and give no acceptance rate. The [inbox demo](https://me-au.github.io/engineering-case-studies/inbox.html) illustrates a proposed fix. The [original scheduling helper](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) can still suggest a time that has passed.

**Futures screening** · A contract can climb in the last hour and still close below yesterday’s price. I built a Python dashboard using Interactive Brokers data so an independent trader could compare those moves across a watchlist, inspect the indicators and export a shortlist. [Screen a fictional watchlist](https://me-au.github.io/engineering-case-studies/market.html).

**Project handoff** · For a sports news client, I planned the backend, coordinated two contributors and handed off a workflow for collecting reports from official team channels. [Read the proposed feed design](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md).

[Explore recurring searches and recovery](#financial-analytics-and-automation) · [Inspect code and tests](WORK-SAMPLES.md) · [Contact me](https://www.linkedin.com/in/ahsan-ullah-tanweer/)

<a name="evidence-and-review"></a>

## AI agents and intelligent systems

My [investigative search planner work](https://me-au.github.io/engineering-case-studies/story-investigation.html#search) connects events to the passages that explain them. [Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer) isolates one part of that problem with fictional records and explicit citation rules.

- [Investigative AI and evidence review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) · Search planning across SQL, graphs and text, with citations tied to individual claims.
- [Executive inbox automation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) · A Python workflow for Gmail attachments, labels, draft replies and Calendar availability.
- [Creative AI and design review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/visual-review-workspace.md) · A React review workspace with history for every design revision.
- [Document retrieval for banking support](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/coursework-document-retrieval.md) · A university project connecting document upload, vector retrieval and answer generation.
- [Teaching Python with email APIs](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) · An email decoding lesson that runs without a live mailbox.

<a name="research-and-geometric-learning"></a>

## Machine learning research and 3D vision

Our [NUST project](https://github.com/Me-AU/GeMorph) explored what genomic information could reveal about facial shape. I co-designed experiments, built a reference surface and mapped reconstruction errors. My [SpiralNet++ adaptation](https://github.com/Me-AU/spiralnet_plus) checks the scale of those measurements, while my [3D-CGAN work](https://github.com/Me-AU/3D-CGAN) tests how the model handles paired inputs.

- [GeMorph’s research application](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) · Flutter submission, FastAPI processing, status checks and report retrieval.
- [3D reconstruction error analysis](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-diagnostics.md) · An OBJ comparison tool and a map of displacement at each vertex.
- [Geometric correspondence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) · A workflow for building a reference mesh from aligned surfaces.
- [3D appearance and texture mapping](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) · Two approaches to surface appearance using indexed regions and Blender UV maps.
- [3D rendering compatibility](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/renderer-python3.md) · An isolated batch-loop check for a legacy face renderer.

<a name="applied-vision-projects"></a>

## Industrial AI and computer vision

**Thermal inspection** · Two neighboring components can look like duplicate detections. I ran segmentation and inference experiments to select regions for review. [Change the overlap cutoff](https://me-au.github.io/engineering-case-studies/regions.html) on an illustrative frame and see which region disappears.

**Solar performance** · I modeled expected output from healthy periods in plant telemetry. The [solar study](https://me-au.github.io/engineering-case-studies/story-solar.html) explains why a weather-adjusted reference and a forecast need different inputs.

**Video understanding** · I wrote a [VisionRD training notebook](https://github.com/Me-AU/VRD-AI-Hackathon24) and adapted a [Bridge-Prompt loader](https://github.com/Me-AU/Bridge-Prompt) to preserve frame order in instructional clips.

- [Solar PV behavioral digital twin](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md) · Use healthy operating periods to identify shortfalls that weather alone might not explain.
- [SCADA time-series engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-telemetry.md) · Timestamp checks and feature windows for solar forecasting.
- [Industrial thermal inspection](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/image-region-extraction.md) · Follow two neighboring components from a synthetic thermal image to a mask and overlapping detections.
- [Temporal action segmentation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/action-segmentation-batching.md) · A temporal convolution training loop with variable-length video batches.
- [Interior segmentation samples](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md) · Proposal samples with hand-labeled room masks and separate review overlays.
- [Drone imagery annotation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/aerial-annotation-overlap.md) · An internship annotation task and a proposed check for the same object in neighboring images.

<a name="reproducible-data-demos"></a>

## Data engineering and intelligence

For a collector that restarts after a crash, I want to know whether the recovered file matches a clean run. In a [separate SQLite experiment](https://github.com/Me-AU/batch-recovery-demo), all one million synthetic rows matched. The original property project resumed from URLs in the state files.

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

As Pricegram’s founding data engineer I built [five store integrations](https://github.com/Me-AU/pricegram-crawler) for our [comparison search](https://github.com/Me-AU/pricegram). Our team reached the NUST FICS 2023 finals. For [CloudSnap](https://github.com/Me-AU/CloudSnap), I co-designed a five-service gallery and built its [bandwidth and alert service](https://github.com/Me-AU/usage-monitoring-microservice).

- [E-commerce price intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md) · Pricegram’s offer model and a separate study of retailer terms.
- [Sports news aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) · I planned the backend, coordinated two contributors and handed off a workflow for collecting news from team channels.
- [Discrete-event simulation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parking-flow-simulation.md) · An AnyLogic model of arrivals, parking and departures.

## Financial analytics and automation

I mapped futures contracts to exchanges and kept each timeframe visible. The saved histories let me trace an exported indicator back to the prices behind it.

- [Futures research and chart analysis](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · The archive contains 7,177 dated observations across nine symbols. The chart detector was a separate prototype.
- [Recurring opportunity searches](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) · Two overdue searches can find the same listing. Both searches need to finish, but the listing should appear once. [Replay the transaction in SQLite](https://github.com/Me-AU/persistent-job-scheduler).

## University projects and exercises

- [OpenHouseManagement](https://github.com/Me-AU/OpenHouseManagement) · Laravel and Blade views for evaluator preferences and assigned projects at NUST SEECS.
- [SemesterScribe](CASE-STUDIES.md#semesterscribe) · A React catalog with an Express API and Mongoose book records.
- **Data engineering** · SQL query plans, MongoDB schema validation and feature encoding.
- **Sorting algorithms** · Nine Python implementations and a comparison report.
- [PHP web spider](https://github.com/Me-AU/web-crawler) · Early PHP exercise with a local form and an unfinished crawl loop.
