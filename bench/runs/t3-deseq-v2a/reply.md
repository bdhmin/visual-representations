**TGF-β switched on matrix and contractile genes: 124 genes up and 99 down at least 2-fold (padj < 0.05)**: `out/index.html`

The page opens on a volcano plot with the strongest hits labelled: COMP 86× higher, POSTN 63×, SERPINE1 33×, APOD 11× lower, PI16 9.6× lower. The panel beside the plot shows how each gene group came out: collagen & matrix 12 up and 1 down; myofibroblast 8 up; TGF-β targets 8 up; adipogenic & progenitor 7 down.

For lab meeting:
- **Click or tap a dot**, or type a gene in Find, to see its full record: fold change with 95% CI, mean count, Wald statistic, p, padj, rank and Ensembl ID.
- **→ / ←** step through the hits, strongest first, so you can walk the list together. **Esc** clears.
- **Hit if** changes the padj and fold cutoffs. The title, counts, colours and hit table all update.
- **Group** lights up one set of genes and lists their fold changes.
- **MA plot** switches the view so you can see where the hits sit by read depth. The full hit list is a table below the notes.

**Also in the data:**
- **Not all hits are equally solid.** All 46 genes here with a known fibroblast or TGF-β role are hits, with high counts (median about 1,200). The other 177 hits are mostly low-count (median 18 normalized counts; 106 have fewer than 20), so treat them as candidates. The fold changes look unshrunken, so rerunning `lfcShrink` (apeglm) before ranking by fold change would temper the low-count ones.
- **341 genes have padj = NA.** Their mean count is below 8, so DESeq2 filtered them out and didn't test them. They include the biggest raw fold changes (CSN1S1 +8.4 log2, KRT14 +7.9), which are noise. They appear only in the MA plot.
- **11 genes have p = 1e-300.** That looks like a floor, so they form the flat row at the top of the volcano and are ordered by Wald statistic. The six housekeeping genes are flat (|log2FC| ≤ 0.05), which is a good sanity check.

**Assumptions:**
- A hit means padj < 0.05 and at least 2-fold change by default; both cutoffs can be changed on the page.
- The volcano's vertical axis is square-root scaled by default so the weaker hits aren't squashed at the bottom. A Linear button switches it back.
- I assigned the six gene groups myself from the literature. They aren't part of DESeq2's output, and the page says so.
- Check the gene annotation before quoting IDs. Many symbols (e.g. ARHGAP502) aren't standard gene names. For genes I recognise, the Ensembl IDs don't match the symbols: SERPINE1 is ENSG00000106366 in Ensembl but ENSG00000100818 in your file. I didn't check every gene.

**Checked:** an automated browser run clicked, typed into and pressed every control (62 checks) at desktop and phone widths, in light and dark mode, with 0 failures. I recomputed the headline counts, the 223-gene hit list, the group counts, the "177 other hits" figures and five fold-change labels directly from the CSV, and they match the page. Not tested: an actual iPhone or Android browser; the phone check was a narrow Chromium window.
