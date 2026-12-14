# Chaotic and Perception-Aware Coverage Path Planning for Autonomous Robots: Supplementary Reproducibility Package

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25173392.svg)](https://doi.org/10.5281/zenodo.25173392)
[![License: MIT](https://img.shields.io/badge/Code%20License-MIT-blue.svg)](LICENSE)
[![Data License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Supplementary data, search logs, screening records, coding documentation, and ingestion scripts accompanying the scoping review:

> **Soufiane Jdaba**, *"Chaotic and Perception-Aware Coverage Path Planning for Autonomous Robots: A Scoping Review, Taxonomy, and Research Agenda,"* School of Information and Communication Engineering, University of Electronic Science and Technology of China (UESTC), Chengdu, China, 2026.

---

## 1. Corpus Summary (Search Cut-Off: 2026-12-12, YTD)

| PRISMA-ScR Stage / Pillar | Count | Breakdown |
| :--- | :---: | :--- |
| **Raw database records retrieved** | **357** | IEEE Xplore (`123`) + Scopus (`234`) |
| **Cross-database duplicates removed** | **90** | Normalized DOI + alphanumeric title (`ingest_exports.py`) |
| **Unique records screened (title/abstract)** | **267** | `0` missing abstracts; `21` borderline adjudicated |
| **Database records excluded (`E1`–`E5`)** | **111** | `E1=11`, `E2=18`, `E3=37`, `E4=26`, `E5=19` |
| **Database publications included** | **156** | IEEE Xplore (`77`) + Scopus (`79`) |
| **Citation-snowballing anchors added** | **16** | Cluster A (`7`), Cluster B (`3`), Cluster C (`6`) |
| **Total evidence corpus** | **172** | **`159` primary research studies** + **`13` reviews/tutorials** |

### Mutually Exclusive Primary-Focus Clusters (`n = 172`)

* **Cluster A — Chaotic & Unpredictable CPP (`n = 48`):** `43` primary studies, `5` reviews/overviews (`97.7%` of primary studies map-free `M2`/`M3`; `4.7%` camera sensing; `0.0%` optical/VO coupling).
* **Cluster B — Perception-Aware Exploration & Active SLAM (`n = 62`):** `57` primary studies, `5` reviews (`0.0%` strictly map-free; `42.1%` of primary studies explicitly visual/depth in abstracts).
* **Cluster C — Blur-, Exposure-, & Low-Light-Aware VO (`n = 41`):** `39` primary studies, `2` reviews/tutorials (`100.0%` visual sensing; `89.7%` of primary studies addressing optical/low-texture constraints; `87.2%` motion blur).
* **Cluster D — Multi-Robot Coordination & Embedded/DSP Deployment (`n = 21`):** `20` primary studies, `1` review (`0/9` embedded chaotic primary studies across Clusters A & D integrate onboard VO/SLAM).
* **Central Joint-Integration Finding:** **`0 / 159 (0.0%)`** primary research studies explicitly couple chaotic coverage generation with camera-exposure or visual-tracking constraints under the two-condition coding rule.

*(Note: Five additional citations in the manuscript—three PRISMA guidelines and two general control-theory references on gain scheduling and bumpless transfer—are retained strictly as supporting methodological/theoretical context outside the `n = 172` evidence corpus.)*

---

## 2. Repository Contents

| File | Description |
| :--- | :--- |
| `literature_matrix.csv` | Complete `172`-row coded evidence matrix with primary cluster (`A`–`D`), publication type (`Primary Study` vs. `Review/Tutorial`), `2026` YTD online-first flag, map regime (`M0`–`M3`), three orthogonal deployment variables (`validation_env`, `hardware_platform`, `visual_integration`), and binary cross-cutting capability flags. |
| `screening_log.csv` | Record-level screening decisions (`INCLUDE` / `EXCLUDE`), exclusion codes (`E1`–`E5`), borderline flags, and adjudication notes across all `267` deduplicated database records. |
| `search_query_log.txt` | PRISMA-S search log containing verbatim IEEE Xplore (`All Metadata`) and Scopus (`TITLE-ABS-KEY`) Boolean query blocks, date/language/document-type filters, execution timestamps, and flow accounting. |
| `ingest_exports.py` | Deterministic Python 3 script used to merge raw `.csv`/`.bib` exports, normalize DOIs/titles, deduplicate cross-database hits, and print PRISMA Stage-1 counts. |
| `coding_documentation.md` | Operational codebook defining Clusters `A`–`D`, spatial-memory regimes `M0`–`M3`, orthogonal implementation variables, the two-condition joint-integration rule, and the completed 22-item PRISMA-ScR checklist. |
| `clusterA_independent_audit_sheet.csv` | Structured blind-audit workbook containing all `43` Cluster A primary studies with full abstracts and dedicated Reviewer 2 columns to support independent verification and Cohen's $\kappa$ reporting. |
| `CITATION.cff` | Machine-readable citation metadata (CFF 1.2.0) compatible with GitHub and Zenodo. |
| `LICENSE` | MIT License for software scripts (datasets and documentation are released under CC BY 4.0). |

---

## 3. Reproducibility & Usage

### Running the Ingestion & Deduplication Script
Place raw IEEE Xplore (`.csv`) and Scopus (`.csv` or `.bib`) exports in a `raw_exports/` folder (using filenames containing `ieee`/`scopus` and `clusterA`–`clusterD`), then execute:

```bash
python3 ingest_exports.py
```

### Inspecting the Evidence Matrix in Python
```python
import pandas as pd

df = pd.read_csv("literature_matrix.csv")
primary = df[df["pub_type"] == "Primary Study"]

print("Total evidence publications:", len(df))
print("Primary studies:", len(primary))
print("Jointly integrated primary studies:", primary["flag_joint_integration"].sum())
print(pd.crosstab(df["true_cluster"], df["pub_type"], margins=True))
```

### Independent Audit of Cluster A Primary Studies
To independently audit the `0/43` Cluster A joint-integration result:
1. Open `clusterA_independent_audit_sheet.csv` and hide columns `r1_*`.
2. Code columns `r2_*` across all `43` rows (performing full-text checks for any paper mentioning camera, image, video, or tracking).
3. Compare `r1_*` and `r2_*` to compute inter-rater agreement (percent agreement and Cohen's $\kappa$).

---

## 4. Citation

If you use this evidence matrix, codebook, or ingestion pipeline in your research, please cite the accompanying scoping review (or use GitHub's **"Cite this repository"** button):

```bibtex
@dataset{jdaba2026chaotic_perception_cpp_data,
  author       = {Jdaba, Soufiane},
  title        = {Supplementary Reproducibility Package: Chaotic and Perception-Aware Coverage Path Planning for Autonomous Robots},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.25173392},
  url          = {https://doi.org/10.5281/zenodo.25173392},
  note         = {GitHub: https://github.com/Zagreus17/chaotic-perception-aware-cpp-scoping-review (n = 172 evidence publications; 159 primary studies)}
}
```

---

## 5. License

* **Code (`ingest_exports.py`):** Released under the **MIT License** (see [`LICENSE`](LICENSE)).
* **Datasets & Documentation (`*.csv`, `*.md`, `*.txt`):** Released under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license.
