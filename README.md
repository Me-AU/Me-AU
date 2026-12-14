# Syed Ahsan Ullah Tanweer

**AI and software engineer · Technical co-founder at [GeMorph](https://github.com/Me-AU/GeMorph) · NUST SEECS ’25**

At GeMorph I work on 3D modeling, from the first experiments to the app that displays the result. I also build AI tools for investigators and data pipelines for research teams. One of those pipelines saved over four million rows.

[Project index](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md) · [Run the code](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Engineering case studies](https://github.com/Me-AU/engineering-case-studies) · [LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/)

## Selected work

<a name="gemorph--from-a-research-question-to-a-prototype"></a>

### [GeMorph](https://github.com/Me-AU/GeMorph) · 3D research and product engineering

My two teammates and I built a [NUST research prototype](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) to study the relationship between genomic information and 3D facial shape. I worked across the research and the product, from planning experiments and preparing meshes to evaluating reconstructions and building the Flutter and FastAPI reporting workflow.

[![Reference mesh, perturbed fit and a map of the local displacement](https://raw.githubusercontent.com/Me-AU/Me-AU/main/assets/mesh-fit-preview.png)](https://github.com/Me-AU/mesh-fit-diagnostics)

*On this synthetic surface the mean error is 0.013 units, but one patch moves by 0.22. I built the comparison tool to show where that difference occurs.*

[Research approach](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Walk through the app](https://github.com/Me-AU/GeMorph#from-research-to-a-product-workflow) · [Reproduce the figure](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md#locating-error-in-a-mesh-fit)

<a name="which-claims-can-an-answer-keep"></a>

### [AI for investigating case records](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md)

My team and I built a platform that lets investigators ask questions across case records. I worked on search planning, structured queries, graph traversal and text retrieval. I built the traces that connect each claim to its sources and refined how the system reviews an answer. If one citation fails, the reader can still see what the remaining records support.

[Follow a question through the system](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#from-question-to-checked-answer) · [Try the offline citation viewer](https://github.com/Me-AU/claim-evidence-tracer)

<a name="restarting-a-million-row-job"></a>

### [Data collection at scale](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md)

I built a pipeline that saved **4,210,184 rows** across two cohorts for a client. I partitioned the inputs by state, ran requests concurrently and resumed from saved records. In a separate sales study I screened **111,415 distinct product links** and reconciled retries before counting products with recent sales.

[How I counted the rows](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/batch-recovery.md) · [Sales research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md) · [Reproduce a one-million-row SQLite crash test](https://github.com/Me-AU/batch-recovery-demo)

<a name="pricegram--the-data-behind-a-comparison-product"></a>

### [Pricegram](https://github.com/Me-AU/pricegram) · NUST FICS 2023 finalist

I was the data engineer on Pricegram’s founding team. I helped design how shoppers would compare offers across Pakistani stores and built the crawlers behind those comparisons. I separated catalog discovery from extraction so a change to one store’s layout could be handled in its own parser. The [original scripts](https://github.com/Me-AU/pricegram-crawler#the-team-project) cover five retailers. The [offline comparison](https://github.com/Me-AU/pricegram-crawler) shows how delivery charges can reverse the cheapest offer.

<a name="from-the-engineering-case-studies"></a>

## More projects

<a name="industrial-analytics--when-was-the-estimate-made"></a>

- **[Solar plant analytics](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/industrial-signal-modeling.md)** · I cleaned sensor data and compared models for expected plant output. [Reproduce the difference between an operating baseline and a forecast](https://github.com/Me-AU/telemetry-baselines).
- **[Gmail and Calendar assistant](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md)** · I built a workflow that reads messages and attachments, sorts mail, drafts replies and suggests meeting times for review.
- **[Market research dashboard](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md)** · I built a Python dashboard to compare symbols across timeframes. The interactive example shows where two signals disagree.
- **[CloudSnap](https://github.com/Me-AU/CloudSnap)** · I designed a five-service photo gallery with my team and built the bandwidth and alert service in Node.js and MongoDB.

<a name="geometric-learning--making-model-behavior-easier-to-check"></a>

I also adapted [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) and [3D-CGAN](https://github.com/Me-AU/3D-CGAN) for 3D experiments. [Run the PyTorch checks](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md#geometry-adaptation-checks).

## Try the work

[Runnable examples](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [All projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md) · [Team projects](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) · [37 engineering cases](https://github.com/Me-AU/engineering-case-studies)
