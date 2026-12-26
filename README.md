# Visualizing Alzheimer's Disease: From Clinical Scores to Brain MRI

A visual analysis of the **OASIS-1** cross-sectional dataset — 416 adults aged 18–96, 235 with a Clinical Dementia Rating — linking cognitive test scores to structural changes measured from brain MRI.

Built for COMP 6934 (Introduction to Data Visualization), Memorial University of Newfoundland, Fall 2026.

---

## The main result

Brain tissue is not lost uniformly in dementia. Counting voxels in the FSL tissue segmentations across 94 rated subjects:

| Tissue | Nondemented | Very mild | Mild/Moderate | Change |
|---|---|---|---|---|
| Grey matter | 0.458 | 0.431 | 0.405 | **−0.053** |
| White matter | 0.315 | 0.308 | 0.291 | **−0.024** |
| Cerebrospinal fluid | 0.227 | 0.261 | 0.304 | **+0.077** |

The 0.077 of tissue lost is matched exactly by the 0.077 of fluid gained. A falling whole-brain volume is not the brain shrinking evenly — it is mainly grey matter being replaced by fluid.

![Tissue composition by dementia stage](figures/fig7_tissue_fractions.png)

---

## Questions and findings

**1. How does brain volume change with age, and is it lower in dementia at the same age?**

Volume declines at a similar rate in every group — about 0.025 per decade. Dementia appears as a *downward shift*, not a steeper slope. At ages 65–74 the group means are 0.768, 0.742 and 0.699.

![Age vs brain volume](figures/fig1_age_vs_brain_volume.png)

**2. How well does MMSE agree with the Clinical Dementia Rating?**

Closely. Mean MMSE falls 29.10 → 25.64 → 21.23 across the three groups, correlating with numeric CDR at about −0.75. MMSE separates the groups more sharply than brain volume does.

![MMSE and nWBV by group](figures/fig3_mmse_by_group.png)

**3. What does the sample look like?**

Strongly bimodal — young adults near 20, older adults near 75, few in between. Since ratings exist only for the older cluster and volume falls steeply with age, every group comparison has to hold age constant.

![Age distribution](figures/fig4_age_histogram.png)

**4. How do the measures relate to one another?**

Age is the strongest single correlate of brain volume (−0.72) — stronger than dementia rating (−0.50). The −0.99 between eTIV and ASF is arithmetic, not a finding: ASF is derived from eTIV.

![Correlation heatmap](figures/fig5_correlation_heatmap.png)

**5. Are there differences linked to sex, education or socioeconomic status?**

Clinical group separates the means consistently; sex, education and SES do not. Several cells hold very few subjects, so this one is exploratory.

![nWBV by demographic category](figures/fig6_sex_education_ses.png)

**6. What does the difference look like in the scans?**

Two women of similar age, same atlas slice, same intensity scale. Wider ventricles, thinner surrounding tissue.

![Matched MRI slices](figures/fig2_mri_slices.png)

Two subjects cannot establish a group difference — this figure is for interpretation. The statistical support is in the first and the tissue-composition figures.

---

## Notes on method

- **Repeat scans removed.** 20 of the 436 sessions are the same subject imaged twice within 90 days (non-empty `Delay`); dropping them leaves 416 unique subjects.
- **CDR 2 merged into CDR 1.** Only two subjects were rated Moderate — too few to summarise, so the group is reported as Mild/Moderate (n=30).
- **Tissue fractions are computed, not supplied.** Loaded with `nibabel` and counted by voxel from the FSL FAST segmentations; label identity was verified empirically against mean T1 intensity (CSF 413, grey 875, white 1308).
- **Points with error bars, not bars.** A bar invites the reader to treat values inside it as more likely, and bars would need a zero baseline that compresses these differences to invisibility.
- **Fitted lines converge above age 88.** This is an artefact of having only 30 Mild/Moderate subjects, not a real narrowing — the group means stay separated in every age band.

---

## Repository contents

```
analysis.ipynb      All code for all seven figures, runs top to bottom
style.py            Shared plotting style and colour palette
clean_all.csv       416 subjects after cleaning
clean_scored.csv    235 subjects with a dementia rating
data/oasis.xlsx     OASIS-1 cross-sectional clinical table
figures/            Figures as saved by the notebook
report/             The full write-up (PDF)
```

## Running it

```bash
pip install pandas numpy matplotlib seaborn nibabel openpyxl
jupyter lab analysis.ipynb
```

Run all cells top to bottom. The clinical table is included, so the age, MMSE, distribution, correlation and demographic figures reproduce from this repository alone.

The tissue-composition and MRI-slice figures read image volumes from OASIS-1 discs 1–5 (~20 GB, not included). To reproduce those two, download the discs from the [OASIS-1 page](https://sites.wustl.edu/oasisbrains/home/oasis-1/) and extract them into `data/` so the paths read `data/disc1/OAS1_0001_MR1/...`.

## Data

OASIS-1 is openly available for academic, non-commercial use. The dataset, its FSL tissue segmentations and the derived measures (eTIV, nWBV, ASF) are the work of Marcus et al.; this project uses the supplied segmentations rather than computing its own.

> Marcus, D. S., Wang, T. H., Parker, J., Csernansky, J. G., Morris, J. C., and Buckner, R. L. (2007). Open Access Series of Imaging Studies (OASIS): Cross-Sectional MRI Data in Young, Middle Aged, Nondemented, and Demented Older Adults. *Journal of Cognitive Neuroscience*, 19(9), 1498–1507.

## Authors

**Arpita Bhattacharjee** — data cleaning, shared plotting style, age/volume, tissue composition and MRI slice figures
**Anitha Megalraj** — MMSE, age distribution, correlation and demographic figures

Course project for COMP 6934, taught by Dr. Karteek Popuri, Memorial University of Newfoundland.
