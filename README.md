# Curated Stratified Mosquito Larvae Dataset (v3.0)

[![License: CC BY-SA 4.0](https://shields.io)](https://creativecommons.org)
[![DOI](https://zenodo.org)](https://doi.org/10.5281/zenodo.25603147)

---

## [EN] Data Card Overview

### 1. Identity & Credits
* **Authors:** Apep Indra Saputra, Mu'awiyatu Al-Laitsi, Rohmadi, Syifa' As-Salafiyah, Prantiastio
* **Institution:** Institut Teknologi Muhammadiyah Sumatera, Indonesia
* **Funding:** DRTPM Research Grant, Ministry of Education, Culture, Research, and Technology (Indonesia)
* **License:** CC BY-SA 4.0 (2026)
* **Archive DOI:** [https://doi.org](https://doi.org)
* **Repository:** [https://github.com](https://github.com/aissl/JentikNyamuk)

### 2. Core Specifications & Stratification
* **Scale:** 1,560 RGB images (1,559 positive, 1 verified null) and 31,172 bounding boxes (`0: Mosquito Larvae`).
* **Resolution:** Mean 11.81 MP (range 7.99–37.47 MP); median dimensions 3060 × 4080 px (75.3% portrait, 24.7% landscape).
* **Density & Grid:** Average 20.0 targets/image; 50 × 50 spatial grid quartiles Q1=17, Median=48, Q3=75, Max=147 boxes/cell.
* **Standard Split:** 70% Train (1,092) / 15% Validation (234) / 15% Test (234).
* **3 × 3 × 3 Factorial Design (27 Strata):**
  * **Container Color:** Light blue, yellow, dark/grey buckets.
  * **Water Clarity:** Clear, moderately turbid, cloudy/organic water.
  * **Lighting:** Bright daylight, indoor ambient, low-light/shadowed.

### 3. Three-Layer Quality Assurance (QA) Audit
Audited across **101 stratified images** comparing primary annotations (**856 boxes**) against independent audit annotations (**859 boxes**):
* **Spatial Agreement:** Greedy one-to-one matching across **843 paired boxes** (IoU ≥ 0.50) reached a **Mean Spatial IoU of 0.9653 (SD: 0.0767)**, beating the ≥ 0.70 threshold.
* **Presence Agreement:** Image-level larval presence scored **Cohen’s Kappa κ = 1.0000** (target ≥ 0.80).
* **Adjudication:** All **29 discrepant boxes** were resolved by the Principal Investigator; automated checks verified **0 missing labels**.

### 4. Baseline Detection Benchmarks
* **Pilot Subset (100 imgs, 70:15:15) — YOLO26s (640px, conf 44%):** Val mAP@50 = 79.0%, Test mAP@50 = 81.0%, P = 81.1%, R = 78.5%, F1 = 79.8%.
* **Full Dataset (1,560 imgs, 70:15:15) — YOLO26n (640px, conf 25%):** Val mAP@50 = 89.0%, Test mAP@50 = 90.0%, P = 80.6%, R = 83.2%, F1 = 81.9%.
* **Full Dataset (1,560 imgs, 70:20:10) — YOLO26s (640px, conf 29%):** Test mAP@50 = 83.0%, P = 83.6%, R = 80.0%, F1 = 81.8%.
* **Full Dataset (1,560 imgs, 70:20:10) — RF-DETR Small (512px, conf 40%):** Test mAP@50 = 88.5%, P = 83.4%, R = 87.1%, F1 = 85.2%.

---

## [ID] Ringkasan Data Card

### 1. Identitas & Lisensi
* **Tim Penulis:** Apep Indra Saputra, Mu'awiyatu Al-Laitsi, Rohmadi, Syifa' As-Salafiyah, Prantiastio (Institut Teknologi Muhammadiyah Sumatera).
* **Pendanaan & Lisensi:** Hibah Penelitian DRTPM Kemendikbudristek (2026) — Lisensi **CC BY-SA 4.0**.
* **Tautan Arsip:** Zenodo DOI [10.5281/zenodo.25603147](https://doi.org/10.5281/zenodo.25603147) | GitHub [aissl/JentikNyamuk](https://github.com/aissl/JentikNyamuk).

### 2. Spesifikasi & Hasil Audit QA
* **Komposisi Data:** 1.560 citra RGB (rata-rata 11,81 MP; median 3060 × 4080 px) dengan 31.172 label *bounding box* (0 *missing annotations*), dibagi 70% Train (1.092), 15% Val (234), dan 15% Test (234).
* **Desain Stratifikasi:** 27 kombinasi kondisi lingkungan (3 warna wadah × 3 tingkat kekeruhan air × 3 kondisi pencahayaan).
* **Audit QA 3 Lapis (101 Citra — 856 Box Primer vs. 859 Box Audit):**
  * **Mean Spatial IoU:** **0,9653 (SD: 0,0767)** pada **843 pasangan box** (target ≥ 0,70).
  * **Cohen’s Kappa:** **κ = 1,0000** untuk konsistensi kehadiran objek (target ≥ 0,80).
  * **Adjudikasi Pakar:** Penyelesaian **29 box *disagreement*** oleh Peneliti Utama.

---

## Repository Layout / Struktur Folder

```text
JentikNyamuk/
├── README.md          # Bilingual Data Card
├── CITATION.cff       # GitHub Citation Metadata
├── LICENSE.txt        # CC BY-SA 4.0 License
├── data.yaml          # YOLO Configuration (70:15:15)
├── scripts/
│   └── hitung_qa.py   # IoU & Kappa QA Audit Script
└── sample_dataset/    # Sample RGB Images & YOLO Labels
```

---

## Citation / Cara Sitasi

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
