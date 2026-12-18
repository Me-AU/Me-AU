<a name="syed-ahsan-ullah-tanweer"></a>**At [GeMorph](https://www.gemorph.com/), I build AI that helps investigators verify claims when case records disagree.**

My work also spans 3D facial modeling, solar energy and large-scale data engineering.

[Investigative AI](https://me-au.github.io/engineering-case-studies/story-investigation.html) · [3D research](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Publications](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) · [Code & tests](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Client work](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work)

## Selected work

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a>

### [Investigative AI · Reconstructing events from conflicting records](https://me-au.github.io/engineering-case-studies/story-investigation.html)

I co-designed GeMorph’s search planner and connected three ways of finding evidence. SQL queries establish times and counts, graph traversal connects events to reports, and text retrieval brings competing explanations into view.

Our AI reviewer sometimes introduced new claims while correcting an answer. I restricted it to checking statements already in the draft. That let us preserve a verified timeline even when the cause remained disputed.

[Try the fictional investigation](https://me-au.github.io/engineering-case-studies/story-investigation.html#dispute) · Remove both reports. The 14-minute delay still stands. What can you say about its cause?

<a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a>

<a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a><a name="gemorph--modeling-facial-shape-from-genomic-data"></a>

### [GeMorph · What can DNA tell us about facial shape?](https://github.com/Me-AU/GeMorph)

Our three-person [NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) explored whether genomic data could offer an investigative lead when a DNA sample has no database match. I co-designed the experiments, built a reference shape from aligned 3D meshes and mapped where reconstructions lost detail. I also built the Flutter and FastAPI workflow for retrieving completed reports.

Our prototype won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). The project grew into [GeMorph](https://www.gemorph.com/), which the Punjab Information Technology Board selected in 2026 for its Accelerate Punjab incubation programme.

[Explore the research](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Reproduce a separate 3D reconstruction experiment on synthetic surfaces](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment)

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a><a name="data-engineering--real-estate-research-and-market-intelligence"></a>

### [Data engineering · Market research across 4.2 million rows](https://me-au.github.io/engineering-case-studies/story-data.html)

A lender needed to compare markets state by state. I built a pipeline that delivered filterable property and mortgage files with **4.2 million output rows** across two potentially overlapping cohorts. If collection stopped, the pipeline used saved URLs to resume each state independently. [Filter a fictional sample](https://me-au.github.io/engineering-case-studies/story-data.html#state-file).

For a marketplace study, I screened 111,415 links to rank effects pedals by units sold and revenue. Of 6,718 distinct product links, **3,225 showed a sale in 30 days**. Retrying failed requests recovered six eligible links that a single pass would have missed.

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a><a name="industrial-machine-learning--detecting-shortfalls-in-solar-power"></a>

### [Industrial ML · Detecting shortfalls in solar power](https://me-au.github.io/engineering-case-studies/story-solar.html)

A plant that underperforms for weeks can teach a model to expect too little power. I trained a behavioral digital twin on healthy periods in the plant’s SCADA data so operators could compare actual output with expected production under the same weather conditions. A random forest had the lowest mean absolute percentage error of the five models I compared.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a>

### [Pricegram · Comparing laptops across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

Two laptops can share a processor, memory and storage capacity yet be different models. As Pricegram’s founding data engineer, I built five retailer integrations that preserved model numbers, specifications and seller terms. Our search service checked shortlisted offers against the shopper’s requirements. Our team reached the [NUST FICS 2023 finals](https://github.com/Me-AU/pricegram).

## Selected publications

**[A Cross-Modal Playbook](https://www.preprints.org/manuscript/202612.0984)** · Review preprint · Co-first author with Navaira Rehman  
When a model reconstructs an image from brain activity, which details come from the recording? We reviewed 25 core studies to see how researchers test whether a model uses its input.

**[Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)** · GeMorph white paper · Co-author  
A donor consents to one study. Years later, another team wants to train an AI model on the data. We compare how the US, EU and China approach consent and oversight when reuse can affect the donor’s relatives.

<a name="from-the-engineering-case-studies"></a><a name="geometric-learning--making-model-behavior-easier-to-check"></a><a name="more-projects"></a>

## Try the work

[Inspect a 3D reconstruction](https://me-au.github.io/engineering-case-studies/geometry.html) · [Recover an interrupted batch](https://me-au.github.io/engineering-case-studies/batch.html) · [Review a fictional inbox](https://me-au.github.io/engineering-case-studies/inbox.html)

[Interactive portfolio](https://me-au.github.io/engineering-case-studies/) · [Project index](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md) · [Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

For research collaborations and engineering projects, [contact me on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
