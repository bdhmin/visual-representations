# Specialist forms



Domain forms matched by column names. A form matches when at least `need` trigger words appear among the column names or their parts. Prefer the specialist form when the audience knows it. Corpus count 0 means an established form absent from the corpus.

| Form | Domain | Data | Triggers (need) | Corpus | Path leaf |
| --- | --- | --- | --- | --- | --- |
| Kaplan–Meier survival curve | clinical / reliability | 3D | survival, censor, censored, time_to_event, event, status, followup, duration, months, days (2) | 9 | Kaplan–Meier curve |
| ROC curve | classifier evaluation | 2D | fpr, tpr, sensitivity, specificity, threshold (2) | 24 |  |
| Volcano plot | genomics | 2D | log2fc, logfc, fold, pvalue, p_value, padj (2) | 6 |  |
| Manhattan plot | GWAS | 3D | chrom, chromosome, pos, bp, pvalue, p (3) | 2 |  |
| Forest plot | meta-analysis | nD | study, effect, estimate, ci_low, ci_high, lower, upper, odds_ratio (3) | 12 |  |
| Funnel plot | publication bias | 2D | effect, se, standard_error, study (3) | 14 |  |
| Bland–Altman plot | method agreement | 2D | method_a, method_b, method1, method2, reference, device (2) | 5 |  |
| Q-Q plot | distribution checks | 2D | residual, residuals, quantile, theoretical (1) | 27 |  |
| PCA biplot | dimensionality reduction | 2D | pc1, pc2, loading, component (2) | 20 |  |
| Bode plot | control / signal | 2D | frequency, freq, hz, gain, magnitude_db, phase (2) | 38 |  |
| Control chart | quality control | 2D | ucl, lcl, control_limit, sigma, subgroup (1) | 9 | Control chart |
| Burndown chart | project delivery | 2D | remaining, sprint, story_points, ideal (2) | 15 | Burndown chart |
| Flame graph | performance profiling | relational | stack, frame, samples, self_time (2) | 9 |  |
| Population pyramid | demography | 3D | age, age_group, sex, gender, male, female, population (2) | 5 |  |
| Candlestick chart | finance | nD | open, high, low, close (4) | 0 |  |
| Soil texture triangle | soil science | 3D | sand, silt, clay (3) | 13 |  |
| Piper / Stiff diagram | hydrochemistry | nD | ca, mg, na, k, cl, so4, hco3 (4) | 10 |  |
| Hertzsprung–Russell diagram | astronomy | 2D | luminosity, absolute_magnitude, abs_mag, b_v, bv, teff, temperature (2) | 56 |  |
| Light curve | astronomy | 2D | flux, magnitude, mjd, jd (2) | 24 |  |
| Skew-T log-P diagram | meteorology | nD | pressure, dewpoint, temperature, wind (3) | 4 |  |
| Psychrometric chart | HVAC | nD | dry_bulb, wet_bulb, humidity, enthalpy (2) | 3 |  |
| Mohr's circle | solid mechanics | 3D | sigma_x, sigma_y, tau_xy, stress (2) | 26 |  |
| Rating curve / hydrograph | hydrology | 2D | stage, discharge, flow_cfs, streamflow (2) | 13 |  |
| Audiogram | audiology | 2D | frequency, threshold_db, hearing, ear (2) | 20 |  |
| Growth percentile chart | pediatrics | 2D | age, age_months, height, weight, percentile, bmi (3) | 6 |  |
| Ramachandran plot | structural biology | 2D | phi, psi (2) | 5 |  |
| Spectrogram | signal processing | 3D | frequency, time, power, db (3) | 10 |  |
| Waterfall chart | finance bridge | 2D | start, increase, decrease, end, bridge, variance, delta (3) | 0 |  |
| Funnel chart | conversion | 2D | stage, visitors, conversion, step, leads (2) | 0 |  |
| Stereonet | structural geology | 3D | strike, dip, dip_direction, plunge, trend (2) | 16 |  |
| Phase portrait | dynamical systems | 3D | dx, dy, velocity, position, state (2) | 26 |  |
