# Omission of the First Retest After a Visual Field Deterioration Alert

## Abstract

**Purpose.** To estimate how removing the first versus second retest after a visual field trend alert changes the proportion of eyes with algorithm-confirmed progression.

**Methods.** We replayed three scenarios within each eye: full record, first retest omitted, and second retest omitted. The first alert was defined by a global mean sensitivity slope of −0.5 dB/year or worse with a two-sided P value below 0.05. The primary endpoint was the paired difference in the proportion of eyes with two consecutive qualifying trend results within 24 months. We used patient-cluster bootstrap intervals. The University of Washington Humphrey Visual Field dataset (UWHVF) was the primary sample.

**Results.** In UWHVF, 48 eyes from 43 patients qualified. The alert was confirmed in 34 of 48 eyes after first-retest omission and in 37 of 48 after second-retest omission (−6.25 percentage points, 95% interval −19.15 to 6.52). In a supplementary Indiana cohort of patients with glaucoma, the counts were 16 of 24 and 17 of 24 (−4.17 percentage points, 95% interval −23.08 to 13.04). No GRAPE eye qualified. The main comparisons combined differences in the timing of confirmation opportunities with differences in which measurement was retained.

**Conclusions.** Retest omission changed individual algorithm classifications in both directions. The estimates leave substantial uncertainty about the net difference in 24-month confirmation, and sparse retesting limited analyses that held confirmation opportunities equal. These results describe record-based algorithm behavior and cannot establish the clinical effect of postponing a retest.

## Introduction

The rate and location of functional loss matter in glaucoma monitoring. Clinical interpretation uses both the magnitude and reproducibility of change, with global summary indices and spatial methods addressing different aspects of deterioration [1, 2, 3, 4]. Agreement varies among progression rules, across centers and according to the distribution of baseline damage [5, 6, 7]. Event and trend methods can offer complementary information even when their performance is similar at matched specificity [8].

Testing schedules affect detection. Simulation work has examined the number of examinations needed to detect specified slopes, combinations of baseline and confirmatory testing, and variable schedules [9, 10, 11, 12]. Analyses based on recorded examinations have compared alternating omission or multiple same-visit examinations [13, 14]. Clustered and staged strategies have also been evaluated, and routine-care testing frequencies can be lower than those used in such studies [15, 16, 17]. Studies in ocular hypertension address an earlier disease setting [18].

An initial significant field slope may subsequently revert or have limited predictive value for sustained rapid loss [19, 20]. One question concerns whether the position of an unavailable measurement changes classification after the same initial alert. We compared omission of the first and second available retests within each recorded eye series and assessed the amount of follow-up needed to make this comparison. A study of actual delayed visits linked to ophthalmic records addresses a distinct clinical exposure and motivates careful separation of a missing measurement from a delayed visit [21].

## Methods

### Design and data

We used a retrospective, paired replay of publicly released longitudinal perimetry records. The study unit was an eye, and resampling respected patient identifiers. UWHVF provided Humphrey 24-2 records from routine care. The public file contains no individual clinical diagnoses. Its relative test times are age-derived. We used the released mean sensitivity (MS) and the released mean total deviation in a sensitivity analysis. The released CSV does not provide clinical reliability flags. In a review-triggered sensitivity analysis we omitted examinations with global MS above 40 dB to assess the influence of extreme high values. This analysis used the pinned data release and counted distinct patient-eye keys in the file [22].

We assessed feasibility in GRAPE, the confirmed clinical glaucoma cohort measured using Octopus G1. We averaged 59 non-blind-spot point sensitivities and mapped non-blind-spot values of −1 to 0 dB for the primary calculation. For sensitivity analyses, we retained the original floor value or excluded the affected tests. We handled the distinct test patterns separately [23].

After observing that GRAPE could not support the prespecified comparison, we sought a separately sourced public dataset with participant-level diagnoses and denser follow-up. We checked visit coverage before the supplemental replay and documented the public data terms. We used the Indiana University study workbooks for participants categorized as patients with glaucoma and retained Humphrey 24-2 examinations identified as SITA Standard. The public linkage provides participant-level categories. We did not ascertain glaucoma status for each included eye. We calculated MS across 52 non-blind-spot locations, mapped negative sensitivity values to 0 dB and excluded examinations if any of these locations was missing, nonnumeric or above 50 dB. We combined same-day examinations for an eye using the median of the MS and mean deviation values separately. Relative day counts were divided by 365.25 to obtain study time in years. In sensitivity analyses, we used the released mean deviation or excluded examinations with a missing or nonnumeric false-positive catch fraction or a fraction exceeding 0.15 before computing same-day MS medians. We also checked the effect of first aggregating all same-day examinations and then excluding days whose maximum recorded false-positive fraction was missing or above 0.15. This eye-day restriction uses the maximum among available fractions and does not assert that every same-day record had a reported fraction. False-positive catch errors are one contributor to field measurement reliability, and this cutoff was a sensitivity restriction [24]. [Indiana University dataset and data dictionary](https://nflperim.iu.edu/s/nflperimetrydata/page/dataoverview)

We used the reliable longitudinal measurements from the Lions Eye Institute Structure–Function Dataset as a synthetic benchmark. Progressing and stable generators were reported separately. The simulated visits were six months apart. We derived the global MS slope range in the progressing generator from the released noise-free series with sensitivities floored at 0 dB [25].

### Alert and confirmation

At each visit, ordinary least squares was fitted to global MS using all observations up to that visit, beginning after at least four examinations spanning at least one year. The first slope of −0.5 dB/year or worse with a two-sided P value below 0.05 set time zero. The significance criterion was used as a sequential alert rule and did not confer a cumulative type I error rate of 5%. Algorithm-confirmed visual field progression occurred on the second consecutive qualifying retained visit. Consecutive qualifying slopes share most of their contributing measurements. The first alert counted as the first qualifying visit. A non-qualifying result reset the consecutive count and the original time zero remained fixed. Gradients were re-estimated using each arm's retained records. A true clinical progression label was unavailable.

For paired eligibility, the complete record had to extend through the fixed window after the first alert and have two distinct retests within that window. We compared the full record with omission of each of those retests. Testing dates and values of remaining visits were unchanged. Retests beyond the cutoff only established observation coverage. We designated 24 months as the primary window using time availability before observing alert and confirmation results. We kept 12, 18 and 36 months as sensitivity windows. The second retest served as the adjacent record-position comparator. Its original clinical scheduling reason was unavailable.

### Statistical analysis

The primary estimand was the 24-month confirmation proportion with the first retest omitted minus the corresponding proportion with the second retest omitted. Each retained eye had equal weight. Patient clusters were drawn with replacement in 4,000 replicates, with percentile intervals. We withheld intervals for contrasts supported by fewer than five discordant patients or a degenerate bootstrap distribution. We used restricted mean unconfirmed time through the fixed window as a secondary descriptive outcome, assigning the window length to unconfirmed eyes. The time difference includes unequal opportunities to accumulate confirming results.

Sensitivity analyses changed the observation window, the P value threshold, the slope threshold and, where available, the functional measure. Another analysis limited the gap between the omitted visits to 180 days. A common-opportunity analysis restarted accumulation of consecutive qualifying results after the second original retest in both omission arms, using each arm's separate historical values. This analysis required two common retained visits within the original time window. The estimates are conditional on a recorded alert and adequate follow-up. We made no pooled estimate. Figure 1 shows selection, Figure 2 shows cumulative confirmations, and Figures 3–5 show sensitivity analyses, confirmation opportunities and simulation results.

## Results

### Eligibility and primary comparison

The pinned UWHVF release contained 28,943 examinations from 3,871 patients and 7,428 distinct patient–eye keys. The source article abstract reports 7,248 eyes, so we use the verified count of the fixed CSV release [22]. Of the 405 eyes with a first alert, 173 had recorded follow-up extending through 24 months and 48 eyes from 43 patients also had two retests in that window. Thirty-nine of the 48 eyes had exactly two eligible retests. In the full record, 37 eyes confirmed at the first retest, and 11 of 48 eyes (22.9%) no longer met the trend rule on that retest. The median interval from alert to first retest was 217.0 days and the median gap between retests was 276.5 days (Figure 4).

The full record and second-retest omission each confirmed 37 of 48 eyes. First-retest omission confirmed 34 of 48 eyes. Four eyes confirmed only with the first retest omitted, and seven confirmed only with the second retest omitted. The paired difference was −6.25 percentage points (95% patient-cluster interval −19.15 to 6.52). The first-omission arm spent an average of 203.4 more days without confirmation over the fixed window. This timing summary includes the difference in earliest confirmation opportunities.

### Supplementary samples and robustness

Eleven GRAPE eyes had a first alert with the primary specification. None had 24 months of follow-up after that alert. None qualified under any of the evaluated GRAPE sensitivity specifications. The Indiana sample contained 2,514 distinct eye-day tests from 77 diagnosed patients and 153 eyes. Of 30 eyes that triggered an alert, 24 eyes in 21 patients met the primary comparison requirements. The original record confirmed 18 eyes over the window. Seven of 24 eyes (29.2%) no longer met the trend rule on the first retest. First and second omission confirmed 16 and 17 eyes, with two eyes confirming only after first omission and three only after second omission. The difference was −4.17 percentage points (95% interval −23.08 to 13.04). The corresponding restricted time difference was 155.6 days. Indiana retained 2,458 eye-days when it applied the false-positive restriction before same-day aggregation and 2,455 with the reverse order. Both gave the same sensitivity estimate of −9.09 percentage points in 22 eyes.

The UWHVF proportion difference changed sign for the shortest window and the restricted visit-gap sensitivity analysis (Figure 3). There were 38 examinations with global MS above 40 dB, across 34 eyes. None contributed to the first-alert fits or to the primary eligible analysis windows. After excluding those tests, the number of trend-evaluable eyes fell from 2,965 to 2,955, while the number with an alert increased from 405 to 407 and the number with complete post-alert coverage increased from 173 to 174. The eligible paired sample, arm confirmation counts and contrast were unchanged. In the common-opportunity analysis, four UWHVF eyes and eleven Indiana eyes had adequate common retests. The omission arms agreed within each cohort. These small samples leave insufficient precision to isolate the contribution of measurement timing from the contribution of different retained measurements.

In the progressing LEI benchmark, noise-free global MS slopes had a median of −0.155 dB/year and ranged from −2.272 to −0.0015 dB/year. With simulated measurement noise, 35 of 162 eyes triggered an alert. The generating series included eyes with global MS slopes shallower than the alert threshold. Of 26 eligible simulated eyes, 18 confirmed after first omission and 19 after second omission. In the stable generator, three simulated eyes triggered an alert and all three met the structural eligibility requirements. One of these confirmed after the first omission. This benchmark illustrates the possibility of algorithm confirmation in a known stable generator. The conditional comparison is not a population-wide estimate of diagnostic specificity.

**Table 1. Clinical cohort flow (eye counts).**

| Cohort | Eyes | Trend-evaluable | First alert | 24-month coverage | Pair eligible |
| --- | --- | --- | --- | --- | --- |
| UWHVF | 7428 | 2965 | 405 | 173 | 48 |
| GRAPE | 263 | 163 | 11 | 0 | 0 |
| Indiana | 153 | 140 | 30 | 28 | 24 |

**Table 2. Primary-window comparison.**

| Cohort | Eyes | Patients | Full record | Omit first | Omit second | Difference (pp) | 95% interval (pp) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| UWHVF | 48 | 43 | 37/48 | 34/48 | 37/48 | -6.25 | -19.15 to 6.52 |
| GRAPE | 0 | 0 | — | — | — | — | — |
| Indiana | 24 | 21 | 18/24 | 16/24 | 17/24 | -4.17 | -23.08 to 13.04 |

pp, percentage points.

**Table 3. Sensitivity analyses.**

| Cohort | Sensitivity analysis | Eyes | First-only confirmation | Second-only confirmation | Difference (pp) | 95% interval (pp) |
| --- | --- | --- | --- | --- | --- | --- |
| UWHVF | 12-month window | 18 | 3 | 2 | 5.56 | -17.65 to 31.26 |
| UWHVF | 18-month window | 38 | 3 | 6 | -7.89 | -23.09 to 7.69 |
| UWHVF | 36-month window | 83 | 9 | 10 | -1.20 | -11.84 to 9.30 |
| UWHVF | Alpha 0.02 | 32 | 3 | 3 | 0.00 | -15.15 to 16.13 |
| UWHVF | Slope -1.0 dB/year | 25 | 3 | 5 | -8.00 | -28.00 to 12.00 |
| UWHVF | Omissions within 180 days | 14 | 2 | 1 | 7.14 | Withheld |
| UWHVF | Common confirmation visits | 4 | 0 | 0 | 0.00 | Withheld |
| UWHVF | Mean total deviation | 44 | 5 | 8 | -6.82 | -22.73 to 9.09 |
| UWHVF | Exclude UWHVF tests with MS >40 dB | 48 | 4 | 7 | -6.25 | -19.15 to 6.52 |
| Indiana | 12-month window | 13 | 0 | 3 | -23.08 | Withheld |
| Indiana | 18-month window | 18 | 1 | 3 | -11.11 | Withheld |
| Indiana | 36-month window | 26 | 1 | 3 | -7.69 | Withheld |
| Indiana | Alpha 0.02 | 21 | 2 | 1 | 4.76 | Withheld |
| Indiana | Slope -1.0 dB/year | 4 | 0 | 0 | 0.00 | Withheld |
| Indiana | Omissions within 180 days | 14 | 0 | 3 | -21.43 | Withheld |
| Indiana | Common confirmation visits | 11 | 0 | 0 | 0.00 | Withheld |
| Indiana | Mean deviation | 19 | 2 | 3 | -5.26 | Withheld |
| Indiana | FP ≤15% per exam before same-day median | 22 | 1 | 3 | -9.09 | Withheld |
| Indiana | Eye-day maximum recorded FP ≤15% | 22 | 1 | 3 | -9.09 | Withheld |

Intervals are withheld when sparse or degenerate.

## Discussion

The estimated net difference in the 24-month confirmation proportion was small relative to its uncertainty in both clinical sources. Some eyes confirmed only after the removal of the first retest, consistent with changes in which measurements contributed to fitted slopes and to consecutive-positive status. The additional Indiana cohort contributed eyes from participants classified as having glaucoma, but its interval also encompassed differences in both directions. The absence of qualifying GRAPE eyes reflects post-alert coverage and therefore cannot be interpreted as a difference in disease biology or a test of cross-device agreement.

The longer average time without confirmation following omission of the first retest has a built-in component: an arm that keeps the first retest retains an earlier opportunity to confirm. This matters when confirmations are evaluated at discrete visits. Previous simulations, testing-frequency comparisons and recent work on reversions address related aspects of when a progression rule triggers [10, 13, 19]. More frequent or frontloaded testing may alter both the information available and the number of opportunities to detect a signal [14, 15]. Equalizing post-omission opportunities was informative about the scarcity of eligible series. It did not provide precise evidence that the omitted measurements were interchangeable.

Our global threshold represents a transparent signal-detection rule. Short-term slopes can inform later progression risk, but estimates from treated glaucoma cohorts vary, and rates in long-term selected cohorts can differ from rates in shorter clinical series [26, 27, 28]. The classification of fast progressors can depend on the chosen global metric and the region of field loss [29, 30, 31]. Within-cluster and pointwise comparisons illustrate information that global summaries can obscure [32, 33]. Future comparisons could extend the replay to spatial rules or to methods designed to improve signal extraction from noisy fields [34, 35].

### Limitations

The principal limitation was limited information after the first alert. UWHVF did not distinguish eyes with diagnosed glaucoma, and its public records lack medication, procedures and planned visit timing. Indiana provided examinations from participants classified as having glaucoma, with a separate sampling mechanism and test selection criteria. The comparison is conditional on continued observed follow-up and enough retests, which can select a group different from the patients with sparse surveillance in practice. The source cohorts also have distinct devices, monitoring patterns and clinical indications. A global dB slope cannot be assumed interchangeable across the two perimeters. A statistical alert can reflect non-glaucomatous changes or measurement artifacts. Early alarms can revert [19]. The released input files do not provide a reference standard for biological progression. The adjacent omissions need not correspond to a scheduled clinical confirmation versus a routine surveillance encounter. We did not recreate scheduled appointment times, infer treatment changes, or estimate harm from delayed care. The synthetic benchmark illustrates rule behavior under controlled conditions and cannot resolve these clinical identification limits [25].

### Conclusion

Omitting either of two adjacent retests changed confirmation in some eyes. In the two analyzable clinical sources, the direction of the estimated net difference was similar and the uncertainty remained wide. The effect of retest position apart from confirmation opportunity requires denser follow-up with more independent patient clusters and a reference for sustained progression.

## Data availability

We performed secondary analysis of published, de-identified UWHVF, the GRAPE workbook, the Indiana University tabular release, and LEI-SFD simulated records. We used relative visit time and anonymous keys only within each source. The study involved no contact or intervention and reports aggregate results. UWHVF and LEI-SFD use BSD 3-Clause terms, and the GRAPE workbook is CC0. Indiana makes the de-identified spreadsheets available to researchers. We did not use the Indiana retinal images or redistribute source records. The accompanying analysis packet contains aggregate outputs and source links. [UWHVF](https://github.com/uw-biomedical-ml/uwhvf) · [GRAPE workbooks](https://doi.org/10.6084/m9.figshare.23674350.v1) · [Indiana University](https://nflperim.iu.edu/s/nflperimetrydata/page/dataoverview) · [LEI-SFD](https://github.com/Lions-Eye-Institute/LEI_SFD)

## Figure legends

**Figure 1.** Eligibility by clinical data source. The axis includes zero and uses log scaling above one. Trend-evaluable eyes had at least four examinations spanning one year. Subsequent steps require a first alert, retained time coverage and enough retests.

**Figure 2.** Month-by-month cumulative confirmation in the UWHVF and Indiana eligible samples. Each curve uses the same within-cohort denominator across scenarios. The steps show counts accumulated to monthly landmarks. Full-record and second-omission lines overlap throughout the UWHVF panel.

**Figure 3.** UWHVF differences in the proportion of confirmed eyes. The marker indicates the estimate and the line shows the 95% patient-cluster bootstrap interval. The diamond marks an analysis for which an interval was withheld. The eligible eye count is shown in parentheses.

**Figure 4.** Retest timing creates unequal opportunities for the earliest possible confirmation. The schematic assumes that the alert and each retained examination meet the same progression rule. X marks the omitted test. The empirical panel shows why this matters in the UWHVF sample.

**Figure 5.** Conditional synthetic benchmark using the progressing and stable LEI-SFD generators. The numbers are confirmed eyes over eligible alerted eyes. Simulated eyes are distinct from clinical observations.

## References

1. Chen RI, Gedde SJ. Assessment of visual field progression in glaucoma. Current opinion in ophthalmology. 2023. https://doi.org/10.1097/icu.0000000000000932.
2. Hu R, Racette L, Chen KS, Johnson CA. Functional assessment of glaucoma: Uncovering progression. Survey of ophthalmology. 2020. https://doi.org/10.1016/j.survophthal.2020.04.004.
3. McKendrick AM, Turpin A. Understanding and identifying visual field progression. Clinical & experimental optometry. 2024. https://doi.org/10.1080/08164622.2024.2316002.
4. De Moraes CG, Liebmann JM, Levin LA. Detection and measurement of clinically meaningful visual field progression in clinical trials for glaucoma. Progress in retinal and eye research. 2017. https://doi.org/10.1016/j.preteyeres.2016.10.001.
5. Saeedi OJ, Elze T, D'Acunto L, Swamy R, Hegde V, Gupta S, Venjara A, Tsai J, Myers JS, Wellik SR, De Moraes CG, Pasquale LR, Shen LQ, Boland MV. Agreement and Predictors of Discordance of 6 Visual Field Progression Algorithms. Ophthalmology. 2019. https://doi.org/10.1016/j.ophtha.2019.01.029.
6. Antón A, Pazos M, Martín B, Navero JM, Ayala ME, Castany M, Martínez P, Bardavío J. Glaucoma progression detection: agreement, sensitivity, and specificity of expert visual field evaluation, event analysis, and trend analysis. European journal of ophthalmology. 2013. https://doi.org/10.5301/ejo.5000193.
7. Rabiolo A, Morales E, Mohamed L, Capistrano V, Kim JH, Afifi A, Yu F, Coleman AL, Nouri-Mahdavi K, Caprioli J. Comparison of Methods to Detect and Measure Glaucomatous Visual Field Progression. Translational vision science & technology. 2019. https://doi.org/10.1167/tvst.8.5.2.
8. Wu Z, Medeiros FA. Comparison of Visual Field Point-Wise Event-Based and Global Trend-Based Analysis for Detecting Glaucomatous Progression. Translational vision science & technology. 2018. https://doi.org/10.1167/tvst.7.4.20.
9. Chauhan BC, Garway-Heath DF, Goñi FJ, Rossetti L, Bengtsson B, Viswanathan AC, Heijl A. Practical recommendations for measuring rates of visual field change in glaucoma. The British journal of ophthalmology. 2008. https://doi.org/10.1136/bjo.2007.135012.
10. Wu Z, Saunders LJ, Daga FB, Diniz-Filho A, Medeiros FA. Frequency of Testing to Detect Visual Field Progression Derived Using a Longitudinal Cohort of Glaucoma Patients. Ophthalmology. 2017. https://doi.org/10.1016/j.ophtha.2017.01.027.
11. Jansonius NM. Progression detection in glaucoma can be made more efficient by using a variable interval between successive visual field tests. Graefe's archive for clinical and experimental ophthalmology = Albrecht von Graefes Archiv fur klinische und experimentelle Ophthalmologie. 2007. https://doi.org/10.1007/s00417-007-0576-7.
12. Sabouri S, Haem E, Masoumpour M, Vermeer KA, Lemij HG, Yousefi S, Pourahmad S. Frequency of Visual Fields Needed to Detect Glaucoma Progression: A Computer Simulation Using Linear Mixed Effects Model. Journal of glaucoma. 2023. https://doi.org/10.1097/ijg.0000000000002155.
13. Nouri-Mahdavi K, Zarei R, Caprioli J. Influence of visual field testing frequency on detection of glaucoma progression with trend analyses. Archives of ophthalmology (Chicago, Ill. : 1960). 2011. https://doi.org/10.1001/archophthalmol.2011.224.
14. Phu J, Wang H, Masselos K, Tan JCK, Patel NB, Agar A, Kalloniatis M. Visual Field Progression Rates in Glaucoma: Frontloaded Versus Clinical Standard (Nonfrontloaded) SITA-Faster. American journal of ophthalmology. 2025. https://doi.org/10.1016/j.ajo.2025.07.031.
15. Medeiros FA, Malek DA, Tseng H, Swaminathan SS, Boland MV, Friedman DS, Jammal AA. Short-term Detection of Fast Progressors in Glaucoma: The Fast Progression Assessment through Clustered Evaluation (Fast-PACE) Study. Ophthalmology. 2024. https://doi.org/10.1016/j.ophtha.2023.12.031.
16. Phu J, Wang H, Kalloniatis M. A Staged Approach to the Number and Frequency of Visual Field Testing for Detecting Glaucoma Progression. Ophthalmology. Glaucoma. 2026. https://doi.org/10.1016/j.ogla.2026.04.006.
17. Stagg BC, Brintz BJ, Stein JD, Hess R, Kawamoto K, Jammal AA, Medeiros FA. Time to Identify Glaucoma Progression Given Typical Visual Field Testing Frequencies in a US Nationwide Insured Population. Ophthalmology. Glaucoma. 2026. https://doi.org/10.1016/j.ogla.2025.11.004.
18. Melchior B, De Moraes CG, Paula JS, Cioffi GA, Gordon MO, Kass MA, Liebmann JM. What is the Optimal Frequency of Visual Field Testing to Detect Rapid Progression Among Hypertensive Eyes? Journal of glaucoma. 2023. https://doi.org/10.1097/ijg.0000000000002260.
19. Tan JCK, Montesano G, Bell K, Crowston J, Crabb DP. Refining Visual Field Trend Progression Criteria in Glaucoma: Impact of Significance Thresholds and Test Frequency. Ophthalmology. Glaucoma. 2026. https://doi.org/10.1016/j.ogla.2026.01.004.
20. Anderson AJ. Significant Glaucomatous Visual Field Progression in the First Two Years: What Does It Mean? Translational vision science & technology. 2016. https://doi.org/10.1167/tvst.5.6.1.
21. Kolli A, Chen E, Xu X, Lu J, Takla P, Liang J, Huh M, Zhao Y, Lee J, Nguyen K, Liang E, Yu Y, McLeod SD, Stein JD, Gedde SJ, Aung T, Li F, Ramulu P, Ying GS, Han Y. Visual Field Progression in Glaucoma Patients With Delayed Follow-Up. American journal of ophthalmology. 2026. https://doi.org/10.1016/j.ajo.2026.05.007.
22. Montesano G, Chen A, Lu R, Lee CS, Lee AY. UWHVF: A Real-World, Open Source Dataset of Perimetry Tests From the Humphrey Field Analyzer at the University of Washington. Translational vision science & technology. 2022. https://doi.org/10.1167/tvst.11.1.1.
23. Huang X, Kong X, Shen Z, Ouyang J, Li Y, Jin K, Ye J. GRAPE: A multi-modal dataset of longitudinal follow-up visual field and fundus images for glaucoma management. Scientific data. 2023. https://doi.org/10.1038/s41597-023-02424-4.
24. Yohannan J, Wang J, Brown J, Chauhan BC, Boland MV, Friedman DS, Ramulu PY. Evidence-based Criteria for Assessment of Visual Field Reliability. Ophthalmology. 2017. https://doi.org/10.1016/j.ophtha.2017.04.035.
25. Turpin A, Muthusamy V, Raviselvan M, McKendrick AM. A Structure-Function Dataset With Known Rates of Glaucomatous Progression. Translational vision science & technology. 2026. https://doi.org/10.1167/tvst.15.2.28.
26. Adelpour M, Moghimi S, Nishida T, Meller L, Du KH, Kamalipour A, Tansuebchueasai N, Mahmoudinezhad G, Zangwill LM, Weinreb RN. Short-Term Rates of Visual Field Change Predict Glaucoma Progression. Ophthalmology. Glaucoma. 2025. https://doi.org/10.1016/j.ogla.2025.05.006.
27. Chauhan BC, Malik R, Shuba LM, Rafuse PE, Nicolela MT, Artes PH. Rates of glaucomatous visual field change in a large clinical population. Investigative ophthalmology & visual science. 2014. https://doi.org/10.1167/iovs.14-14643.
28. Giammaria S, Hutchison DM, Rafuse PE, Shuba LM, LeBlanc RP, Nicolela MT, Chauhan BC. Rates of Visual Field Change in Patients With Glaucoma and Healthy Individuals: Findings From a Median 25-Year Follow-up. JAMA ophthalmology. 2022. https://doi.org/10.1001/jamaophthalmol.2022.0671.
29. Feng C, Sun J, Liu T, Zhao J, Fan X, Hong J, Wu L. Fast Progressors in Primary Open-Angle Glaucoma: A 5-Year Visual Field Index-Based Classification in a Real-World Cohort. Ophthalmology and therapy. 2026. https://doi.org/10.1007/s40123-026-01417-x.
30. Jackson AB, Martin KR, Coote MA, Medeiros FA, Girkin CA, Fazio MA, Liebmann JM, De Moraes CG, Weinreb RN, Zangwill LM, Wu Z. Fast Progressors in Glaucoma: Prevalence Based on Global and Central Visual Field Loss. Ophthalmology. 2023. https://doi.org/10.1016/j.ophtha.2023.01.008.
31. Nishida T, Weinreb RN, Walker E, Girkin CA, Fazio MA, Liebmann JM, Moghimi S. Comparison of Methods for Visual Field Progression in Eyes With Central Visual Field Defects. Translational vision science & technology. 2025. https://doi.org/10.1167/tvst.14.11.3.
32. Burkart L, Freiberg F, Orguel S. Progression of Visual Field Damage within Clusters Depends on Preexisting Damage. Klinische Monatsblatter fur Augenheilkunde. 2022. https://doi.org/10.1055/a-1738-8928.
33. Patil TS, Viswanathan N, George R. To compare central visual field progression using mean deviation and pointwise linear regression analysis. Indian journal of ophthalmology. 2023. https://doi.org/10.4103/ijo.ijo_1737_22.
34. Jeong S, Kim H, Moon S, Kim E, Yang H, Lee J, Nouri-Mahdavi K. Functional generalized estimating equation model to detect glaucomatous visual field progression. International journal of ophthalmology. 2026. https://doi.org/10.18240/ijo.2026.02.12.
35. Mohammadzadeh V, Li L, Fei Z, Davis T, Morales E, Wu K, Lee Ma E, Afifi A, Nouri-Mahdavi K, Caprioli J. Efficacy of Smoothing Algorithms to Enhance Detection of Visual Field Progression in Glaucoma. Ophthalmology science. 2024. https://doi.org/10.1016/j.xops.2023.100423.
