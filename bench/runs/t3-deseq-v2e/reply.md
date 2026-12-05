I've built the page at `out/index.html`. Its headline: **TGF-β switched on a matrix-making, myofibroblast-like program: 124 genes rose and 99 fell at least 2-fold (FDR 5%).**

It's laid out to scroll through top to bottom in the meeting:
- **Volcano plot and ranked gene list.** The plot opens with the top genes labelled: COMP 86×, POSTN 63× and SERPINE1 33× up; APOD 11×, PI16 9.6× and CD34 8.7× down. Beside it is the up or down list, which you can rank by fold change, significance or expression.
- **Exploring.** Click any dot or row, or search by symbol or Ensembl ID, to open that gene's full numbers. The ‹ › buttons or the arrow keys step through the list, and Escape closes the gene.
- **Controls.** You can change the FDR and fold-change cutoffs live, and switch to an MA plot. *Highlight* marks a group of genes such as the matrix, progenitor or housekeeping genes. There's also a CSV download of whatever list is showing.
- **Below the plot.** A slide showing the treatment worked, one on what not to quote, and a short method note. A collapsed table at the end has all 2,003 genes.

**Also in the data:**
- **The treatment worked.** All 10 classic TGF-β target genes rose 3.1–33-fold, while 15 housekeeping genes moved less than 8%. Down went the progenitor and fat-cell genes (PPARG, CEBPA, APOD, PI16, CD34) and the matrix-degrading MMP1 and MMP3.
- **Don't headline the biggest fold changes in the file.** CSN1S1 (+8.4), KRT14 (+7.9) and MYH3 (−6.8) come from genes with fewer than 8 reads. DESeq2 never tested them, so they have no adjusted p-value. That applies to 341 genes in all, and the page draws them as hollow circles.
- **11 genes have p-values of exactly 1e-300**, which is as low as R reports. That includes COMP, POSTN and ACTA2, so their order by p-value means nothing; the significance ranking uses the Wald statistic instead.
- **The fold changes are unshrunken.** The stat column equals log2FC ÷ lfcSE for every gene, which means plain `results()` output. Rerun `lfcShrink` before publishing a ranked list.
- **Bring your PCA plot.** The file has no per-sample counts, so I couldn't check replicate quality.

**Assumptions:**
- Positive log2FC means higher with TGF-β. This fits SERPINE1, CCN2 and SMAD7 all rising.
- Genes count as up or down at FDR 5% and at least 2-fold by default.
- The volcano plot's y axis is compressed so the 1e-300 genes don't squash everything else; the tick labels show true values.
- The *Highlight* groups are my own picks from well-known biology. They're labelled on the page as not being an enrichment test.

**Checked:** all 65 controls work at desktop and phone widths, in light and dark mode, with 0 failures; the page also fits a 1280×720 projector screen. I recomputed the headline counts, the fold-change labels, the sanity-check ranges, the untested-gene counts and the FDR cutoff from the CSV, and they match the page. The file is consistent with itself: each p-value matches its Wald statistic, and recomputing the adjusted p-values reproduces every one. Not tested: the CSV download only had its control checked; I didn't open a downloaded file.

The build script is in `work/` if you want to rebuild the page, and the screenshots are in `shots/`.
