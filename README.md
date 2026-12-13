# Syed Ahsan Ullah Tanweer

**AI and software engineer · Technical co-founder at GeMorph · Independent engineering work**

I build systems that turn messy inputs into things people can use, from research experiments with 3D geometry to products and data pipelines. At GeMorph, I work across research and product engineering. My freelance work has focused on data collection, workflow automation, and building for runs that can fail and resume.

I graduated in Software Engineering from NUST SEECS in 2025.

[Project index](PROJECTS.md) · [Engineering case studies](https://github.com/Me-AU/engineering-case-studies) · [Reproducible examples](WORK-SAMPLES.md) · [LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/)

## Selected work

| Repository | What to explore |
| --- | --- |
| [GeMorph](https://github.com/Me-AU/GeMorph) | Team research prototype for 3D facial modeling, with a runnable geometry example. |
| [Engineering Case Studies](https://github.com/Me-AU/engineering-case-studies) | 37 projects across AI, data pipelines, and automation, with worked examples and demos. |
| [Pricegram](https://github.com/Me-AU/pricegram) | Price-comparison product and retailer data pipelines. |
| [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) | Mesh reconstruction adaptations with reproducible evaluation checks. |

### GeMorph · From a research question to a prototype

Our three-person NUST team explored how genomic data relates to 3D facial modeling. I contributed to the research prototype and now serve as a technical co-founder. The project overview traces the work from data and geometry preparation to prototype evaluation, with a runnable example that builds a reference mesh from invented shapes. [GeMorph project overview](https://github.com/Me-AU/GeMorph) · [My contribution](CASE-STUDIES.md#gemorph-final-year-research-prototype)

### Pricegram · The data behind a comparison product

I worked on the crawlers and data pipeline in a team product for comparing prices across stores. I helped separate product discovery from detail extraction, organize retailer-specific scripts, and handle failures in browser-driven collection. Pricegram reached the finals of NUST’s FICS 2023 program. [Crawler](https://github.com/Me-AU/pricegram-crawler) · [Case study](CASE-STUDIES.md#pricegram)

### Geometric learning · Making model behavior easier to check

I adapted SpiralNet++ for reconstruction experiments and worked on a PyTorch implementation of paired 3D generation. The public work shows changes to mesh reconstruction, data loading, and model code. The accompanying CPU checks use known inputs to verify evaluation behavior and model interfaces. [Forks and results](CASE-STUDIES.md#spiralnet-and-3d-cgan-adaptations) · [Reproduce the checks](WORK-SAMPLES.md#geometry-adaptation-checks)

## From the engineering case studies

- **Ground an answer in its sources.** Review which record supports a finding and see how the answer changes when a cause remains unknown. [Evidence retrieval and review](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md)
- **Recover an interrupted collection.** Partition a long-running batch and resume from committed results. [Restartable data collection](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md)
- **Take an intake request through to a report.** Follow a submission through the app, API, persisted state, and result retrieval. [Intake to report](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md)

[Browse all 37 engineering case studies](https://github.com/Me-AU/engineering-case-studies) · [Research and team project write-ups](CASE-STUDIES.md)

Two illustrated examples show how the results can be inspected directly. [Market screening chart](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md) · [Pixel-level annotation masks](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/segmentation-labels.md)

## Try the work

- **Recover an interrupted batch.** Run a checkpoint-and-resume workflow with Python and SQLite. The sample shows what was already processed, what remains, and why a repeat run does not duplicate output. [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo)
- **See exactly what changed.** Compare two parcel snapshots and inspect the resulting additions, removals, and field-level differences. [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff)
- **Locate a mesh-fit error.** The example below uses an invented triangulated surface with a known local deformation. The error map shows where the fit differs and the verification notes explain what the checks establish. [Geometry work sample](WORK-SAMPLES.md#locating-error-in-a-mesh-fit)

[![Synthetic mesh fit visual showing a reference triangulated surface, the fitted surface, and a heatmap of the localized error](assets/mesh-fit-preview.png)](WORK-SAMPLES.md#locating-error-in-a-mesh-fit)

For more software and applied vision work, browse the [project index](PROJECTS.md).
