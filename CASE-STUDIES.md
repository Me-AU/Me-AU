<a name="selected-project-case-studies"></a>

# Research, products and entrepreneurship

[Profile](README.md) · [All projects](PROJECTS.md) · [Run the examples](WORK-SAMPLES.md) · [Engineering notes](https://github.com/Me-AU/engineering-case-studies)

I co-founded GeMorph after our NUST team built DNA-to-Face. I co-led the computational research and built the Flutter and FastAPI workflow that let users return to a finished report without keeping the app open. Our prototype raised a question that also shaped my research writing. How much can a model infer from its input, and how would we know?

[Competition results and startup programs](#awards-and-recognition) · [Leadership and mentoring](#leadership-and-mentoring) · [Engineering responsibilities](#my-engineering-and-team-responsibilities)

## Awards and recognition

### GeMorph and DNA-to-Face

**2026 · Startup programs**  
The Punjab Information Technology Board selected [GeMorph](https://www.gemorph.com/) as one of ten startups in Accelerate Punjab. We joined Cohort 2 of Saudi Arabia’s RDI Virtual Cluster and were selected for NVIDIA Inception and AWS Activate.

**2025 · Research and innovation**  
Our DNA-to-Face prototype won [first place in the industry category at NUST SEECS Open House](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). Our team placed **second** in the National Centre for Physics’ AI Innovative Ideas Competition in July.

**2024 · Early recognition**  
Our team placed **second** at the Creative Leadership Conference and reached the **top 16** of the Zindigi Prize.

**From university to startup**  
We took part in pre-incubation at NUST’s InnoHub and graduated from the National Incubation Center for Aerospace Technologies (NICAT) at NASTP. Alongside technical development, I worked with incubators and partners, prepared pitches and translated research results for nontechnical audiences.

### Earlier project teams

**Aawaz AI · First place, [ADB Tech4Women Challenge](https://www.linkedin.com/posts/nustofficial_nust-iamnust-startups-activity-7047086909780561920-x8JO)**  
The project explored how alternative data could support access to finance for women-led businesses in Pakistan. As lead data miner, I collected and cleaned more than 50,000 data points on freelancers and helped build the processing pipeline for this HEC-funded project.

**Pricegram · Finalist, [NUST FICS 2023](https://seecs.nust.edu.pk/wp-content/uploads/2025/05/BESE-2025-Graduate-Booklet.pdf#page=33)**  
I joined four teammates to build a product comparison service. I built the five retailer integrations, designed the central price pipeline and developed the advertising and affiliate revenue model.

**Finantler · Third place, [NIC Fintech Hackathon with Allied Bank, 2022](https://www.youtube.com/watch?v=AWRb_mbQO6k)**  
I built the data pipeline and warehouse for a freelancer credit-scoring project. My crawler collected more than 10,000 profiles, and the pipeline processed up to 140 data points per minute. I also explored psychometric scoring with guidance from Dr. Seemab Latif.

### Leadership and mentoring

**Client work** · By October 2026, I had worked with at least ten clients on Upwork, earned Top Rated status and recorded a 100% Job Success Score. An industrial catalog project led to a five-star review and repeat work.

I managed interns and partnerships at GeMorph, supervised an intern working on solar telemetry at Spectrave and taught Python to an enterprise client.

- **NUST Educational Community Service** · In 2025 I founded the initiative and coordinated more than 30 final-year students providing career guidance across five schools.
- **NUST Archery Club** · I led administration as the club rose to second in activity among more than 50 university societies.
- **SEECS Student Forum** · I directed the HR team during a term in which the council resolved eight financial cases and over 15 academic or departmental issues.
- **Science Bee and NUST Science Society** · I led the 23-volunteer Mathelatics team and managed a 133-volunteer scavenger hunt across 15 locations for about 500 participants.

## Selected publications

**How much of a reconstruction comes from the input?** A model might produce a plausible face by returning something close to the average. In our 3D work that makes the reference face a serious competitor. In our review, we looked at how other researchers isolate the contribution of the measurement itself.

### [A Cross-Modal Playbook: Mapping Non-Traditional Inputs to Complex Outputs](https://www.preprints.org/manuscript/202612.0984)

**Review preprint · Preprints.org · 9 December 2026 · Version 1, not peer-reviewed**  
Syed Ahsan Ullah Tanweer and Navaira Rehman contributed equally and share first authorship. [DOI 10.20944/preprints202612.0984.v1](https://doi.org/10.20944/preprints202612.0984.v1) · [Publication record](https://api.crossref.org/works/10.20944/preprints202612.0984.v1)

A model trained to generate images already knows a great deal about what a scene might look like. When it reconstructs an image from brain activity, which details can we attribute to the recording?

We compared 25 core studies across brain imaging, WiFi sensing and molecular data. Many teams used pretrained models to make the most of scarce paired examples. That choice also made evaluation harder. An image can look realistic even if the generator largely ignores the input.

The same distinction matters in my [3D evaluation work](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md). A model that reconstructs a known face accurately still needs a separate test to establish what it can infer from genomic data.

### [Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)

**GeMorph white paper**  
Arooj Azad, Ahsan Ullah Tanweer, Navaira Rehman and Syeda Fatima Roshan Haneef

A donor agrees to one research study. Years later, another team wants to use the dataset to train an AI model. The decision can affect relatives who never took part in the original study.

We compare governance frameworks in the United States, the European Union and China. We focus on how institutions assess the scope of consent, control access and review new uses of genomic data. [Read the PDF](https://www.gemorph.com/publications/genomic-data-ai-and-governance.pdf).

## From research to a product

I’m the technical co-founder of [GeMorph](https://me-au.github.io/engineering-case-studies/story-geomorph.html). Our first research project, DNA-to-Face (D2F), asked how much facial shape we could predict from DNA. We went on to build a separate investigative AI platform. Both projects ask how much of an output we can trace back to the evidence.

I brought many of the original ideas to my teams. Together we designed the research, built and tested the software, and revised it as we found weaknesses. At Pricegram that meant following an offer from a retailer’s page to a shopper’s shortlist. At GeMorph it meant following a prediction from the choice of reference face to the report a user could retrieve.

On client projects, that responsibility extended to handoff. I [planned a sports news backend and coordinated two contributors](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md). For an executive’s [email assistant](https://github.com/Me-AU/Me-AU/blob/main/README.md#automation-and-financial-analytics), I revised the way the system interpreted threads after the executive flagged replies addressed to herself. She retained final approval.

**2023 · [Pricegram](https://me-au.github.io/engineering-case-studies/story-pricegram.html)** — As founding data engineer, I developed the product with four teammates and integrated five Pakistani retailers into our comparison search. A missing model number could make two different laptops look interchangeable. Our team reached the NUST FICS finals.

**2024 · Testing Pricegram and designing D2F** — We followed our retail search project with a study of how students used the interface. At NUST, my research teammates and I began designing the system that would become GeMorph’s first prototype.

**2025 · GeMorph at NUST** — Our three-person team studied facial shape and pigmentation. Navaira Rehman and I co-led the computational investigation. Syeda Fatima Roshan Haneef led the biotechnology research. I built tools that showed where a reconstruction lost detail and a reporting app that let users return to a pending request. Our prototype won [first place in the industry category at SEECS Open House](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc).

**2026 · GeMorph** — I co-designed how our investigative AI searches a case and built the checks that link claims to the underlying records. The Punjab Information Technology Board selected [GeMorph](https://www.gemorph.com/) for its Accelerate Punjab incubation programme.

### My engineering and team responsibilities

| Project | Scope and technical decisions | Inspect the work |
|---|---|---|
| GeMorph research | Co-led the computational work from study design to evaluation and helped turn the prototype into a reporting app. Built the reference mesh, mapped reconstruction errors and tested the reporting workflow. | [Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Recreated app](https://me-au.github.io/engineering-case-studies/app.html) |
| Investigative AI | Developed the platform with my team. Connected three retrieval methods and stopped the reviewer from adding claims to a draft. | [Search decisions and reviewer tests](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) |
| Pricegram | Co-developed the comparison service and built five store integrations to distinguish similar models. | [Retailer scripts](https://github.com/Me-AU/pricegram-crawler#the-team-project) · [Checkout example](https://me-au.github.io/engineering-case-studies/price.html) |
| CloudSnap | Co-developed the five-service gallery. Implemented bandwidth accounting and tested what an alert response actually confirms. | [Seven offline service checks](https://github.com/Me-AU/usage-monitoring-microservice) |
| Sports news project | Planned a client’s backend, coordinated two contributors and handed off the collection workflow | [Project handoff and proposed feed format](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md) |

## GeMorph final-year research prototype

Our research asks how much facial shape and appearance we can infer from genomic information. One question we needed to answer along the way was how much detail a model loses even when it starts with a known surface. My [public reconstruction experiment](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment) isolates that second question on generated shapes.

As part of our three-person [NUST SEECS team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic), I co-designed the study of genomic information and 3D facial shape, planned experiments and built the prototype with my teammates. My geometry work included [building a reference shape](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md), [assigning surface materials](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) and evaluating mesh differences. On the [synthetic error map](https://github.com/Me-AU/mesh-fit-diagnostics) a peak of 0.22 sits behind a mean of 0.013. These are controlled offsets on an invented surface.

I carried the research into our application. I implemented status checks and report retrieval in Flutter, changed the FastAPI processing flow and wrote tests for submission and retrieval. A user can check the original request until the result is ready. The [recreated screens](https://github.com/Me-AU/GeMorph#from-research-to-a-product-workflow) follow the same request from receipt to a simulated report.

[Team and research workstreams](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Application contract](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md)

## Investigative AI

My team and I developed the platform together, from the initial search design through tests with conflicting evidence. An early version of our reviewer could introduce a new claim while trying to correct an existing one. I limited its judgments to statements already in the draft and changed how we handled missing citations. That let us keep a supported finding even when we had to withhold its explanation.

In [our investigation workflow](https://me-au.github.io/engineering-case-studies/story-investigation.html), the search strategy depends on the question. A database can establish a timestamp, a graph can connect records, and the text can explain why the accounts differ. I co-designed the planner, connected those retrieval paths and built the trace back to the supporting passages. [Inspect the review example](https://me-au.github.io/engineering-case-studies/evidence.html) or [read about the platform tests](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested).

## Pricegram

I designed, built and evaluated [Pricegram](https://github.com/Me-AU/pricegram) with four teammates. We reached the [NUST FICS 2023 finals](https://seecs.nust.edu.pk/wp-content/uploads/2025/05/BESE-2025-Graduate-Booklet.pdf#page=33). I designed the collection workflow across five retailers, separated product discovery from page parsing and built the integrations with Selenium and Beautiful Soup.

A shopper looking for a laptop gave our [search service](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product) three requirements. Our team ranked candidates against the seven possible combinations, then checked individual fields. What my parsers captured from each store affected which machines reached the shortlist.

The [fictional checkout example](https://github.com/Me-AU/pricegram-crawler#reproduce-the-comparison) illustrates a second decision. A PKR 300 delivery charge reverses a PKR 150 advantage. The other shop leaves its warranty unspecified, so the buyer still needs to check the terms.

[Team crawler changes](https://github.com/Me-AU/pricegram-crawler#the-team-project) · [How missing terms affect comparisons](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md)

## SpiralNet++ and 3D-CGAN adaptations

I adapted two existing PyTorch projects. Small CPU checks helped me isolate two questions that a training loss alone would leave open.

- **Did normalization change the unit of error?** I adapted [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) for reconstruction, including dataset statistics, loading and evaluation. With fixed predictions, the evaluator returned 0 for an exact fit and 2 for the prescribed offset after restoring scale. [Original implementation](https://github.com/sw-gong/spiralnet_plus)
- **What happens to the last batch?** I adapted the models and mesh handling in [3D-CGAN](https://github.com/Me-AU/3D-CGAN). A batch of two produced two discriminator scores, while one item produced a scalar. A caller that always expects a vector needs to handle that case. [Original implementation](https://github.com/cihanongun/3D-CGAN)

[Run both checks at the reviewed revisions](WORK-SAMPLES.md#geometry-adaptation-checks). They test interfaces and arithmetic with synthetic inputs and untrained components.

## CloudSnap usage monitoring

I developed [CloudSnap](https://github.com/Me-AU/CloudSnap) with my team and built the [usage service](https://github.com/Me-AU/usage-monitoring-microservice), one of the gallery’s five services. The Express service stores bandwidth in MongoDB. An update on a new day resets the daily counter. A separate endpoint asks Nodemailer to send an alert.

A caller sees HTTP 200 even when the mail transport rejects the message. [Run the seven offline checks](WORK-SAMPLES.md#cloudsnap-usage-monitoring) to compare the success and failure paths without sending email.

## OpenHouseManagement

My team and I designed and built a university evaluation workflow in Laravel and Blade with distinct tasks for students, project groups, evaluators and administrators. [Explore the routes and dashboard](https://github.com/Me-AU/OpenHouseManagement).

## SemesterScribe

My team and I built an e-book catalog prototype for university coursework. A React storefront presents the books. The Express API uses Mongoose to manage title, author and year. [More university work](PROJECTS.md#university-projects-and-exercises)
