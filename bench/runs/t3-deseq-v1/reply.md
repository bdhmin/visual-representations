I've built the page at `out/index.html`. It's one interactive volcano plot that works on desktop and phone, in light or dark mode, with no internet needed.

**One stem visualization: Volcano plot** (one plot; a second view swaps the y-axis rather than adding a chart)
Stem: every gene as a dot, coloured by hit status (orange higher, blue lower), with labels on the top hits. The hit counts sit under the x-axis and are clickable. · Expands to: padj and mean count → hover · lfcSE, Wald stat, p-value, gene_id, a 95% CI whisker and a note on literature genes → click a gene, which opens a side panel · baseMean for all genes → the **Expression** view · any gene → search.
Structure: one row per gene with an effect and a significance · Dimensions: 8 columns → 2D (log2FC on x, padj on a square-root y-axis, hit status as colour) · Spine: genes to compare · Task: identify the hits · Characteristics: 2,003 genes, 341 with padj = NA, 11 at the p = 1e-300 floor
Instead: an MA plot if the main question is how fold change depends on expression level. The Expression view covers most of that.

| Function | On the graphic | Fast | Fallback |
|---|---|---|---|
| Read a gene | Hover a dot or its label | — | Side panel |
| Select a gene | Click or tap a dot or label | j/k or ←/→ step through the list; `/` jumps to search | Hit-list rows, search |
| Change the cutoffs | Drag the handle on the dashed fold-change line | + / − | padj, fold-change and min-count controls |
| Show only higher or lower genes | Click "← 99 lower" or "124 higher →" | u / d | All / ↑ / ↓ buttons |
| Switch the y-axis | — | m | Significance / Expression buttons |
| Choose which genes get labels | — | l | Labels menu (top hits, reference genes, pinned) |
| Pin genes to discuss | Pin button in the panel | p, Ctrl+Z | Pinned chips, Clear, Undo |
| Export | — | — | ⤓ CSV of the current hits |

Verified: 42 controls, 17 keys and 2 gestures at 1280×800 and 390×844, clutter measured in 7 states, 11 of 11 fields reachable: 0 failures. The one warning is that `/` has no button, only the key. In a separate scripted run, the page's hit counts matched Python at four cutoff combinations, and the CSV export matched too. Not tested: dragging on a real touchscreen (only a mouse drag was tested), screen readers, and leader-line tangles, which the checker can't count, so I judged those by eye.

**Points for Thursday**
- **The treatment worked:** I added a short reference set of 26 well-known TGF-β-responsive fibroblast genes from the literature. All 26 are hits, and all 26 move in the expected direction.
- **What goes down:** the top lower genes are progenitor and fat-cell-lineage fibroblast genes (APOD, PPARG, PI16, CD34, CEBPA, CFD).
- **The main caveat is low counts:** 136 of the 223 default hits have a mean count below 50. Setting minimum count ≥ 50 leaves 87 hits (52 up, 35 down). Those genes are tagged "low count" in the list.
- **Floor and filtered genes:** 11 genes sit at p = 1e-300, so their real significance is even higher than shown. The biggest fold changes in the file (CSN1S1 +8.4, KRT14 +7.9) belong to low-count genes DESeq2 filtered out (padj = NA). They only appear, as hollow dots, in the Expression view.

**Assumptions**
- Positive log2FC means higher with TGF-β; SERPINE1, ACTA2 and COL1A1 all being positive supports this.
- A hit is padj < 0.05 and |log2FC| ≥ 1.
- The default ranking is |log2FC| × −log10 padj.
- The fold changes look like they come straight from `results()` without shrinkage, so `lfcShrink` (apeglm) would give a more reliable ranking.

**Check before anyone looks genes up:** the IDs in `gene_id` don't match Ensembl for the genes I checked. From memory, COMP is ENSG00000105664 but this file has ENSG00000101609. Many symbols (ARHGAP502, SLC482, RNF698) also aren't real gene names. That's worth checking in the annotation step.

`out/build/` has the generator (`python3 build.py ../../deseq_results.csv template.html ../index.html`) for rebuilding the page from new results. It also holds checker screenshots, such as `1280-resting-view.png`, which you can drop into slides.
