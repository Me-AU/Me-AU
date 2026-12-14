# Selected project case studies

[Profile](README.md) · [All projects](PROJECTS.md) · [Run the examples](WORK-SAMPLES.md) · [Engineering notes](https://github.com/Me-AU/engineering-case-studies)

## From research to a product

At GeMorph, choosing how to measure a reconstruction error also meant deciding what to show in a report. A single average could hide a poor fit around one feature. That’s why I built tools to compare surfaces point by point.

| Project | Decision I worked on | Evidence |
|---|---|---|
| GeMorph | How to show a local reconstruction error and let someone return to a pending result | [Research design](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) and [recreated app](https://me-au.github.io/engineering-case-studies/app.html) |
| Investigative AI | How to keep verified findings when another part of an answer lacks support | [Review logic and tests](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md) |
| Pricegram | Which fields two stores must supply before a comparison is useful | [Retailer scripts](https://github.com/Me-AU/pricegram-crawler#the-team-project) and [checkout demo](https://me-au.github.io/engineering-case-studies/price.html) |
| CloudSnap | Which service should count bandwidth and what the caller can infer about email delivery | [Seven service checks](https://github.com/Me-AU/usage-monitoring-microservice) |

## GeMorph final-year research prototype

A mean reconstruction error gave our team a number for the whole surface. I wanted to see whether a single region accounted for most of it.

As part of our three-person [NUST SEECS team](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic), I co-designed the study of genomic information and 3D facial shape, planned experiments and built the prototype with my teammates. My geometry work included [building a reference shape](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md), [assigning surface materials](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/geometry-surface-preparation.md) and evaluating mesh differences. On the [synthetic error map](https://github.com/Me-AU/mesh-fit-diagnostics) a peak of 0.22 sits behind a mean of 0.013. These are controlled offsets on an invented surface.

I carried the research into our application. I implemented status checks and report retrieval in Flutter, changed the FastAPI processing flow and wrote tests for submission and retrieval. A user can check the original request until the result is ready. The [recreated screens](https://github.com/Me-AU/GeMorph#from-research-to-a-product-workflow) follow the same request from receipt to a simulated report.

[Team and research workstreams](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Application contract](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md)

## Pricegram

**The cheapest listing can become the more expensive order.** In the [two-store example](https://github.com/Me-AU/pricegram-crawler#reproduce-the-comparison), a PKR 300 delivery charge reverses a PKR 150 advantage. The other shop leaves its warranty unspecified. A buyer can compare totals and still see which term is missing.

I co-designed the comparison product as the data engineer on [Pricegram’s founding team](https://github.com/Me-AU/pricegram). We reached the [NUST FICS 2023 finals](https://seecs.nust.edu.pk/wp-content/uploads/2025/05/BESE-2025-Graduate-Booklet.pdf#page=33). I separated product discovery from retailer-specific extraction, worked on failure handling and updated driver setup. The original scripts use Selenium and Beautiful Soup. The independent example reads fictional HTML locally.

[Team crawler changes](https://github.com/Me-AU/pricegram-crawler#the-team-project) · [How missing terms affect comparisons](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/comparison-records.md)

## SpiralNet++ and 3D-CGAN adaptations

I adapted two existing PyTorch projects. Small CPU checks helped me isolate two questions that a training loss alone would leave open.

- **Did normalization change the unit of error?** I adapted [SpiralNet++](https://github.com/Me-AU/spiralnet_plus) for reconstruction, including dataset statistics, loading and evaluation. With fixed predictions, the evaluator returned 0 for an exact fit and 2 for the prescribed offset after restoring scale. [Original implementation](https://github.com/sw-gong/spiralnet_plus)
- **What happens to the last batch?** I adapted the models and mesh handling in [3D-CGAN](https://github.com/Me-AU/3D-CGAN). A batch of two produced two discriminator scores, while one item produced a scalar. A caller that always expects a vector needs to handle that case. [Original implementation](https://github.com/cihanongun/3D-CGAN)

[Run both checks at the reviewed revisions](WORK-SAMPLES.md#geometry-adaptation-checks). They test interfaces and arithmetic with synthetic inputs and untrained components.

## CloudSnap usage monitoring

I co-designed the five-service gallery with the team and built the [usage service](https://github.com/Me-AU/usage-monitoring-microservice) for our [CloudSnap gallery](https://github.com/Me-AU/CloudSnap). The Express service stores bandwidth in MongoDB. An update on a new day resets the daily counter. A separate endpoint asks Nodemailer to send an alert.

A caller sees HTTP 200 even when the mail transport rejects the message. [Run the seven offline checks](WORK-SAMPLES.md#cloudsnap-usage-monitoring) to compare the success and failure paths without sending email.

## OpenHouseManagement

I worked with my team to design and build a university evaluation workflow in Laravel and Blade with distinct tasks for students, project groups, evaluators and administrators. [Explore the routes and dashboard](https://github.com/Me-AU/OpenHouseManagement).

## SemesterScribe

My team and I built an e-book catalog prototype for university coursework. A React storefront presents the books. The Express API uses Mongoose to manage title, author and year. [More university work](PROJECTS.md#university-projects-and-exercises)
