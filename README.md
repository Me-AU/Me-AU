**At [GeMorph](https://www.gemorph.com/), we study what DNA can reveal about facial shape and pigmentation.** I co-led the computational research behind DNA-to-Face at NUST and co-founded GeMorph with my teammates.

We also build AI to reconstruct events from conflicting records. I co-designed the search planner and built checks that trace claims to their sources.

[DNA-to-Face](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#what-our-team-studied) · [Code](https://github.com/Me-AU/Me-AU/blob/main/WORK-SAMPLES.md) · [Demos](https://me-au.github.io/engineering-case-studies/#demos) · [Projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md)

**Selected awards and recognition**

- **DNA-to-Face** won [first place in the industry category at SEECS Open House 2025](https://www.linkedin.com/posts/ahsan-ullah-tanweer_were-proud-to-announce-that-gemorph-won-activity-7331298245375143937-69jc). Our team placed **second** in NCP’s AI Innovative Ideas Competition.
- **GeMorph** was one of [Accelerate Punjab’s top 10 startups in 2026](https://www.gemorph.com/). We also earned places in NVIDIA Inception and AWS Activate.
- **Aawaz AI** won the [Asian Development Bank’s Tech4Women Challenge](https://www.linkedin.com/posts/nustofficial_nust-iamnust-startups-activity-7047086909780561920-x8JO). I led data mining for the winning project.

[All awards, startup programs and team contributions](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md#awards-and-recognition)

| Work | Highlights |
|---|---|
| [GeMorph](#user-content-gemorph--modeling-3d-facial-shape-from-genomic-data) | DNA-to-Face research and reporting app |
| [Investigative AI](#user-content-investigative-ai--reconstructing-events-from-conflicting-accounts) | Case search and claim verification |
| [Client work](#user-content-client-data-engineering--property-research-across-42-million-rows) | Delivered 4.2M rows in 24 files |
| [Industrial ML](#user-content-industrial-ml--when-does-a-solar-plant-need-inspection) | Built a solar digital twin |
| [Pricegram](https://github.com/Me-AU/Me-AU/blob/main/README.md#pricegram--one-laptop-search-across-five-pakistani-retailers) | Built five retailer integrations |
| [Automation](https://github.com/Me-AU/Me-AU/blob/main/README.md#automation-and-financial-analytics) | Executive email, trading and job recovery |
| [Publications](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications) | Co-first author on a 25-study review preprint |

<a name="syed-ahsan-ullah-tanweer"></a><a name="selected-work"></a><a name="gemorph--from-a-research-question-to-a-prototype"></a><a name="gemorph--3d-research-and-product-engineering"></a><a name="gemorph--3d-facial-modeling-from-genomic-data"></a><a name="gemorph--from-university-research-to-a-startup"></a><a name="gemorph--from-computational-genomics-to-a-3d-research-prototype"></a><a name="gemorph--modeling-facial-shape-from-genomic-data"></a><a name="gemorph--what-can-dna-tell-us-about-facial-shape"></a>

<a name="gemorph--can-genomic-data-improve-on-a-reference-face"></a><a name="geomorph--can-genomic-data-improve-on-a-reference-face"></a>

<a name="geomorph"></a>

### [GeMorph · Modeling 3D facial shape from genomic data](https://github.com/Me-AU/GeMorph)

When a DNA search finds no match, could physical traits give investigators a lead? Our [three-person NUST team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) studied facial shape and pigmentation in separate cohorts. We tested ways to represent a face in 3D, looked for genetic associations and compared models for individual traits.

I worked with my co-founders from study design through evaluation. I built the reference face from aligned 3D scans, mapped reconstruction errors and developed the [Flutter app and FastAPI service](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md) that returned each report. A saved request ID let users leave the app during processing and return to the same result. [Try the recreated workflow](https://me-au.github.io/engineering-case-studies/app.html)

**How much did the starting face explain?** Giving the model the correct group’s average face lowered reconstruction error. We couldn’t reliably choose that group from DNA alone for a new person, so I built a shared reference. [Compare the surfaces](https://me-au.github.io/engineering-case-studies/story-geomorph.html#mesh-lab)

**What did the DNA add?** We still need to compare predictions with the unchanged reference on people held out of training. In [our review of 25 studies](https://github.com/Me-AU/Me-AU/blob/main/README.md#selected-publications), Navaira Rehman and I examined how researchers separate the contribution of the input signal from details a model can generate on its own. We share first authorship of the preprint.

As GeMorph’s technical co-founder, I lead development and present our research to partners and incubators. [How we built GeMorph](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md#awards-and-recognition)

In a [separate mesh experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment) on 32 synthetic surfaces, adding four principal components lowered average error on every surface. On 17, the largest local error grew.

[![A cross section and error map show a narrow peak lost during reconstruction of a synthetic surface.](https://raw.githubusercontent.com/Me-AU/mesh-fit-diagnostics/main/experiment/results.svg)](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment)

*On this synthetic surface, a lower average error masked the loss of a narrow peak. This test measures reconstruction from a known surface.*

[Research findings and limitations](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Compare starting faces](https://me-au.github.io/engineering-case-studies/story-geomorph.html#starting-face) · [Full project story](https://me-au.github.io/engineering-case-studies/story-geomorph.html)

<a name="which-claims-can-an-answer-keep"></a><a name="ai-for-investigating-case-records"></a><a name="investigative-ai--tracing-an-answer-to-its-sources"></a><a name="investigative-ai--searching-case-records"></a><a name="investigative-ai--tracing-claims-through-conflicting-evidence"></a><a name="investigative-ai--reconstructing-events-from-conflicting-records"></a>

<a name="investigations"></a>

### [Investigative AI · Reconstructing events from conflicting accounts](https://me-au.github.io/engineering-case-studies/story-investigation.html)

A timestamp can lead an investigator to an event, two conflicting reports and the passages where their accounts diverge. At GeMorph, I connected SQL queries, graph traversal and document retrieval so the planner could decide where to search next.

[Explore the system architecture](https://me-au.github.io/engineering-case-studies/story-investigation.html#architecture) · [Follow a case in seven steps](https://me-au.github.io/engineering-case-studies/story-investigation.html#workflow)

I found that our reviewer sometimes introduced new claims while correcting a draft. I restricted it to checking claims already in the answer. In the fictional case above, the records establish a 14-minute delay but leave the cause disputed.

**Could a correct answer cite the wrong train?** In a [separate test on fictional records](https://github.com/Me-AU/claim-evidence-tracer/tree/main/evaluation), I compared reading every report with following only the links from the relevant departure. Across all 16 combinations of four records, the link-based search got 16 exact matches, up from 12. On eight harder cases, both methods scored 3/8.

[Choose a search method](https://me-au.github.io/engineering-case-studies/story-investigation.html#search) · [Check the disputed cause](https://me-au.github.io/engineering-case-studies/story-investigation.html#dispute) · [What 38 tests with simulated reviews covered](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested)

<a name="restarting-a-million-row-job"></a><a name="data-collection-at-scale"></a><a name="data-engineering--multi-million-row-acquisition"></a><a name="data-engineering--acquisition-and-market-research"></a><a name="data-engineering--research-pipelines-and-market-intelligence"></a><a name="data-engineering--real-estate-research-and-market-intelligence"></a><a name="data-engineering--market-research-across-42-million-rows"></a>

<a name="data"></a>

### [Client data engineering · Property research across 4.2 million rows](https://me-au.github.io/engineering-case-studies/story-data.html)

A lender needed to compare property investors across markets. I delivered **24 filterable files covering 4.2 million property and mortgage records**. I designed each state’s collection job to resume from saved URLs without interrupting the others. The datasets may overlap, so the row count can’t tell us how many distinct investors appear. [Filter a sample file](https://me-au.github.io/engineering-case-studies/story-data.html#state-file)

**[Marketplace intelligence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/marketplace-histories.md)** · An effects pedal could sell and disappear from active listings. I started with the product directory and collected transaction histories so the client could rank pedals by units sold and revenue. **3,225 of 6,718** distinct product links showed a sale over 30 days.

For an industrial catalog, I turned nested specifications and **453 linked documents** into CSV files within the client’s eight-hour budget. The client gave the work five stars and hired me again.

For a sports news app, I planned the backend, [coordinated two contributors and handed off the collection workflow](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/sports-feed-mvp.md). [More client projects](https://github.com/Me-AU/Me-AU/blob/main/PROJECTS.md#client-work)

<a name="industrial-analytics--when-was-the-estimate-made"></a><a name="industrial-machine-learning--a-behavioral-digital-twin-for-solar-plants"></a><a name="industrial-machine-learning--a-digital-twin-for-solar-power"></a><a name="industrial-machine-learning--solar-plant-performance"></a><a name="industrial-machine-learning--detecting-shortfalls-in-solar-power"></a><a name="industrial-ml--detecting-shortfalls-in-solar-power"></a>

<a name="solar"></a>

### [Industrial ML · When does a solar plant need inspection?](https://me-au.github.io/engineering-case-studies/story-solar.html)

Weeks of low output can teach a model to expect too little from a solar plant. At Spectrave, I screened SCADA readings and trained a behavioral digital twin on healthy periods to estimate how much power the plant should produce in the same weather. A persistent gap can flag the need for inspection. Of five models I evaluated, a random forest had the lowest mean absolute percentage error.

<a name="pricegram--the-data-behind-a-comparison-product"></a><a name="pricegram--nust-fics-2023-finalist"></a><a name="pricegram--one-search-across-five-pakistani-retailers"></a><a name="pricegram--comparing-laptops-across-five-pakistani-retailers"></a>

<a name="pricegram"></a>

### [Pricegram · One laptop search across five Pakistani retailers](https://me-au.github.io/engineering-case-studies/story-pricegram.html)

Four teammates and I built Pricegram to help shoppers in Pakistan compare offers across stores. As founding data engineer, I [built all five retailer integrations](https://github.com/Me-AU/pricegram-crawler#the-team-project). Two laptops can match every requested specification and still be different models. We kept model numbers, delivery charges and warranty terms with each offer.

Our [search engine](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product) ranked laptops by semantic similarity across seven combinations of three requirements, then checked shortlisted models field by field. Pricegram reached the NUST FICS 2023 finals. I also designed our advertising and affiliate revenue model. In 2024, we tested the crawler’s handling of invalid inputs and asked students to find saved products and price history.

<a name="automation"></a>

## Automation and financial analytics

- **[Executive email](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/inbox-workflow.md)** · I built a Gmail and Calendar assistant to file messages and draft replies for an executive. When she spotted drafts addressed to herself, I changed how the assistant read each thread and adjusted the reply length and format. She kept final approval.
- **[Futures research](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/market-research-dashboard.md)** · I built an Interactive Brokers dashboard that ranked opportunities across four timeframes. A trader could find contracts rising over the last hour but down for the day, inspect indicators and export a watchlist.
- **[Opportunity monitoring](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/scheduled-collection.md)** · I tracked missed searches separately from seen listings so the monitor could catch up without saving repeat results. [Replay the recovery in SQLite](https://github.com/Me-AU/persistent-job-scheduler).

## Selected publications

[Publication records and research background](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

**[A Cross-Modal Playbook](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)** · Review preprint · Co-first author with Navaira Rehman · [Summary & citation](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md#selected-publications) · [Publisher](https://www.preprints.org/manuscript/202612.0984) · [Crossref](https://api.crossref.org/works/10.20944/preprints202612.0984.v1)

If a model reconstructs an image from brain activity, which details came from the recording? We reviewed how 25 studies across brain imaging, WiFi sensing and molecular data tested the contribution of the input.

**[Genomic Data, AI and Governance](https://www.gemorph.com/publications/genomic-data-ai-and-governance)** · GeMorph white paper · Co-author

Who can authorize a new use of genomic data when that decision also affects relatives? We compared approaches to consent and oversight in the US, EU and China.

<a name="from-the-engineering-case-studies"></a><a name="geometric-learning--making-model-behavior-easier-to-check"></a><a name="more-projects"></a><a name="try-the-work"></a>

[Research and entrepreneurship](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) · [All 37 engineering cases](https://github.com/Me-AU/engineering-case-studies) · [Interactive portfolio](https://me-au.github.io/engineering-case-studies/)

If your team is evaluating a model, tracing AI answers to evidence or turning a research prototype into working software, [tell me about the problem on LinkedIn](https://www.linkedin.com/in/ahsan-ullah-tanweer/).
