# Reproducible work samples

[Profile](https://github.com/Me-AU) · [Project index](PROJECTS.md) · [Case studies](CASE-STUDIES.md)

## Start here

| Work sample | What to try |
|---|---|
| [Trace an answer to its evidence](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/evidence-review.md#try-the-evidence-trace) | Open the downloadable HTML demo and remove a source to see which claim can still be supported. |
| [Replay a failed source](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/recurring-record-exports.md) | Open the HTML walkthrough, compare three batches, and download the incremental CSV. |
| [Build a reference mesh](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/mesh-reference-geometry.md#reproduce-the-example) | Run the Python example to average two invented shapes and inspect the exact vertex positions. |
| [Review directory identifiers](https://github.com/Me-AU/engineering-case-studies/blob/main/cases/directory-identity.md#run-the-example) | Run the Python demo to see how missing identifiers and conflicting region labels stay visible. |

## Geometry adaptation checks

The [CPU smoke-check script](geometry-smoke-check.py) reads two reviewed revisions directly from local Git clones. It uses fabricated geometry and tensors and loads no checkpoints or datasets.

| Adaptation | What the check verifies |
|---|---|
| [SpiralNet++](https://github.com/Me-AU/spiralnet_plus/commit/14e95960e15e7e7a0d271f4704b33038551d1a4a) | The reconstruction evaluator reported a mean error of `0.000` for exact coordinates and `2.000` for a known offset after its denormalization and scaling. Both results held for tensor and tuple outputs. |
| [3D-CGAN](https://github.com/Me-AU/3D-CGAN/commit/5bdaa5d52b55501e6feb1765b6a146cc6e533b30) | The model classes completed finite CPU forward passes for batches of one and two. The discriminator returned a scalar for one item and a vector for two. |

The SpiralNet++ check isolates the evaluator with a fixed-output stand-in. The 3D-CGAN check uses small hidden layers and untrained weights. These checks cover numerical behavior and interfaces.

Use Git, Python with CPU PyTorch, and local clones containing the linked revisions. The scratch directory must already exist.

```sh
python -B geometry-smoke-check.py PATH_TO_SPIRALNET_CLONE PATH_TO_3D_CGAN_CLONE --scratch-root PATH_TO_SCRATCH_DIRECTORY
```

## Locating error in a mesh fit

![A reference mesh, a perturbed fit, and an error map highlighting the perturbed region](assets/mesh-fit-preview.png)

This example starts with an invented triangulated surface, applies a known local deformation, and calculates the Euclidean displacement at each corresponding vertex. The map identifies where the fit changed. Summary error metrics give context about magnitude, and the distribution keeps a concentrated defect visible. The [Mesh Fit Diagnostics repository](https://github.com/Me-AU/mesh-fit-diagnostics) includes a CLI, sample OBJ files, and tests for known offsets and topology mismatch.

Run the [example generator](mesh-fit-preview.py) with Python, NumPy, and Matplotlib to reproduce the figure:

```sh
python mesh-fit-preview.py
```

## Standalone data tools

- [Batch Recovery](https://github.com/Me-AU/batch-recovery-demo) uses synthetic input and verifies the saved checkpoint, resumed result, and repeat-run behavior.
- [Parcel Snapshot Diff](https://github.com/Me-AU/parcel-snapshot-diff) includes sample exports, field-level comparison code, and an expected report.
