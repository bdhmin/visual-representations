I've built the page at `out/index.html`. It's a single file that works offline and runs on desktop and phone. I tested it in headless Chromium at desktop width and at 390px and 360px phone widths: there are no errors, and every count on the page matches a separate check I ran in Python.

## What your PI will see

**The answer to "which genes matter":** 649 of 1,662 tested genes change at FDR < 5% (351 up, 298 down). I'd start with **87 headline genes** (52 up, 35 down) that are significant, changed at least 2-fold, and well expressed. The top ones are COMP (86×), POSTN (63×), SERPINE1 (33×), COL11A1 and LRRC15 going up, and APOD, PI16, CD34, MMP1 and CFD going down. 41 of the 87 aren't on any textbook list, so they're the "what's new" discussion.

**The page has three sections:**
1. **Did TGF-β work?** Yes. All 13 canonical targets (SERPINE1, SMAD7, ACTA2, COL1A1…) are up and all 15 reference genes are flat. A dot plot shows about 45 marker genes grouped by biology.
2. **All genes.** A volcano or MA plot linked to a searchable, sortable table. Tap any gene for its numbers. You can change the cut-offs live, star genes for follow-up, and download the current list as CSV.
3. **Before we cite anything.** Problems in the file that are easy to misread (below).

## Problems in the data you should know about before Thursday

- **136 of the 223 "significant and ≥2-fold" genes have very few reads** (mean count under 30). Below that level, 58% of tested genes come out significant, against 4% just above it. Normally more reads means more power, so this sharp step is odd. Some could be real on/off genes, but it could also be one bad sample. The page keeps these as a separate hollow-dot group rather than mixing them into the headline list. **Per-sample counts for a few of them would settle it.**
- **The biggest raw fold changes aren't real.** CSN1S1, KRT14 and MYH3 top the log2FoldChange column, but they have 2–5 reads and DESeq2 never tested them (padj = NA). The page hides them unless you turn them on.
- **11 genes are tied at p = 1e-300**, which is a numerical limit rather than a real value. I rank by the Wald statistic instead, which breaks the ties.
- **The fold changes aren't shrunk** (stat = log2FC ÷ SE in every row). Rerun `lfcShrink(type="apeglm")` before ranking genes by effect size.
- **IGFBP3 is down 3.3×.** Published work, mainly in lung fibroblasts, usually reports it going up with TGF-β, so check it before using it as a marker.

## Assumptions
- Positive log2FC means higher with TGF-β. I inferred this from the marker genes all being positive.
- The mean-count cut-off of 30 is my choice, made after seeing the step in the data. It can be changed on the page, along with the FDR and fold cut-offs.
- I grouped the marker genes from published biology. Nothing was derived from your data, and no pathway enrichment was run.
- The header date is next Thursday, 10 Dec 2026.
- Stars only save in the browser you're using. Use "Download list" to share them.

The file has no per-sample data, so I couldn't check whether the replicates agree. Bringing a PCA plot would cover that.

To rebuild after changing the CSV, run `python3 out/src/build_page.py deseq_results.csv`.
