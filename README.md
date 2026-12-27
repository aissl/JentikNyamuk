# JentikNyamuk | Mosquito larva detection and annotation quality

[Dataset on Zenodo](https://doi.org/10.5281/zenodo.25603146) · [Reproduce the audit](#reproduce-the-audit) · [Detection benchmarks](#detection-benchmarks) · [Citation](#citation)

The **Curated Stratified Mosquito Larvae Image Dataset** contains 1,560 RGB images and 31,172 bounding boxes. It covers 27 combinations of lighting, water turbidity, and container color. The project examines how consistently reviewers annotate larvae and how well object detectors locate them under varied household conditions.

The annotation audit uses **100 paired images**. The detection benchmarks use separate training and evaluation splits. The audit F1 score measures agreement between annotation exports and should not be interpreted as detector performance.

## Reproduce the audit

The scripts use only the Python standard library. Both workflows were tested with Python 3.12.16. No GPU or model weights are required.

Extract `Audit_F1.zip` into a working directory if you received the audit as an archive. Open a terminal in the directory containing `hitung_qa.py`. Use a fresh copy for each run because the scripts overwrite output files.

### Recalculate scores from the audit tables

Keep `comparison.csv`, `objects.csv`, and `manifest.csv` beside `hitung_qa.py`. Run the following command.

```bash
python hitung_qa.py
```

This reads the existing matches and writes `metrics.csv`. It does not require the source images. The output stores proportions as decimals, so an F1 value of `0.9912536` corresponds to **99.13%**.

### Rebuild matches from the two original exports

This workflow requires the original paired image-and-label ZIPs, plus `hitung_qa.py`, `convert_qa.py`, and `audit_bbox.py`. Replace the example filenames with your local paths if needed.

```bash
python hitung_qa.py Anonator1.zip Anonator2.zip
```

Each ZIP must contain matching `images/` and `labels/` directories under a split such as `train/`. The scripts expect one class (ID `0`) and normalized YOLO coordinates. Each ordinary box occupies one line in the form `0 x_center y_center width height`. Keep Python assertions enabled for input checks.

The workflow pairs files by source identifier, removes Roboflow suffixes beginning with `.rf.` from pairing keys, and checks the SHA-256 hashes of paired images. It converts residual polygons to axis-aligned bounding boxes using the minimum and maximum vertex coordinates. This affected 21 records in export A and 13 in B across six images. The original archives remain unchanged.

> The generated `boxes1.zip` and `boxes2.zip` contain labels only. Use `manifest.csv` to recover original filenames. Rebuilding the audit requires both source exports.

## Agreement results

Within each image, the scripts rank candidate pairs by decreasing intersection over union (IoU). A pair is accepted if IoU is at least 0.50 and neither box has already been matched. This greedy procedure assigns each box at most once.

| Audit subset | Images | Boxes A / B | Matches | Object-level F1 | Mean matched IoU |
|---|---:|---:|---:|---:|---:|
| All paired images | 100 | 856 / 859 | 850 | 99.13% | 0.9653 |
| Original label files differ | 10 | 344 / 347 | 338 | 97.83% | 0.9129 |
| No polygon conversion required | 94 | 652 / 657 | 651 | 99.47% | 0.9819 |

The two subsets overlap. Their counts should not be added.

- **Object-level F1** pools boxes across images. With 850 matches, F1 = 2 × 850 / (856 + 859) = 99.13%. Six boxes in A and nine in B remained unmatched across eight images.
- **Spatial agreement** averages IoU across the 850 accepted pairs. The population standard deviation was 0.0764. Unmatched boxes affect F1 and are excluded from mean IoU.
- **Image-level agreement** was 100% (100/100). Both exports marked every image positive. Observed and expected agreement were both 1, leaving Cohen’s kappa undefined. The audit cannot assess agreement on images without larvae.

Reviewers worked from automated suggestions. Before conversion, 90 paired label files were byte-identical and contributed 512 exact matches. These results describe consistency after assisted review. They do not establish independent annotation from scratch or accuracy against an external reference.

### Inspect individual cases

| File | What to inspect |
|---|---|
| `metrics.csv` | Aggregate scores for `all`, `different`, and `native` |
| `review.csv` | Eight images with unmatched boxes. Start here for manual review. |
| `objects.csv` | Box row numbers and pairwise IoU. A blank row number indicates an unmatched box. |
| `comparison.csv` | Per-image counts and the original file equality flag `identical_raw` |
| `manifest.csv` | Image hashes, source label paths, and conversion counts |
| `conversion.csv` | Original polygon coordinates and derived boxes |

## Detection benchmarks

The following test results come from earlier training runs. The audit scripts do not train models or establish which annotation revision those runs used.

| Model | Train / validation / test | Test mAP@0.50 |
|---|---|---:|
| YOLO26n | 70 / 15 / 15 | 90.0% |
| YOLO26s | 70 / 20 / 10 | 83.0% |
| RF-DETR Small | 70 / 20 / 10 | 88.5% |

On the shared 70/20/10 split, RF-DETR Small exceeded YOLO26s by 5.5 percentage points. YOLO26n used a different test split, so its score does not support a direct three-model ranking.

## Citation

A. I. Saputra, M. Al-Laitsi, Rohmadi, S. As-Salafiyah, and Prantiastio. *Curated Stratified Mosquito Larvae Image Dataset*. Version 1.0, Zenodo, December 2026. [doi:10.5281/zenodo.25603146](https://doi.org/10.5281/zenodo.25603146).

Check the Zenodo record for licensing and attribution terms for the dataset version you use. The dataset license does not automatically apply to the source code.


```bibtex
@dataset{saputra2026mosquito,
  author    = {Saputra, Apep Indra and Al-Laitsi, Mu'awiyatu and Rohmadi and As-Salafiyah, Syifa' and Prantiastio},
  title     = {Curated Stratified Mosquito Larvae Image Dataset for Automated Object Detection},
  year      = {2026},
  publisher = {Zenodo},
  version   = {3.0},
  doi       = {10.5281/zenodo.25603147},
  url       = {https://doi.org}
}
```

## Contact

Apep Indra Saputra · Institut Teknologi Muhammadiyah Sumatera, Musi Rawas, South Sumatra, Indonesia

[Email the corresponding author](mailto:apepsaputra32@gmail.com) · [Report a reproducibility issue](https://github.com/aissl/JentikNyamuk/issues)
