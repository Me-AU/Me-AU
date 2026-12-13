# Project index

[Profile](https://github.com/Me-AU) · [Team projects](CASE-STUDIES.md) · [Run the examples](WORK-SAMPLES.md) · [Case library](https://github.com/Me-AU/engineering-case-studies)

**Start with a question.** [Where did a 3D fit move?](#research-and-geometric-learning) · [Which claims still have evidence?](#evidence-and-review) · [What survives a crash?](#reproducible-data-demos)

## Research and geometric learning

- [GeMorph](https://github.com/Me-AU/GeMorph) · With my [NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) I designed experiments in 3D facial modeling and built the research application. Explore the [research workstreams](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md), [reference shapes](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) and [UV materials](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md). Follow [one request from receipt to report](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) in a recreated app.
- [Mesh Fit Diagnostics](https://github.com/Me-AU/mesh-fit-diagnostics) · [Locate a concentrated error](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-diagnostics.md) that almost disappears in the average across a surface.
- [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) and [3D-CGAN](https://github.com/Me-AU/3D-CGAN) · My adaptations cover reconstruction evaluation and model interfaces. [Run the CPU checks](WORK-SAMPLES.md#geometry-adaptation-checks) or compare the original [SpiralNet++](https://github.com/sw-gong/spiralnet_plus) and [3D-CGAN](https://github.com/cihanongun/3D-CGAN) implementations.
- [Renderer compatibility](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/renderer-python3.md) · What a Python 3 loop test establishes before loading a native library.

## Evidence and review

- [Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer) · [Remove a source or introduce a conflict](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md). I built this example to illustrate how I designed claim review in a collaborative AI system.
- [Coursework retrieval](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/coursework-document-retrieval.md) · Trace a mocked search result back to the passage supplied to an assistant.
- [Inbox and calendar](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md) · See how a meeting option expires in a minute. The walkthrough exposes a scheduling bug.
- [Visual drafts](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/visual-review-workspace.md) · Inspect two alternatives and the selected revision in a recreated review session.

## Reproducible data demos

- [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo) · [Find the restart point](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) after a writer exits in the middle of a transaction.
- [Persistent Job Scheduler](https://github.com/Me-AU/persistent-job-scheduler) · [Replay two missed time slots](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md) while skipping items already saved.
- [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff) · [Compare equal-length exports](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parcel-change.md) with additions, removals and two field changes. In a separate [interactive export](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/recurring-record-exports.md), take a source offline.
- [Telemetry Baselines](https://github.com/Me-AU/telemetry-baselines) · [Keep gaps visible](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-telemetry.md) and [compare estimates at the same observation time](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md) on a simulated day.

## Applied vision projects

- [VisionRD AI Hackathon](https://github.com/Me-AU/VRD-AI-Hackathon24) · I planned the training workflow with the team and built a notebook to test our loader. [See which frames count toward the loss](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/action-segmentation-batching.md). [Original project](https://github.com/visionrd-ai/AI-Hackathon24)
- [Bridge-Prompt](https://github.com/Me-AU/Bridge-Prompt) · My loader experiment orders frame numbers and repeats the final frame of a short clip. [Original project](https://github.com/ttlmh/Bridge-Prompt)
- [Room masks](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md) · Check pixel IDs against a legend. Compare [overlapping boxes in one image](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/image-region-extraction.md) with [annotations across neighboring aerial tiles](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/aerial-annotation-overlap.md).

## Products and systems

- [Pricegram](https://github.com/Me-AU/pricegram) · I co-designed the price comparison product and built retailer crawlers as the founding team’s data engineer. [Try the crawler example](https://github.com/Me-AU/pricegram-crawler) and see how [shipping, condition and warranty](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md) affect the comparison.
- [CloudSnap](https://github.com/Me-AU/CloudSnap) · I co-designed our five-service gallery and built the [usage service](https://github.com/Me-AU/usage-monitoring-microservice). Its offline test shows why an HTTP success response cannot prove an alert arrived.
- [Market dashboard](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · Step through six fictional observations to see when a filter changes.
- [Sports feed planning](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) · Trace two input formats into a small prototype specification.
- [Parking simulation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/parking-flow-simulation.md) · Work out one driver's wait by hand.

## Engineering case studies

The [full collection](https://github.com/Me-AU/engineering-case-studies) groups 37 cases by engineering problem. These shorter examples use invented records to explain decisions from project work.

### Reconciling records

- **Identity** · [Normalize a directory key](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/directory-identity.md), [preserve competing matches](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/candidate-provenance.md) and [merge extracts without losing a conflict](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/early-data-preparation.md).
- **Time** · [Handle an ambiguous event date](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/event-normalization.md), [reconcile a fallback date lookup](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/publication-date-audit.md) and [separate transactions from retry attempts](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md).
- **Coverage** · [Account for failed captures](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/capture-run-accounting.md), [count listings across regions](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/regional-listing-reports.md), [compare size-level stock](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/size-level-inventory.md) and [preserve gaps in model specifications](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/model-specification-tables.md).

### Research and communication

- **Evidence** · [Enrich postings in their original order](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/opportunity-research-joins.md) and [keep each comment with its parent](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/contextual-record-review.md).
- **Outreach** · [Associate a response with the right invitation](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/campaign-response-ledger.md).
- **Teaching** · [Decode a fictional message in Python](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) and handle a missing header.

## University projects and exercises

- [OpenHouseManagement](https://github.com/Me-AU/OpenHouseManagement) · Laravel and Blade views for evaluator preferences and assigned projects at NUST SEECS.
- [SemesterScribe](CASE-STUDIES.md#semesterscribe) · A React catalog with an Express API and Mongoose book records.
- **Data engineering** · SQL query plans, MongoDB schema validation and feature encoding.
- **Sorting algorithms** · Nine Python implementations and a comparison report.
- [PHP web spider](https://github.com/Me-AU/web-crawler) · A form accepts a starting URL for a small crawler.
