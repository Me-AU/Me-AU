# Reproducible work samples

[Profile](README.md) · [Project index](PROJECTS.md) · [Research and products](CASE-STUDIES.md) · [Case library](https://github.com/Me-AU/engineering-case-studies)

## Start here

**3D vision** · [Inspect my SpiralNet++ adaptation](https://github.com/Me-AU/spiralnet_plus/commit/14e95960e15e7e7a0d271f4704b33038551d1a4a) and [check the scale of the recovered mesh](#geometry-adaptation-checks). [Run the separate synthetic reconstruction experiment](https://github.com/Me-AU/mesh-fit-diagnostics/tree/main/experiment).

**Genomics** · [Review our SALAI-Net changes](https://github.com/Me-AU/SALAI-Net) for local ancestry inference. This work is separate from the [DNA-to-Face study](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#what-our-team-studied).

**Investigative AI** · [Explore the planner and reviewer](https://me-au.github.io/engineering-case-studies/story-investigation.html#architecture). [Test citation errors on fictional records](https://github.com/Me-AU/claim-evidence-tracer/tree/main/evaluation) in my independent Python implementation.

**Product engineering** · [My Czone parser](https://github.com/Me-AU/pricegram-crawler/blob/main/Scraping/Czone/product_scraper.py) · [My CloudSnap handlers](https://github.com/Me-AU/usage-monitoring-microservice/blob/main/app.js) · [More team contributions](#code-i-contributed-to-team-projects)

### Experiments you can reproduce

The [DNA-to-Face findings](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#what-our-team-studied) raised a question I could test publicly. Can a better average fit hide a worse reconstruction in one region? Change the number of components and inspect the error map. The synthetic experiment tests reconstruction. Predicting a face from DNA requires separate evidence.

| Start with a question | Inspect the implementation |
|---|---|
| What detail does a learned 3D representation lose? | [Reconstruction experiment](https://github.com/Me-AU/mesh-fit-diagnostics#a-reconstruction-experiment) · On 17 of 32 synthetic surfaces, a lower average error came with a larger peak error when moving from six to ten components. |
| Which claims survive a missing or conflicting source? | [Evidence evaluation](https://github.com/Me-AU/claim-evidence-tracer/tree/main/evaluation) · Following explicit links improved exact matches from 12/16 to 16/16 record subsets. Both rules matched only 3/8 harder cases. All records are fictional. |
| How do overdue searches recover without duplicating results? | [Scheduler transaction](https://github.com/Me-AU/persistent-job-scheduler) · Interrupt a write and see why a search stays due until its results and next run time commit together. |
| Does a restarted collector produce the same output? | [Batch recovery](https://github.com/Me-AU/batch-recovery-demo) · Every one of a million synthetic rows matched the uninterrupted run after recovery. A replay added zero rows. |

The [original project decisions](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md) explain which part of each system these experiments isolate.

### Code I contributed to team projects

- **Retail search** · [Read my Czone parser](https://github.com/Me-AU/pricegram-crawler/blob/main/Scraping/Czone/product_scraper.py) alongside the [team search design](https://github.com/Me-AU/pricegram#how-a-shopper-finds-a-product). A missing delivery fee and a free delivery offer have different meanings.
- **Backend services** · [Inspect my CloudSnap handlers](https://github.com/Me-AU/usage-monitoring-microservice/blob/main/app.js) and [run the seven offline checks](#cloudsnap-usage-monitoring). See why an accepted alert request can still fail to send.
- **Computer vision** · [Open my VisionRD training notebook](https://github.com/Me-AU/VRD-AI-Hackathon24/blob/main/dataloader/test.ipynb) to see how variable-length clips enter the training loop. [Check the padding](#video-loaders) on a CPU.

**Research adaptations** · In [SpiralNet++ and 3D-CGAN](#geometry-adaptation-checks), I tested scale restoration and the shape of a discriminator’s output on a final batch of one. Both sections credit the original implementations.

**Private systems** · The engineering notes describe [38 response composition tests with simulated reviews](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#what-i-tested) and [Flutter and FastAPI report handling](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md). These describe tests on the original projects. The experiments above are independent public implementations.

[Open the interactive demos](https://me-au.github.io/engineering-case-studies/#demos) · [Review the original project decisions](https://github.com/Me-AU/Me-AU/blob/main/CASE-STUDIES.md)

For the full projects behind these tests, start with [GeMorph](https://me-au.github.io/engineering-case-studies/story-geomorph.html), [investigative AI](https://me-au.github.io/engineering-case-studies/story-investigation.html), [solar power](https://me-au.github.io/engineering-case-studies/story-solar.html), [commercial data systems](https://me-au.github.io/engineering-case-studies/story-data.html) or [Pricegram](https://me-au.github.io/engineering-case-studies/story-pricegram.html).

- [Change a 3D surface](https://me-au.github.io/engineering-case-studies/geometry.html) and watch the mean and peak shift together. [Follow a GeMorph report](https://me-au.github.io/engineering-case-studies/app.html) through the recreated interface.
- [Review an AI answer](https://me-au.github.io/engineering-case-studies/evidence.html). Choose Conflict, then remove one of the linked explanations.
- [Explore power readings](https://me-au.github.io/engineering-case-studies/solar.html) to see which readings a forecast could use when it was issued.
- [Interrupt a batch](https://me-au.github.io/engineering-case-studies/batch.html) or [compare delivered prices](https://me-au.github.io/engineering-case-studies/price.html) before running the Python checks.

### Automated tests

These six projects run 40 offline Python tests in GitHub Actions. Each badge opens the test history for that project.

[mesh-fit-diagnostics](https://github.com/Me-AU/mesh-fit-diagnostics) &nbsp; [![Tests for mesh-fit-diagnostics](https://github.com/Me-AU/mesh-fit-diagnostics/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/mesh-fit-diagnostics/actions/workflows/tests.yml)

[claim-evidence-tracer](https://github.com/Me-AU/claim-evidence-tracer) &nbsp; [![Tests for claim-evidence-tracer](https://github.com/Me-AU/claim-evidence-tracer/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/claim-evidence-tracer/actions/workflows/tests.yml)

[batch-recovery-demo](https://github.com/Me-AU/batch-recovery-demo) &nbsp; [![Tests for batch-recovery-demo](https://github.com/Me-AU/batch-recovery-demo/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/batch-recovery-demo/actions/workflows/tests.yml)

[persistent-job-scheduler](https://github.com/Me-AU/persistent-job-scheduler) &nbsp; [![Tests for persistent-job-scheduler](https://github.com/Me-AU/persistent-job-scheduler/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/persistent-job-scheduler/actions/workflows/tests.yml)

[telemetry-baselines](https://github.com/Me-AU/telemetry-baselines) &nbsp; [![Tests for telemetry-baselines](https://github.com/Me-AU/telemetry-baselines/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/telemetry-baselines/actions/workflows/tests.yml)

[pricegram-crawler](https://github.com/Me-AU/pricegram-crawler) &nbsp; [![Tests for pricegram-crawler](https://github.com/Me-AU/pricegram-crawler/actions/workflows/tests.yml/badge.svg)](https://github.com/Me-AU/pricegram-crawler/actions/workflows/tests.yml)

**For HTML**, use GitHub’s **Download raw file** button and open the saved file in a recent browser. Each walkthrough runs offline with invented inputs.

**For code**, download or clone the linked repository and run each block from its root. Use Python 3.10 or later with the standard library unless a section lists extra requirements. The CPU checks use Python 3.12. No sample needs credentials or private data.

[Geometry](#locating-error-in-a-mesh-fit) · [Evidence](#claim-evidence-tracer) · [Data engineering](#data-engineering) · [Telemetry](#telemetry-baselines) · [Video](#video-loaders) · [Web services](#cloudsnap-usage-monitoring) · [Browser examples](#more-offline-walkthroughs)

## How the public examples relate to the original work

| Original question | What you can inspect |
|---|---|
| Can DNA improve on an average face? | [D2F comparisons](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) explain the limits of the study. The public surface experiment below isolates reconstruction error. |
| What did we change in a research codebase? | Compare [our changes to SALAI-Net](https://github.com/Me-AU/SALAI-Net) with the scope of the [separate ancestry study](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md#ancestry-research). |
| Why did a question go unanswered? | [Two fictional traces](https://me-au.github.io/engineering-case-studies/story-investigation.html#diagnosis) distinguish a skipped search from a missed passage. The Python evaluation below tests citation rules. |

## Locating error in a mesh fit

In [Mesh Fit Diagnostics](https://github.com/Me-AU/mesh-fit-diagnostics), compare two nine-point OBJ files.

```sh
python mesh_fit.py samples/reference.obj samples/fitted.obj --csv errors.csv
python -m unittest discover -s tests
```

Find vertex 5 in `errors.csv`. Its displacement is 0.20 units. Vertex 6 moved 0.10, so the mean over nine vertices is about 0.0333. The meshes need aligned coordinate frames and matching vertex order.

![Two synthetic surfaces with a displacement map showing a localized peak](assets/mesh-fit-preview.png)

*This larger example has 1,089 vertices. The peak is 0.22 units and the mean is only 0.013.*

To redraw it, use NumPy and Matplotlib in [this profile repository](https://github.com/Me-AU/Me-AU). The [generator](mesh-fit-preview.py) checks the displacement before writing `assets/mesh-fit-preview.png`.

```sh
python mesh-fit-preview.py
```

### Average two triangles

From [Engineering Case Studies](https://github.com/Me-AU/engineering-case-studies), run [the reference geometry script](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/mesh-reference-demo.py).

```sh
python demos/mesh-reference-demo.py
```

The second vertex becomes `[1, 0, 1]` and the face remains `[0, 1, 2]`. The script rejects a change in face order. It assumes the input shapes already correspond.

## Claim Evidence Tracer

In [Claim Evidence Tracer](https://github.com/Me-AU/claim-evidence-tracer), build the same viewer from the fictional departure log and its linked reports.

```sh
python -m tracer
python -m unittest -v
```

Open `build/index.html`, choose **Conflict** and inspect O06. A crew change contradicts the signal inspection in M42. Compare the exported JSON with [the saved conflict trace](https://github.com/Me-AU/claim-evidence-tracer/blob/main/example/trace.json). The ten tests exercise deterministic citation rules. They cannot establish the truth of either report.

<a name="standalone-data-tools"></a>

## Data engineering

### Resume a batch

In [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo), use Python with SQLite and an unused filename for the first run. Keep that file for the next two commands.

```sh
python batch_recovery.py sample.csv demo.sqlite --max-batches 1
python batch_recovery.py sample.csv demo.sqlite
python batch_recovery.py sample.csv demo.sqlite
python benchmark.py --scratch .
```

The CSV runs save **3, 6 and 6** total rows. The separate 400-row benchmark exits during a write, resumes with 180 rows committed, adds 220 and adds zero on replay. The [million-row run](https://github.com/Me-AU/batch-recovery-demo/blob/main/results/million.json) uses a larger generated workload. Both benchmarks test one local writer.

### Recover missed time slots

[Persistent Job Scheduler](https://github.com/Me-AU/persistent-job-scheduler) also needs SQLite. The demo uses a temporary database and a simulated clock.

```sh
python demo.py
python -m unittest -v
```

At 09:32 the 09:15 and 09:30 snapshots add C and D. Replay adds nothing. The final tick adds E. Compare `build/run.json` with the [event log](https://github.com/Me-AU/persistent-job-scheduler/blob/main/example/run.json) and [timeline](https://github.com/Me-AU/persistent-job-scheduler/blob/main/example/timeline.svg). The tests cover local commits and restarts. An external delivery service could still receive a request twice.

### Compare parcel snapshots

In [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff), try a change and then compare a snapshot to itself.

```sh
python compare_snapshots.py before.csv after.csv
python compare_snapshots.py after.csv after.csv
```

The [expected report](https://github.com/Me-AU/parcel-snapshot-diff/blob/main/expected.csv) has two field changes, one removal and one addition. The second command prints only the header. Matching assumes stable parcel IDs.

### Compare store offers

In the [Pricegram crawler](https://github.com/Me-AU/pricegram-crawler), run the independent parser on two local storefront fixtures.

```sh
python example/compare.py
python example/report.py
python -m unittest discover -s example -v
```

Check the [expected JSON](https://github.com/Me-AU/pricegram-crawler/blob/main/example/expected.json) and open [example/comparison.html](https://github.com/Me-AU/pricegram-crawler/blob/main/example/comparison.html). Adding delivery turns Arc’s PKR 150 advantage into a PKR 150 advantage for Elm. These examples exercise two invented page layouts and never visit live shops.

### Check directory IDs

From [Engineering Case Studies](https://github.com/Me-AU/engineering-case-studies), run the [identifier example](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/directory-id-review.py).

```sh
python demos/directory-id-review.py
```

Two observations share REG-17 after normalization. North and Central both remain visible for review. The third row has no ID. Grouping alone cannot resolve the conflicting regions.

## Telemetry baselines

In [Telemetry Baselines](https://github.com/Me-AU/telemetry-baselines), generate four days of quarter-hour readings. Use a separate output directory to keep the reference files intact.

```sh
python experiment.py --out my-run
python -m unittest -v
```

Compare `my-run/metrics.json` and `my-run/holdout.svg` with the [scores](https://github.com/Me-AU/telemetry-baselines/blob/main/results/metrics.json) and [chart](https://github.com/Me-AU/telemetry-baselines/blob/main/results/holdout.svg). On 87 eligible timestamps the 15-minute forecast has a mean absolute error of 1.1347 kW. Carrying the last reading forward gives 1.6043 kW. The operating baseline uses current load. All scores describe one simulated day.

## Geometry adaptation checks

My [shared CPU check](geometry-smoke-check.py) reads specific revisions of two research forks with Git. Use CPU PyTorch, Git and full clones of [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) and [3D-CGAN](https://github.com/Me-AU/3D-CGAN). Put the clones beside the [profile repository](https://github.com/Me-AU/Me-AU) and run this from the profile repository. The current directory must be writable.

```sh
python -B geometry-smoke-check.py ../spiralnet_plus ../3D-CGAN --scratch-root .
```

- [SpiralNet++ · 14e9596](https://github.com/Me-AU/spiralnet_plus/commit/14e95960e15e7e7a0d271f4704b33038551d1a4a) checks a fixed prediction. Exact coordinates give `0.000` error and a known shift gives `2.000` after rescaling, for tensor and tuple outputs.
- [3D-CGAN · 5bdaa5d](https://github.com/Me-AU/3D-CGAN/commit/5bdaa5d52b55501e6feb1765b6a146cc6e533b30) checks finite outputs with untrained weights. One input gets a scalar discriminator score. Two get a vector of length two.

The script verifies numerical behavior and interface shapes. It does not evaluate trained model quality.

## Video loaders

These checks use generated clips. I ran them on Python 3.12 with CPU PyTorch 2.2.2 and NumPy 1.26.4.

**[VisionRD](https://github.com/Me-AU/VRD-AI-Hackathon24)** also needs SciPy. I used 1.15.2.

```sh
python check_action_batch.py
```

The unwarped short clip has targets `[0, 1, -100]`. The final value marks ignored padding. A deliberate label mismatch reproduces a size error. This tests batching and a gradient step.

**[Bridge-Prompt](https://github.com/Me-AU/Bridge-Prompt)** also needs Pillow and a matching torchvision build. I used torchvision 0.17.2.

```sh
python check_frame_sampling.py
```

The red channel reads `[60, 120, 240, 240]`. Repeating the last frame fills the fourth slot. This isolates frame sampling and annotation loading from model training.

## CloudSnap usage monitoring

Use Node.js 18 or later in the [usage service](https://github.com/Me-AU/usage-monitoring-microservice) from [CloudSnap](https://github.com/Me-AU/CloudSnap). No packages or database setup are needed.

```sh
node check-offline.cjs
```

The seven checks include a daily reset and a rejected email that still returns HTTP 200. The clock, storage and mail transport are simulated. No message leaves the machine.

## More offline walkthroughs

[Launch all twelve examples in the browser](https://me-au.github.io/engineering-case-studies/) or download the individual HTML files below for offline use. They use fictional data.

- [Incremental exports](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/recurring-records.html) · Step through three days and download the CSVs. They contain 3, 2 and 1 change rows. Alder’s saved state survives its outage.
- [Inbox and calendar](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/inbox.html) · Advance to 09:31. The 09:30 slot has elapsed. This illustrates the intended rule for an unresolved scheduling bug.
- [Market screen](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/market-screen.html) · Select BIRCH at the sixth observation. Its last move is −1 and its four-interval change is +3. Step back once to see both changes turn positive.
- [Window replay](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/window-replay.html) · Select bars 4, 5 and 6. The filter turns on at 5. The last two means are 13 and 11.25.
- [Overlapping boxes](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/regions.html) · Compare intersection and union. The illustrative 0.60 rule retains A because 8,000 divided by 12,000 is about 0.67.
- [Draft history](https://github.com/Me-AU/engineering-case-studies/blob/main/demos/draft-history.html) · Follow B-1 to B-2. The report selects B-2 from fixed layouts.

For a short Python exercise, save the [message decoding example](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/teaching-automation.md) as `decode.py` and run `python decode.py`. The subject is `Team update` and the missing reference is `None`. The input is a single encoded message.
