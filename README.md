# Curated Stratified Mosquito Larvae Image Dataset for Automated Object Detection

[![License: CC BY-SA 4.0](https://shields.io)](https://creativecommons.org)
[![DOI](https://zenodo.org)](https://doi.org/10.5281/zenodo.25603146)
[![Dataset](https://zenodo.org)](https://doi.org/10.5281/zenodo.25603146)
##[![Annotations](https://shields.io)](https://doi.org)

---

## [EN] DATA CARD: CURATED STRATIFIED MOSQUITO LARVAE IMAGE DATASET

### 1. General Information & Dataset Identity
* **Dataset Name:** Curated Stratified Mosquito Larvae Image Dataset (`jentik-nyamuk-2`, Version 3.0)
* **Authors / Copyright Holders:**
  1. Apep Indra Saputra
  2. Mu'awiyatu Al-Laitsi
  3. Rohmadi
  4. Syifa' As-Salafiyah
  5. Prantiastio
* **Affiliated Institution:** Institut Teknologi Muhammadiyah Sumatera, Indonesia
* **Funding Source:** Research Grant from the Directorate of Research, Technology, and Community Service (DRTPM), Ministry of Education, Culture, Research, and Technology of the Republic of Indonesia
* **Release Year:** 2026
* **Distribution License:** Creative Commons Attribution-ShareAlike 4.0 International (**CC BY-SA 4.0**)
* **Dataset DOI (Zenodo):** [https://doi.org](https://doi.org) (`10.5281/zenodo.25603147`)
* **Code & Documentation Repository:** [https://github.com/aissl/JentikNyamuk](https://github.com/aissl/JentikNyamuk)
* **Annotation Formats:** YOLO (*You Only Look Once* — normalized `.txt` files `[class_id, x_center, y_center, width, height]`) and COCO JSON

### 2. Motivation & Research Context
* **Problem Statement:** Controlling Dengue Hemorrhagic Fever (DHF) in tropical regions relies heavily on routine monitoring of the Larva-Free Index (*Angka Bebas Jentik*) in domestic water storage containers. Conventional manual visual inspection using flashlights is labor-intensive, subjective, prone to observer fatigue, and susceptible to high false-negative rates in turbid water or poorly illuminated environments.
* **Primary Objective:** To provide an open-access, environmentally stratified, and quality-verified image dataset infrastructure for training and benchmarking real-time computer vision models for micro-scale biological object detection.
* **Intended Users:** Computer vision and data-centric AI researchers, mobile/edge surveillance software developers, and public health agencies conducting automated vector monitoring.

### 3. Dataset Composition & Statistical Specifications

| Specification Parameter | Value / Description |
| :--- | :--- |
| **Total Curated Images** | **1,560 RGB images** (1,559 positive larval images + 1 verified negative/*null* example) |
| **Total Object Annotations** | **31,172 bounding boxes** (0 missing annotations) |
| **Target Class** | Single class (`0: Mosquito Larvae`) |
| **Average Object Density** | **20.0 objects per image** |
| **Spatial Heatmap Distribution (50 × 50 grid)** | Q1 = 17 \| Median = 48 \| Q3 = 75 \| Max = 147 bounding boxes/cell |
| **Raw Image Resolution** | Mean **11.81 Megapixels** (range: 7.99 MP – 37.47 MP) |
| **Median Dimensions & Orientation** | **3060 × 4080 pixels** (75.3% portrait/tall [1,175 images]; 24.7% landscape/wide [385 images]) |
| **Standard Partitioning (Split)** | **70% Train** (1,092 images) : **15% Validation** (234 images) : **15% Test** (234 images) |

#### Environmental Stratification Design (3 × 3 × 3 Factorial — 27 Strata)
1. **Container Type / Color (3 levels):** Light blue plastic buckets, yellow plastic buckets, and dark/grey containers.
2. **Water Turbidity Level (3 levels):** Clear water, moderately turbid water, and organic/cloudy water.
3. **Illumination Condition (3 levels):** Bright natural daylight, indoor ambient lighting, and low-light/shadowed conditions.

### 4. Annotation Protocol & Layered Quality Assurance (QA)
Every visible mosquito larva was annotated using tight bounding boxes enclosing its complete anatomical morphology (head, thorax, abdomen, and respiratory siphon). Labeling reliability was verified through a **Three-Layer Quality Assurance (QA) Protocol** on a stratified audit subset of **100 images** (858 candidate annotations):
1. **Spatial Agreement (Mean Spatial IoU):** One-to-one greedy IoU matching across **827 paired bounding boxes** yielded a **Mean Spatial IoU of 0.9609** (exceeding the ≥ 0.70 project reliability threshold).
2. **Object-Presence Consistency (Cohen’s Kappa):** Image-level agreement regarding larval presence achieved a **Cohen’s Kappa of κ = 1.0000** (surpassing the ≥ 0.80 benchmark).
3. **Expert Adjudication & Automated Integrity Check:** All **31 discrepant bounding boxes** (3.61% of audited instances) were reviewed and resolved via Principal Investigator adjudication, and automated diagnostic checks confirmed **0 missing annotations** across all 1,560 images.

### 5. Baseline Benchmark Results

| Dataset Scale & Version | Split Ratio | Model Architecture | Native Input | Optimal Conf. | Val mAP@50 | Test mAP@50 | Precision | Recall | F1 Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Pilot Subset (100 images) | 70:15:15 | YOLO26s (CNN) | 640 × 640 | 44.0% | 79.00% | 81.00% | 81.10% | 78.50% | 79.80% |
| **Full Dataset (1,560 images)** | **70:15:15** | **YOLO26n (Nano CNN)** | **640 × 640** | **25.0%** | **89.00%** | **90.00%** | **80.60%** | **83.20%** | **81.90%** |
| Full Dataset (1,560 images) | 70:20:10 | YOLO26s (Small CNN) | 640 × 640 | 29.0% | — | 83.00% | 83.60% | 80.00% | 81.80% |
| Full Dataset (1,560 images) | 70:20:10 | RF-DETR Small (ViT) | 512 × 512 | 40.0% | — | 88.50% | 83.40% | 87.10% | 85.20% |

---

## [ID] DATA CARD: DATASET CITRA JENTIK NYAMUK TERSTRATIFIKASI UNTUK DETEKSI OBJEK OTOMATIS

### 1. Informasi Umum & Identitas Dataset
* **Nama Dataset:** Dataset Citra Jentik Nyamuk Terstratifikasi (`jentik-nyamuk-2`, Versi 3.0)
* **Tim Penulis / Pemilik Hak Cipta:**
  1. Apep Indra Saputra
  2. Mu'awiyatu Al-Laitsi
  3. Rohmadi
  4. Syifa' As-Salafiyah
  5. Prantiastio
* **Institusi Afiliasi:** Institut Teknologi Muhammadiyah Sumatera, Indonesia
* **Sumber Pendanaan:** Hibah Penelitian Direktorat Riset, Teknologi, dan Pengabdian kepada Masyarakat (DRTPM), Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi Republik Indonesia
* **Tahun Rilis:** 2026
* **Lisensi Distribusi:** Creative Commons Attribution-ShareAlike 4.0 International (**CC BY-SA 4.0**)
* **DOI Dataset (Zenodo):** [https://doi.org](https://doi.org) (`10.5281/zenodo.25603147`)
* **Repositori Kode & Dokumentasi:** [https://github.com/aissl/JentikNyamuk](https://github.com/aissl/JentikNyamuk)

### 2. Ringkasan Komposisi & Protokol Quality Assurance (QA)
* **Total Citra & Anotasi:** **1.560 citra RGB** beresolusi tinggi (rata-rata 11,81 MP; median 3060 × 4080 piksel) dengan **31.172 anotasi *bounding box*** kelas tunggal (`Mosquito Larvae`) dan **0 *missing annotations***.
* **Desain Stratifikasi Lingkungan:** Faktorial 3 × 3 × 3 (27 kombinasi: 3 warna wadah [biru muda, kuning, gelap], 3 tingkat kekeruhan air [jernih, agak keruh, keruh organik], dan 3 kondisi pencahayaan [terang alami, *indoor*, redup/berbayang]).
* **Pembagian Standar (*Dataset Split*):** **70% Train** (1.092 citra) : **15% Validation** (234 citra) : **15% Test** (234 citra).
* **Hasil Audit QA 3 Lapis (100 Citra Audit):**
  * **Mean Spatial IoU:** **0,9609** pada 827 pasangan *bounding box* (target proposal ≥ 0,70).
  * **Cohen’s Kappa (κ):** **1,0000** untuk konsistensi kehadiran objek (target proposal ≥ 0,80).
  * **Adjudikasi Pakar:** Penyelesaian **31 objek *disagreement*** (3,61%) oleh Peneliti Utama.

---

## Repository Structure / Struktur Repositori

```text
JentikNyamuk/
├── README.md          # Bilingual Data Card & Documentation
├── CITATION.cff       # GitHub Citation Metadata
├── LICENSE.txt        # CC BY-SA 4.0 License Text
├── data.yaml          # YOLO Dataset Configuration (70:15:15 split)
├── scripts/
│   └── hitung_qa.py   # Python Script for Mean Spatial IoU & Cohen's Kappa Audit
└── sample_dataset/    # Sample images and YOLO .txt labels
