# Operational Coding Documentation & PRISMA-ScR Checklist

**Manuscript:** *Chaotic and Perception-Aware Coverage Path Planning for Autonomous Robots: A Scoping Review, Taxonomy, and Research Agenda*  
**Corpus Version:** Final Submission Package (`n = 172` evidence publications: `159` primary research studies, `13` reviews/tutorials; `5` additional supporting methodological/control-theory references cited outside the corpus).

---

## 1. Mutually Exclusive Primary-Focus Cluster Definitions (`true_cluster`)

Every included evidence publication (`n = 172`) is assigned to **exactly one** primary-focus cluster (`|A| + |B| + |C| + |D| = 172`):

| Cluster | Scope | Total (`n`) | Primary Studies | Reviews / Tutorials |
| :--- | :--- | :---: | :---: | :---: |
| **A** | Single-robot chaotic & unpredictable coverage/patrol generators (plus CPP/chaotic-robotics reviews) | 48 | 43 | 5 |
| **B** | Perception-aware exploration, viewpoint/NBV planning, and Active SLAM | 62 | 57 | 5 |
| **C** | Blur-, exposure-, low-light-, weak-texture-, and event-camera-aware visual odometry / visual control | 41 | 39 | 2 |
| **D** | Multi-robot chaos synchronization, collaborative multi-robot Active SLAM, and embedded MCU/DSP/FPGA hardware realizations | 21 | 20 | 1 |
| **Total** | **Mutually Exclusive Evidence Corpus** | **172** | **159** | **13** |

*Excluded from evidence corpus (retained strictly as supporting contextual/methodological citations):*
- General control theory (2): Leith & Leithead (2000) (gain scheduling); Zaccarian & Teel (2002) (anti-windup/bumpless transfer).
- Scoping-review methodology (3): Tricco et al. (2018) (PRISMA-ScR); Rethlefsen et al. (2021) (PRISMA-S); Page et al. (2021) (PRISMA 2020).

---

## 2. Explicit Spatial-Memory / Map-Free Regimes (`map_regime`)

- **`M0` (Known prior global map):** Pre-loaded floorplan, occupancy grid, or urban patrol graph (e.g., `P0194` Palma-Borda et al., 2026).
- **`M1` (No prior map; online SLAM permitted):** Starts without a prior map but builds and queries a persistent global metric, volumetric, or pose-graph map online.
- **`M2` (No persistent global metric map; local/short-horizon memory permitted):** Uses bounded local visitation buffers, short-term grids, or decaying inverse-pheromone fields without global SLAM.
- **`M3` (Strictly memoryless reactive motion):** Relies solely on instantaneous dynamical state, local obstacle sensors, and instantaneous/filtered perception feedback.

---

## 3. Three Orthogonal Implementation Evidence Variables (Primary Studies, `n = 159`)

1. **`validation_env`:** `Simulation` | `HIL / Embedded Board` | `Physical Robot / Real Dataset` | `Simulation + Physical/Dataset` | `N/A (Review/Tutorial)`
2. **`hardware_platform`:** `CPU/GPU` | `MCU` | `DSP` | `FPGA` | `Simulation/Unspecified` | `N/A (Review/Tutorial)`
3. **`visual_integration`:** `No Onboard Vision` | `Camera Sensing Only` | `Onboard VO/SLAM` | `N/A (Review/Tutorial)`

---

## 4. Two-Condition Joint-Integration Rule (`flag_joint_integration`)

Evaluated strictly across **primary research studies (`n = 159`)**. A primary study is coded `True` **if and only if** both conditions hold:
1. **Unpredictable/chaotic coverage dynamics:** Employs chaotic or explicitly unpredictable dynamics as part of the coverage or exploration trajectory-generation mechanism.
2. **Optical/visual-tracking coupling:** Explicitly models or incorporates camera exposure, rotational/motion blur, field-of-view overlap, or visual-tracking continuity in its planning, control, or joint evaluation formulation.

**Verified Result:** `0 / 159 (0.0%)` primary research studies satisfy both conditions.

---

## 5. Independent Audit Protocol for Cluster A Primary Studies (`clusterA_independent_audit_sheet.csv`)

To enable rapid, reproducible independent verification of the `0/43` Cluster A finding:
1. Hide columns `r1_*` in `clusterA_independent_audit_sheet.csv`.
2. Have a second independent reviewer code columns `r2_*` across all `43` Cluster A primary studies (checking full texts whenever any abstract mentions camera, image, video, or tracking).
3. Compute inter-rater agreement (Cohen's $\kappa$) between `r1_optical_vo_coupling` / `r1_joint_integration` and `r2_*` and adjudicate any disagreements by consensus.

---

## 6. Completed PRISMA-ScR 22-Item Checklist

| Item # | PRISMA-ScR Section / Item | Reported Location in Manuscript |
| :---: | :--- | :--- |
| 1 | Title (identifies scoping review) | Title ("...A Scoping Review, Taxonomy, and Research Agenda") |
| 2 | Structured summary (abstract) | Abstract (objectives, sources, eligibility, counts, findings) |
| 3 | Rationale | Section I (perception--unpredictability conflict; Table I) |
| 4 | Objectives / Research questions | Section I-A (RQ1--RQ4 & five contributions) |
| 5 | Protocol and registration | Section II-A & Appendix A (explicitly states no a priori registration) |
| 6 | Eligibility criteria | Section II-A & II-B (2015--2026, English, journal/conf., E1--E5) |
| 7 | Information sources | Section II-A & Appendix A (IEEE Xplore, Scopus, backward/forward snowballing; cut-off 2026-12-12) |
| 8 | Search | Appendix A & `search_query_log.txt` (full verbatim IEEE & Scopus Boolean strings) |
| 9 | Selection of sources of evidence | Section II-B, Fig. 1, & `screening_log.csv` (single reviewer + Python dedup + 21 borderline adjudication) |
| 10 | Data charting process | Section II-B & Appendix A (programmatic metadata + manual codebook charting; single reviewer disclosed) |
| 11 | Data items | Section II-C, Appendix B, & `literature_matrix.csv` (clusters, M0--M3, orthogonal vars, binary flags) |
| 12 | Critical appraisal of individual sources | Section II-C & Section IX-C (explicitly states no formal numerical risk-of-bias score performed) |
| 13 | Synthesis of results | Sections III--VI, Fig. 2--4, Tables II--V |
| 14 | Selection of sources of evidence (results) | Section II-B & Fig. 1 (357 raw -> 267 unique -> 156 DB + 16 snowball = 172 included) |
| 15 | Characteristics of sources of evidence | Section III-A, Fig. 2, Tables II--V, & `literature_matrix.csv` |
| 16 | Critical appraisal within sources | N/A (not performed; explicitly noted in Sections II-C and IX-C) |
| 17 | Results of individual sources | Tables II, III, IV, V & `literature_matrix.csv` |
| 18 | Synthesis of results | Sections III--VII (evidence map, taxonomy, cross-pillar synthesis, 6-D evaluation protocol) |
| 19 | Summary of evidence | Section X (Conclusion mapped to RQ1--RQ4) |
| 20 | Limitations | Section IX (Items A--F: DB scope, terminology, single reviewer, heterogeneity, no exp. validation, 2026 YTD) |
| 21 | Conclusions | Section X & Section VIII (prioritized 5-point research agenda) |
| 22 | Funding | Author affiliation note (no external commercial funding conflict) |
