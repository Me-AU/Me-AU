# Selected project case studies

[Project index](PROJECTS.md) · [GitHub profile](https://github.com/Me-AU) · [Engineering case studies](https://github.com/Me-AU/engineering-case-studies)

## GeMorph final-year research prototype

**3D facial modeling · NUST SEECS · Team research**

GeMorph was a three-person final-year project exploring the relationship between genomic data and 3D facial modeling. I worked on the prototype as a student team member. The project brought together work on data preparation, facial geometry and model experiments. The NUST Vision and Image Processing Lab page records the project and credits the team. [NUST lab project](https://vision.seecs.edu.pk/projects/gemorph-generating-3d-facial-models-genomic) · [Project repository](https://github.com/Me-AU/GeMorph)

My geometry work included building a reference shape from aligned meshes and preparing materials for mesh surfaces. In related product work, I contributed to a Flutter app and FastAPI backend that exposed intake, progress, and report retrieval. The public project page shows how these workstreams fit together. The geometry demo runs with invented triangles. [Project workflow](https://github.com/Me-AU/GeMorph#how-the-work-fits-together) · [Research workstreams](https://github.com/Me-AU/GeMorph/blob/main/RESEARCH.md) · [Reference mesh demo](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md) · [Intake-to-report case](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/prototype-to-report.md)

## Pricegram

**Product comparison · Python, Selenium, Beautiful Soup · Team product**

Pricegram set out to make products easier to compare across online stores. I worked on the crawlers and data pipeline behind the comparison. The team reached the finals of NUST’s FICS 2023 program. [NUST SEECS graduate booklet](https://seecs.nust.edu.pk/wp-content/uploads/2025/05/BESE-2025-Graduate-Booklet.pdf#page=33)

Store-specific scripts discovered product links and extracted details in separate steps. The Czone and TechGlobe scripts wrote category-specific JSON. I contributed crawler refactors, error handling and browser-driver setup changes in the shared repository. The project index connects the crawler with the backend, frontend and search components. [Crawler source at the reviewed revision](https://github.com/Me-AU/pricegram-crawler/tree/336c3b94840153df291466886bf07aa9b632d265/Scraping) · [Team project](https://github.com/Me-AU/pricegram)

## SpiralNet++ and 3D-CGAN adaptations

**Mesh reconstruction and conditional generation · PyTorch · Upstream adaptations**

I adapted two existing geometric-learning implementations. My SpiralNet++ changes covered reconstruction, data loading and supporting utilities. My 3D-CGAN changes touched model, notebook and utility code for conditional generation experiments. These repositories show how I worked within established implementations and make the original code available for comparison. [SpiralNet++ adaptation](https://github.com/Me-AU/spiralnet_plus) · [SpiralNet++ upstream](https://github.com/sw-gong/spiralnet_plus) · [3D-CGAN adaptation](https://github.com/Me-AU/3D-CGAN) · [3D-CGAN upstream](https://github.com/cihanongun/3D-CGAN)

In CPU smoke checks with synthetic inputs, the SpiralNet++ evaluator reported the expected error for a known offset, and the 3D-CGAN models completed forward passes for batches of one and two. [Reviewed SpiralNet++ revision](https://github.com/Me-AU/spiralnet_plus/commit/14e95960e15e7e7a0d271f4704b33038551d1a4a) · [Reviewed 3D-CGAN revision](https://github.com/Me-AU/3D-CGAN/commit/5bdaa5d52b55501e6feb1765b6a146cc6e533b30)

## CloudSnap usage monitoring

**Photo-gallery service · Express, MongoDB, Nodemailer · Team product**

I built the usage-monitoring service for CloudSnap, a team photo-gallery project. It stores per-user usage in MongoDB and resets the daily total on the next update after a calendar-day change. A separate endpoint attempts to email an alert when a caller requests one. This separates usage accounting from the caller’s alert policy. [Team project](https://github.com/Me-AU/CloudSnap) · [Service source](https://github.com/Me-AU/usage-monitoring-microservice)

## OpenHouseManagement

**Project evaluation workflow · Laravel and Blade · University project**

The application models parts of the NUST SEECS evaluation workflow. The routes cover different tasks for evaluators, students, project groups and administrators. The repository contains the application routes and a Blade dashboard for inspecting how the workflow was implemented. [Project repository](https://github.com/Me-AU/OpenHouseManagement)

## SemesterScribe

**E-book catalog · React, Express and MongoDB · University project**

SemesterScribe is a full-stack e-book catalog prototype. The React interface browses book records, and the Express API uses Mongoose to store and update metadata such as title, author, and publication year. [Project repository](https://github.com/Me-AU/SemesterScribe)
