# Project index

[Profile](https://github.com/Me-AU/) · [Try 12 demos](https://me-au.github.io/engineering-case-studies/) · [Run the code](WORK-SAMPLES.md) · [Product decisions and teams](CASE-STUDIES.md)

[AI agents](#ai-agents-and-intelligent-systems) · [3D research](#machine-learning-research-and-3d-vision) · [Industrial AI](#industrial-ai-and-computer-vision) · [Data engineering](#data-engineering-and-intelligence) · [Products](#product-and-software-engineering) · [Market analytics](#financial-analytics-and-automation)

<a name="evidence-and-review"></a>

## AI agents and intelligent systems

**[Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer)** · [Review the sources](https://me-au.github.io/engineering-case-studies/evidence.html)

My team and I built an AI investigation platform spanning structured queries, graph traversal and text search. I built the path from a generated statement back to the records supporting it. The public viewer isolates that review step. In the private platform, 38 composition tests exercised the handling of partial answers and citations with simulated reviews.

- [Investigative AI and evidence review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) · Keep the supported part of an answer when two documents disagree.
- [AI assistance for executive email](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) · Route an attachment, a draft and a meeting request through Gmail and Calendar.
- [Creative AI and design review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/visual-review-workspace.md) · Keep the approved revision attached to its report as a design evolves.
- [Document retrieval for banking support](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/coursework-document-retrieval.md) · Trace retrieved passages into a banking assistant’s answer.
- [Teaching Python with email APIs](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) · Decode an email and handle a missing header using the standard library.

<a name="research-and-geometric-learning"></a>

## Machine learning research and 3D vision

**[GeMorph](https://github.com/Me-AU/GeMorph)** · [NUST project record](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) · [Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Explore the 3D surface](https://me-au.github.io/engineering-case-studies/geometry.html)

As technical co-founder, I took the work from joint experiment design to geometry processing, evaluation and the Flutter and FastAPI reporting flow. [Mesh Fit Diagnostics](https://github.com/Me-AU/mesh-fit-diagnostics) exposes the displacement at each point. My [SpiralNet++ adaptation](https://github.com/Me-AU/spiralnet_plus) checks how reconstruction error changes with scale. My [3D-CGAN work](https://github.com/Me-AU/3D-CGAN) covers mesh input and model interfaces.

- [GeMorph’s research application](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) · Follow a request from the Flutter app through processing to the final report.
- [3D reconstruction error analysis](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-diagnostics.md) · Find the error a single average conceals on a 3D surface.
- [Geometric correspondence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) · Check face ordering before averaging two meshes.
- [3D appearance and texture mapping](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) · Test a material change without moving a vertex.
- [3D rendering compatibility](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/renderer-python3.md) · Isolate a Python 3 issue in a legacy mesh renderer.

<a name="applied-vision-projects"></a>

## Industrial AI and computer vision

**[Telemetry Baselines](https://github.com/Me-AU/telemetry-baselines)** · [Inspect one day of generated readings](https://me-au.github.io/engineering-case-studies/solar.html)

For a solar PV behavioral digital twin, I selected healthy periods, compared features and evaluated regression and tree-based methods. My vision work covers segmentation, thermal imagery and review of overlapping detections. The [VisionRD notebook](https://github.com/Me-AU/VRD-AI-Hackathon24) and [Bridge-Prompt loader](https://github.com/Me-AU/Bridge-Prompt) show how I tested temporal inputs for video models.

- [Solar PV behavioral digital twin](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md) · Estimate expected output from solar plant telemetry.
- [SCADA time-series engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-telemetry.md) · Find the training windows a missing quarter hour invalidates.
- [Industrial computer vision](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/image-region-extraction.md) · Inspect competing regions before discarding an overlapping detection.
- [Temporal action segmentation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/action-segmentation-batching.md) · Exclude padded frames from a training batch.
- [Segmentation data delivery](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md) · Verify the numeric class behind each pixel in a room mask.
- [Aerial imagery annotation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/aerial-annotation-overlap.md) · Match overlapping aerial tiles without double counting an object.

<a name="reproducible-data-demos"></a>

## Data engineering and intelligence

**[Batch Recovery](https://github.com/Me-AU/batch-recovery-demo)** · [Interrupt a job](https://me-au.github.io/engineering-case-studies/batch.html) · [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff)

One client pipeline saved 4.2 million rows across two cohorts. For a second client I screened 111,415 marketplace links and reconciled product histories for sales research. The public SQLite benchmark is a separate one-million-row experiment with a forced exit and a comparison against a clean run.

<a name="engineering-case-studies"></a><a name="reconciling-records"></a><a name="research-and-communication"></a>

- [Multi-million-row data acquisition](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) · Resume a state-by-state collection that saved 4,210,184 rows.
- [Marketplace sales intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md) · Screen 111,415 links and compare sales by units sold and dollar volume.
- [Property data engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parcel-change.md) · Find additions, removals and edits in two equal-length snapshots.
- [Incremental record delivery](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/recurring-record-exports.md) · Preserve a county’s last successful export through an outage.
- [Candidate matching and batch verification](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/candidate-provenance.md) · Keep each lookup result attached to the candidate it verified.
- [Retail inventory by size](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/size-level-inventory.md) · Distinguish a sold-out size from one a shop never listed.
- [Product catalog engineering](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/model-specification-tables.md) · Tell a missing listing apart from an omitted specification.
- [Directory data quality](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/directory-identity.md) · Handle missing registration IDs before merging records.
- [Capture operations](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/capture-run-accounting.md) · Distinguish failed requests from missing screenshots.
- [Multi-source event aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/event-normalization.md) · Keep an ambiguous date out of a published calendar.
- [Publication date reconciliation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/publication-date-audit.md) · Reconcile fallback matches with the original exception list.
- [Research dataset preparation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/early-data-preparation.md) · Preserve both source values when two snapshots disagree.
- [Regional business listings](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/regional-listing-reports.md) · Count a listing once even if it appears in two regions.
- [Job market research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/opportunity-research-joins.md) · Enrich a vacancy without losing its place in the original export.
- [Context in social research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/contextual-record-review.md) · Interpret a comment in the context of the post it answers.
- [Outreach operations](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/campaign-response-ledger.md) · Tie a reply to a particular invitation.

<a name="products-and-systems"></a>

## Product and software engineering

**[Pricegram](https://github.com/Me-AU/pricegram)** · [Retailer code](https://github.com/Me-AU/pricegram-crawler) · [Compare two offers](https://me-au.github.io/engineering-case-studies/price.html)

I was the data engineer on Pricegram’s founding team. We reached the NUST FICS 2023 finals with a comparison product for shoppers in Pakistan. For [CloudSnap](https://github.com/Me-AU/CloudSnap), I designed the gallery with the team and built the [usage and alerts service](https://github.com/Me-AU/usage-monitoring-microservice). Seven offline checks cover daily totals and the alert response.

- [E-commerce price intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md) · Compare prices when shipping, condition and warranty terms differ.
- [Sports news aggregation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) · Bring two publishers into one feed with a shared story format.
- [Discrete-event simulation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parking-flow-simulation.md) · Model the queue that a full car park conceals.



## Financial analytics and automation

**[Explore the market screen](https://me-au.github.io/engineering-case-studies/market.html)** · [Persistent Job Scheduler](https://github.com/Me-AU/persistent-job-scheduler)

I built a multi-timeframe dashboard from market data acquisition and contract mapping to analysis and export. In a separate opportunity monitor I designed the schedule, filtering and recovery workflow. The scheduler demonstrates how a missed run and a previously saved listing require different state.

- [Financial market analytics](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · Inspect conflicting signals across timeframes.
- [Persistent monitoring and alerts](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) · Catch up on missed runs without saving duplicate listings.

## University projects and exercises

- [OpenHouseManagement](https://github.com/Me-AU/OpenHouseManagement) · Laravel and Blade views for evaluator preferences and assigned projects at NUST SEECS.
- [SemesterScribe](CASE-STUDIES.md#semesterscribe) · A React catalog with an Express API and Mongoose book records.
- **Data engineering** · SQL query plans, MongoDB schema validation and feature encoding.
- **Sorting algorithms** · Nine Python implementations and a comparison report.
- [PHP web spider](https://github.com/Me-AU/web-crawler) · Early PHP exercise with a local form and an unfinished crawl loop.
