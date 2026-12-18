<a name="syed-ahsan-ullah-tanweer"></a>**I build AI tools for investigators as technical co-founder of [GeMorph](https://www.gemorph.com/).**

My research explores how genomic variation relates to 3D facial shape. I also design software that lets investigators trace an AI answer back to the case file and see where the records disagree.

**[Research](https://me-au.github.io/engineering-case-studies/story-geomorph.html)** · **[Publications](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)** · **[Code & tests](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md)** · **[Client work](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work)** · [Contact](https://www.linkedin.com/in/ahsan-ullah-tanweer/)

## Selected work

<a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a>

<a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a>

### [GeMorph · Modeling facial shape from genomic data](https://github.com/Me-AU/GeMorph)

Our three-person team at [NUST](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) developed the research prototype that became GeMorph. It won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc).

I co-designed the experiments, mapped reconstruction errors across 3D surfaces and built the reporting app in Flutter and FastAPI. Users could close the app while a request was processing and return later to retrieve the report.

**A better average can hide a worse local error.** In a separate experiment on 32 synthetic surfaces, increasing a PCA model from six to ten components reduced the mean error on every surface. On **17 of 32**, the largest error at any one point increased.

[![A cross-section shows a sharp peak missing from the reconstructed surface. The error map locates the loss.](https://raw.githubusercontent.com/Me-AU/mesh-fit-diagnostics/main/experiment/results.svg)](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment)

*The figure shows one synthetic example. [Reproduce the shape compression experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment). Genomic prediction accuracy remains a separate research question.*

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a>

### [Investigative AI · Reconstructing events from conflicting records](https://me-au.github.io/engineering-case-studies/story-investigation.html)

A log can establish **when** something happened while two reports disagree about **why**. I co-designed GeMorph’s search planner and connected database queries, graph traversal and text retrieval so investigators can follow each claim to its source.

When our AI reviewer introduced new claims while editing answers, I limited it to assessing statements already in the draft. Investigators could keep the verified timeline and inspect both explanations.

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a>

### [Industrial machine learning · Detecting shortfalls in solar power](https://me-au.github.io/engineering-case-studies/story-solar.html)

A plant that underperforms for weeks can teach a model to expect too little power. I built a behavioral digital twin from healthy periods in the plant’s SCADA data so an operator could compare actual output with what the weather allowed. A random forest gave the lowest mean absolute percentage error among five approaches.

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a>

### [Data engineering · Real estate research and market intelligence](https://me-au.github.io/engineering-case-studies/story-data.html)

A lender needed to compare markets state by state. I built a pipeline that organized property and mortgage information into filterable files totaling **4.2 million rows** across two cohorts. Each state could resume independently after an interruption.

A second client wanted to rank effects pedals by units sold and by revenue. I screened 111,415 marketplace links and found that **3,225 of 6,718** product pages showed at least one sale in 30 days.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a>

### [Pricegram · One search across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

A laptop’s model number might appear in a title at one store and in a specification table at another. As Pricegram’s founding data engineer, I built the five retailer integrations behind our product search and co-designed the shopping experience. Our team reached the NUST FICS 2023 finals.

## Selected publications

**[A Cross-Modal Playbook](https://www.preprints.org/manuscript/202612.0984)** · Review preprint · Co-first author with Navaira Rehman  
We reviewed 25 core studies, including image reconstruction from brain activity and pose estimation from WiFi signals. We examined how researchers tell which details came from the measurements and which the model filled in.

**[Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)** · GeMorph white paper · Co-author  
Genomic data can reveal information about a donor’s relatives. We compare how the US, the EU and China address consent and oversight when researchers reuse that data to train AI.

<a name="from-the-engineering-case-studies"></a><a name="geometric-learning--making-model-behavior-easier-to-check"></a><a name="more-projects"></a>

## Try the work

[Review an executive inbox](https://me-au.github.io/engineering-case-studies/inbox.html) · [Screen futures across timeframes](https://me-au.github.io/engineering-case-studies/market.html) · [Recover missed searches](https://github.com/Me-AU/persistent-job-scheduler)

[Interactive portfolio](https://me-au.github.io/engineering-case-studies/) · [Project index](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md) · [Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

For research collaborations and engineering projects, [contact me on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
