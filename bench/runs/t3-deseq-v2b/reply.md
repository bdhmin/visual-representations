**TGF-β's biggest effects are on matrix genes and classic SMAD targets: COMP rose 86×, POSTN 63× and SERPINE1 33×.** But 136 of the 223 hits are barely expressed and should be treated as provisional. The page is `out/index.html`.

It's four slides for Thursday. Move between them with the buttons at the top, the ← → keys or a presentation clicker.

1. **Hits:** a volcano plot next to a ranked list of hits, with the top 20 showing.
   - Click a dot, a list row or a search result to see that gene's full numbers.
   - ↑ ↓ step through the hits, and the cutoff buttons (padj, fold, mean count) update everything live.
   - An **MA plot** button switches to fold change against expression level.
2. **Programs:** 46 well-known genes in six groups.
   - All 19 matrix and contractile genes rose 2.4–86×.
   - All 7 progenitor and fat-cell genes (PI16, CD34, PPARG, CEBPA…) fell 4.4–11×.
3. **Checks:** the 10 standard TGF-β readout genes all rose 3.1–33×, and all 15 housekeeping genes stayed within 8%.
4. **Caveats:** how often genes pass at each expression level, a p-value histogram, a table of hit counts at other cutoffs (tap a cell to apply it) and the method notes.

**Also in the data:**
- **Low-count genes pass far too often.** 55% of genes with mean counts of 8–20 are hits, against 3–8% above 50. With 3 replicates per group, low-count genes should have *less* power, not more. Their standard errors also look small for so few reads. Before quoting them, check raw counts for a few with DESeq2's `plotCounts` and consider `lfcShrink(type = "apeglm")`. The 87 well-expressed hits hold up at every cutoff.
- **The biggest fold changes in the file are noise.** CSN1S1 (+8.4) and KRT14 (+7.9) are among the 341 genes DESeq2 didn't test because their counts are too low. 162 of those have raw p < 0.05, so a volcano plotted on raw p would show them as top hits. They're excluded from every count here.
- **11 genes are tied at the top.** They all report p = 1e−300, the floor, so they tie on padj. The list orders them by Wald statistic.

**Assumptions:**
- **Gene groupings:** the six programs and the control panels are my own grouping from the literature, not an enrichment test. The page says so.
- **Fold changes:** they look unshrunken.
- **Annotation:** many symbols (e.g. ADAMTS409, C2orf581) aren't standard HGNC names. Confirm the ID-to-symbol mapping before naming them on a slide.
- **Gene count:** the file has only 2,003 genes. If it's a subset of the full run, every count refers to the subset.
- **Sample QC:** the file has no PCA or size factors, so none is shown.

**Checked:** all 91 controls work on desktop (1280×720 and 1280×800) and phone (390 px), in light and dark mode, with 0 failures. I recomputed the headline and 8 other figures from the CSV, and they all match the page.
