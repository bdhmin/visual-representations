# Axis-based plots

Values placed by position on one or more quantitative axes.

52 entries. Generated from data/types.json by scripts/build_catalogue.py; edit the data, not this file.

## Contents

- **Core:** area chart, bar chart, box plot, bubble chart, histogram, line chart, population pyramid, quadrant chart, scatterplot, stacked bar chart
- **Specialist:** ashby chart, bifurcation diagram, bland-altman plot, bode plot, burndown chart, control chart, ellingham diagram, forest plot, funnel plot, growth percentile chart, hertzsprung-russell diagram, hodograph, hydrograph, kaplan-meier survival curve, keeling curve, lexis diagram, life table, light curve, manhattan plot, mohr's circle, moody chart, nomogram, nyquist plot, pca biplot, phase diagram, phase portrait, phillips curve, piper diagram, pollen diagram, pourbaix diagram, psychrometric chart, q-q plot, ramachandran plot, rating curve, roc curve, root locus, skew-t diagram, smith chart, soil texture triangle, spacetime diagram, step chart, volcano plot

---

### area chart

**Tier:** core · **Data shape:** change over time, part-to-whole · **Task:** see trend, see part-whole

**Encodes.** A line chart with the space beneath filled, so the filled area reads as volume. Stacked area charts layer several series to show how parts contribute to a changing total.

**Use when.** A student wants to show the size of something over time or how its composition shifts: energy sources over decades, cumulative cases, screen time split by app across a week, species abundance over time.

**Avoid when.** Precise comparison of the upper layers matters (they have no flat baseline; use small multiple line charts); series cross often or include negatives; there is only one series and no reason to stress volume (use a line chart).

**Visual grammar.** A time x axis; a zero baseline for stacked versions; layers in a consistent order with the most stable at the bottom; direct labels inside wide layers.

**Interactions.** Hover for each layer's value at a time; click a layer to isolate it on a flat baseline; toggle absolute versus 100% stacking; brush to zoom.

**Build notes.** Data is long format {x, series, y}. Vega-Lite area with stack, d3.area plus d3.stack, or Plotly stackgroup. Try d3.stackOffsetWiggle only for streamgraph-style overviews.

**Neighbors.** line chart: no fill, easier precise comparison · stacked bar chart: composition at discrete points · sankey diagram [proportion-flow]: flows between stages rather than over time

**Data forms.** Stacked area chart in `references/forms/time.md`

**Corpus examples.** [2021 Top ten countries for tropical primary forest loss - World Resources Institute](https://api.openverse.org/v1/images/1fe0ff01-e030-4a24-8865-4e15c0b9fb98/thumb/); [PTR Chart 2021](https://api.openverse.org/v1/images/741a2703-1bc1-4b33-bc52-c04c98e31404/thumb/) (2 corpus records)

---

### bar chart

**Tier:** core · **Data shape:** quantities by category · **Task:** compare, rank

**Encodes.** One quantity per category as the length of a bar from a common zero baseline. Category goes on one axis, value on the other; length is the most accurately read visual channel, so differences are easy to judge.

**Use when.** A student is comparing a handful of categories on one measure: exam scores by topic, enzyme activity at different temperatures, study hours by course, survey responses by option. Also the safe default when a student says 'just show me the numbers'.

**Avoid when.** Values change continuously over an ordered axis such as time (use a line chart); there are more than about 25 categories (sort and show the top ones, or use a table); the student cares about parts of a whole (use a stacked bar chart or treemap); the baseline is not zero (bars then lie, use a dot plot via a scatterplot).

**Visual grammar.** Bars start at zero; consistent bar width with gaps; categories sorted by value unless they have a natural order; value labels or a light grid; horizontal bars when labels are long.

**Interactions.** Sort by value or name; hover for exact values; click a bar to filter a linked view; a toggle between absolute and percentage; animate between two time points to show change.

**Build notes.** Data is a list of {category, value}. Vega-Lite, Chart.js, Plotly, or a few SVG rects with d3.scaleBand and d3.scaleLinear. Keep the y domain anchored at 0.

**Neighbors.** stacked bar chart: splits each bar into parts · line chart: for ordered or continuous x such as time · table [grids-tables]: when exact lookup matters more than comparison · isotype pictogram chart [proportion-flow]: counts drawn as repeated icons for general audiences

**Data forms.** Sorted bar chart, Top-N bar + Other, Grouped bar chart, Bar chart of shares, Diverging bar chart in `references/forms/quantities.md` · Column chart over time in `references/forms/time.md`

**Corpus examples.** [Net closing in on missing Stein Bagger millions...](https://api.openverse.org/v1/images/85d4000b-3c3e-475a-89b6-f90ca7ed80fe/thumb/); [Financial statistics and accounting concept](https://api.openverse.org/v1/images/8d84a364-a2f8-483f-acca-4cf8e037082e/thumb/); [Bar Graphs](https://api.openverse.org/v1/images/5a0dc385-dc7f-4dd0-b332-a93fe5ed2b46/thumb/) (188 corpus records)

---

### box plot

**Tier:** core · **Data shape:** distribution · **Task:** see distribution, compare

**Encodes.** A distribution summarised as five numbers: median (line), interquartile range (box), whiskers to the most extreme non-outlier values, and individual outlier points. Several boxes side by side compare groups.

**Use when.** A student is comparing the spread and centre of a measure across groups: scores by teaching method, gene expression by condition, response times across participants. Also useful when explaining quartiles and outliers in a statistics course.

**Avoid when.** The audience has not learned quartiles (use histograms or dot plots); distributions are bimodal, since the box hides two peaks (add a violin or jittered points); there are only a few values per group (plot the points).

**Visual grammar.** A shared numeric axis; box from Q1 to Q3; median line; whiskers by a stated rule (1.5 x IQR); outliers as dots; groups labelled on the categorical axis.

**Interactions.** Hover to show the five-number summary; toggle raw jittered points on and off; sort groups by median; click an outlier to see its record.

**Build notes.** Data is long format {group, value}. Vega-Lite boxplot mark, Plotly box, or compute quantiles with d3.quantile and draw rects. State the whisker rule in a caption.

**Neighbors.** histogram: shows the full shape of one distribution · forest plot: estimates with intervals rather than raw spread · scatterplot: raw points when n is small · population pyramid: compares two distributions by age

**Data forms.** Box plot with points in `references/forms/quantities.md`

**Corpus examples.** [Box Plot Picture](https://api.openverse.org/v1/images/a4c96c53-0a1f-44d2-9750-9e799780704f/thumb/); [Probas cumul 2d4 et boite a moustaches](https://api.openverse.org/v1/images/89f58544-01e7-43b1-935f-a23d48a4d9e1/thumb/); [Archaeal viruses - ru](https://api.openverse.org/v1/images/8df0c74a-2246-41d3-a672-ef78b0d5879c/thumb/) (2 corpus records)

---

### bubble chart

**Tier:** core · **Data shape:** correlation / multivariate, quantities by category · **Task:** find relationships, compare

**Encodes.** A scatterplot where each point's area encodes a third numeric variable, and colour often a category. The classic example is countries by income, life expectancy and population.

**Use when.** A student wants to relate two measures while keeping a sense of each item's size: countries by GDP and life expectancy sized by population, universities by cost and graduation rate sized by enrollment.

**Avoid when.** The size variable must be compared precisely (area is read poorly; use a second chart); there are many overlapping bubbles; the student only has two variables (use a scatterplot).

**Visual grammar.** Area, not radius, proportional to value; a size legend with two or three reference circles; transparency for overlap; large bubbles drawn first.

**Interactions.** Hover for all values; animate over time with a play button (the Gapminder pattern); click to trail one item's path; filter by colour category.

**Build notes.** Data has x, y, size and group columns. Plotly scatter with marker.size and sizemode='area', Vega-Lite size channel, or d3.scaleSqrt for radius.

**Neighbors.** scatterplot: two variables only · cartogram [proportion-flow]: sizes regions on a map · quadrant chart: splits the plane into named zones

**Data forms.** Bubble chart in `references/forms/quantities.md`

**Corpus examples.** [3Variable BubbleChart](https://api.openverse.org/v1/images/d95e74c2-d9bb-498e-9b29-9560d34c2a96/thumb/) (1 corpus records)

---

### histogram

**Tier:** core · **Data shape:** distribution · **Task:** see distribution

**Encodes.** The distribution of one numeric variable: the range is cut into bins, and each bar's height counts how many values fall in that bin. Shape, centre, spread and skew become visible.

**Use when.** A student wants to see how values are spread: reaction times in a lab, class test scores, heights in a sample, neuron firing rates. Good for checking normality before a statistical test or spotting outliers and bimodality.

**Avoid when.** The variable is categorical (use a bar chart); the sample is tiny, under about 20 values (show the raw dots); the student needs to compare many groups at once (use box plots); exact quantiles matter (use a q-q plot or box plot).

**Visual grammar.** Adjacent bars with no gaps; equal bin widths stated or shown; a count or density y axis starting at 0; optional overlaid density curve or mean line.

**Interactions.** A slider for bin width so the student sees how binning changes the story; brush a range to highlight those records elsewhere; overlay a second group with transparency; toggle count versus density.

**Build notes.** Data is a flat array of numbers. Vega-Lite bin transform, d3.bin, or Plotly histogram. Default to the Freedman-Diaconis or Sturges rule for bins, then let the student adjust.

**Neighbors.** box plot: summarises the same distribution in five numbers, easy to compare across groups · bar chart: for categories rather than bins · q-q plot: tests a distribution against a reference · population pyramid: two histograms back to back

**Data forms.** Histogram in `references/forms/quantities.md`

**Corpus examples.** [Normality histogram](https://api.openverse.org/v1/images/88455551-7458-4315-b770-e74c6eae7e59/thumb/); [Frequency histogram and exclusive and inclusive percentiles 2](https://api.openverse.org/v1/images/f99eb77b-cc68-46c4-8b04-8affd15e3a45/thumb/); [Frequency histogram and percentile ranks (PR) 2](https://api.openverse.org/v1/images/bc301480-3d69-4496-b954-2df4e4fb5528/thumb/) (4 corpus records)

---

### line chart

**Tier:** core · **Data shape:** change over time · **Task:** see trend, compare
**Also called:** line graph, time series chart

**Encodes.** A quantity across an ordered, usually continuous axis such as time, with points joined by lines so the eye reads slope as change. Multiple lines compare series.

**Use when.** A student is following change: temperature over a year, a stock price, population growth, a learning curve across practice sessions, membrane potential over milliseconds. Use it whenever 'trend', 'over time' or 'growth' appears.

**Avoid when.** The x categories have no order (use a bar chart); there are more than about 6 overlapping series (use small multiples or highlight one); points are irregular measurements whose interpolation would mislead (use a scatterplot or step chart).

**Visual grammar.** Ordered x axis with even time spacing; y axis labelled with units (need not start at 0, but say so); direct labels at line ends rather than a distant legend; markers only when points are sparse.

**Interactions.** A hover crosshair showing all series values at one x; brush to zoom a time range; toggle series; an annotation layer for events; a log-scale toggle for growth.

**Build notes.** Data is long format {x, series, y} with x parsed as dates where relevant. Vega-Lite, Plotly, Chart.js, or d3.line with d3.scaleTime. Handle gaps explicitly rather than drawing across missing values.

**Neighbors.** area chart: fills under the line to stress volume or stack parts · step chart: values that jump and hold · scatterplot: unordered x or two measured variables · timeline [time-sequence]: events rather than measured values

**Data forms.** Line chart, Multi-line chart, Emphasis line chart, Slope chart, Bump chart, Annotated trend in `references/forms/time.md`

**Corpus examples.** [Plot of Mean Clicks over time](https://upload.wikimedia.org/wikipedia/commons/9/9a/1stplot.png?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Line graph of the number of electoral votes per million popular votes, 2012 US Presidential Election](https://upload.wikimedia.org/wikipedia/commons/9/99/2012_ElectoralPerPopularChart.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Line graph of the number of electoral votes per million popular votes, 1832 US Presidential Election](https://upload.wikimedia.org/wikipedia/commons/4/4f/1832_ElectoralPerPopularChart.jpg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (494 corpus records)

---

### population pyramid

**Tier:** core · **Data shape:** distribution, quantities by category · **Task:** compare, see distribution

**Encodes.** Two horizontal histograms back to back, one for males and one for females, with age bands stacked from young at the bottom to old at the top. The silhouette reveals birth rates, ageing and historic shocks.

**Use when.** A geography, sociology or public health student is describing a population's age structure or comparing two countries or two years: expanding versus contracting populations, the baby boom, effects of war or migration.

**Avoid when.** There is no meaningful two-group split; the student needs totals over time (use a line chart); ages are not binned.

**Visual grammar.** A central vertical axis with age bands; bars extend left and right from the centre; both sides on the same scale, as counts or as percentages of the total.

**Interactions.** A year slider to animate the pyramid; overlay a second population as an outline; hover for band values; toggle counts versus percentages.

**Build notes.** Data is {age_band, sex, value}. Draw as two bar series with one negated (Plotly barmode='relative', Vega-Lite with a sign transform).

**Neighbors.** histogram: one distribution only · lexis diagram: age, period and cohort together · life table: the same population as numbers

**Data forms.** Population pyramid, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Poland Population Pyramid](https://api.openverse.org/v1/images/c00b712a-9590-4b27-b5d5-80f43d5f7d07/thumb/); [Foreign born population pyramid in 2021 in England and Wales by 5 year age structure](https://api.openverse.org/v1/images/b7676f61-4fc5-49cc-b302-8ddfd687f35c/thumb/); [Population pyramid cambodia 2019](https://api.openverse.org/v1/images/aea01570-638d-4292-99d8-9065bc603c80/thumb/) (4 corpus records)

---

### quadrant chart

**Tier:** core · **Data shape:** correlation / multivariate, classification · **Task:** compare, identify / classify

**Encodes.** Items placed on two axes with the plane split into four named quadrants at meaningful thresholds, so position reads as a category (for example high effort and high impact).

**Use when.** A student is prioritising or classifying: study topics by difficulty and exam weight, project ideas by effort and impact, sources by credibility and relevance, the Eisenhower urgent-important matrix.

**Avoid when.** The thresholds are arbitrary and the student needs precise values (use a scatterplot); there is only one dimension of judgement (use a ranked list).

**Visual grammar.** Two labelled axes from low to high; dividing lines at the thresholds; each quadrant named; items as labelled dots.

**Interactions.** Drag items to place them, which turns the chart into a reflection tool; move the threshold lines; hover for notes; export the quadrant lists.

**Build notes.** Data is {label, x, y}. Mermaid quadrantChart for quick versions; otherwise SVG with draggable circles (d3.drag) and four rects.

**Neighbors.** scatterplot: no quadrant semantics · ashby chart: material property space with zones · classification chart [grids-tables]: categories without measured axes

**Corpus examples.** none with a public image (3 corpus records)

---

### scatterplot

**Tier:** core · **Data shape:** correlation / multivariate · **Task:** find relationships
**Also called:** scatter plot, xy chart

**Encodes.** Each item as a point placed by two numeric variables, so the overall cloud shows correlation, clusters, outliers and the form of a relationship. Colour, size or shape can add a third variable.

**Use when.** A student asks whether two things are related: sleep and grades, brain size and body mass, study time and score, dose and response. Also for showing regression and residuals in a statistics course.

**Avoid when.** One axis is time and points should be read in order (use a line chart); there are tens of thousands of points (use a heatmap of binned density); one variable is categorical (use a box plot or strip plot).

**Visual grammar.** Two labelled numeric axes with units; points sized to avoid overplotting (use transparency); an optional trend line with its equation or r value; outliers labelled.

**Interactions.** Hover to identify a point; brush a region to highlight those items in other views; toggle a fitted line and show r; switch axis variables from a dropdown; a log toggle for skewed data.

**Build notes.** Data is a table with numeric columns. Vega-Lite point, Plotly scatter, or d3 with two linear scales. For more than about 5,000 points use canvas or WebGL (Plotly scattergl).

**Neighbors.** bubble chart: adds a size variable · line chart: for ordered x · heatmap [grids-tables]: binned density for big data · pca biplot: many variables reduced to two

**Data forms.** Scatterplot, Faceted scatterplot, Scatterplot matrix, Hexbin density plot in `references/forms/quantities.md`

**Corpus examples.** [Bertrand1 scatterplot](https://upload.wikimedia.org/wikipedia/commons/d/d2/Bertrand1-scatterplot.jpeg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Bertrand2 scatterplot](https://upload.wikimedia.org/wikipedia/commons/9/92/Bertrand2-scatterplot.jpeg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled); [Bertrand3 scatterplot](https://upload.wikimedia.org/wikipedia/commons/2/2b/Bertrand3-scatterplot.jpeg?utm_source=commons.wikimedia.org&utm_campaign=imageinfo&utm_content=thumbnail_unscaled) (158 corpus records)

---

### stacked bar chart

**Tier:** core · **Data shape:** quantities by category, part-to-whole · **Task:** compare, see part-whole

**Encodes.** Bars whose length is a total, divided into coloured segments for the parts. Stacked to 100% it shows composition only; stacked by count it shows totals and composition together.

**Use when.** A student needs both how big each group is and what it is made of: grade distribution by section, energy mix by country, time spent per activity each day, survey answers (agree / neutral / disagree) per question.

**Avoid when.** The student must compare the middle segments precisely (only the bottom segment shares a baseline; use grouped bars or small multiples); there are more than about 5 parts per bar; parts do not sum to a meaningful whole.

**Visual grammar.** A shared zero baseline; segments in a consistent order and colour across bars; a legend or direct labels; a 100% version labelled clearly as proportions.

**Interactions.** Toggle between counts and 100%; click a legend item to move that segment to the baseline so it can be compared; hover for segment values; reorder bars by total or by a chosen part.

**Build notes.** Data is long format {group, part, value}. Vega-Lite stack, d3.stack, or Plotly barmode='stack'. Use a sequential palette for ordered parts (Likert) and a categorical one otherwise.

**Neighbors.** bar chart: one value per category · area chart: the same stacking over continuous time · pie chart [proportion-flow]: one whole only · treemap [proportion-flow]: nested parts

**Data forms.** Single stacked bar, 100% stacked bars, Diverging stacked bar in `references/forms/quantities.md`

**Corpus examples.** [20230606 Composite of bar chart (Sankey diagram), bubble chart, pie chart - all showing same data](https://api.openverse.org/v1/images/59ffe270-ece4-4d33-b41c-78c3d07ddfad/thumb/); [2017- Donald Trump veracity - composite graph](https://api.openverse.org/v1/images/270be831-d055-4540-a6a2-39300197a65b/thumb/) (2 corpus records)

---

### ashby chart

**Tier:** specialist · **Data shape:** correlation / multivariate, classification · **Task:** compare, identify / classify

**Encodes.** Materials plotted by two properties on log axes (for example strength against density), with each material family as a shaded bubble and guide lines for performance indices.

**Use when.** A materials or mechanical engineering student is selecting a material for a design, such as a light, stiff beam. Excellent for design projects: students justify a material choice visually rather than by preference.

**Avoid when.** Only a few materials are compared (use a table or bar chart). Property ranges are envelopes, not single values; do not treat bubble centres as exact.

**Visual grammar.** Log-log axes with units; material family envelopes in colour; labelled families; diagonal index lines. Use log scales and label index lines with the formula they represent (for example E/rho).

**Interactions.** Drag a performance line to select materials above it; switch property pairs; hover for values. Let the student choose a design goal (light and stiff) and draw the matching index line automatically.

**Build notes.** Property ranges from Granta EduPack or open datasets; envelopes as convex hulls or ellipses in SVG. For teaching, a small curated dataset of 20 to 40 materials is enough.

**Neighbors.** scatterplot: general two-property relation · quadrant chart: named regions · bubble chart: sized points

**Corpus examples.** [Figure 3 - Ashby chart with performance indices plotted for maximum result](https://api.openverse.org/v1/images/63934429-1ee0-4264-8e7a-fee2a87da85e/thumb/); [Ashby chart](https://api.openverse.org/v1/images/019b19ed-33b0-4672-ba09-513ce21552b4/thumb/) (2 corpus records)

---

### bifurcation diagram

**Tier:** specialist · **Data shape:** states & dynamics · **Task:** explain a mechanism

**Encodes.** The long-term states of a dynamical system as a parameter varies, showing where a stable state splits into cycles and then chaos (the logistic map's period-doubling cascade is the classic example).

**Use when.** A math, physics or biology student is studying chaos, tipping points, or how population models change with growth rate. Pairs with ecology (population boom and bust), climate tipping points, or neuroscience (transitions between firing regimes).

**Avoid when.** Only one parameter value is of interest (use a phase portrait or time series). The cloud of points in chaotic regions is not noise; explain that it reflects deterministic chaos.

**Visual grammar.** Parameter on x; long-run values on y as dense points; stable and unstable branches distinguished; bifurcation points labelled. Use tiny semi-transparent points so density shows structure.

**Interactions.** Zoom into the chaotic region to reveal self-similarity; pick a parameter value to show its time series. Link a vertical cursor to a cobweb plot of the map at that parameter.

**Build notes.** Iterate the map for each parameter, discard transients, and plot the remaining values on canvas (many points).

**Neighbors.** phase portrait: one parameter value · scatterplot: the point cloud form · line chart: a single time series

**Corpus examples.** [File:Bifurication diagram 02.png](https://api.openverse.org/v1/images/f5364539-2348-4c47-a961-e28ef59a829a/thumb/); [File:Bifurication diagram 07.png](https://api.openverse.org/v1/images/6f8c014a-68ba-4ad9-b2ad-310700b28ecf/thumb/); [File:Bifurication diagram 09.png](https://api.openverse.org/v1/images/952d35bf-ea05-406b-b8a6-2632bff86514/thumb/) (13 corpus records)

---

### bland-altman plot

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** compare

**Encodes.** Agreement between two measurement methods: for each case, the difference between methods on y against their mean on x, with lines for the mean difference (bias) and the 95% limits of agreement.

**Use when.** A student in health sciences, psychology or engineering is comparing two instruments, raters or methods (a new wearable against a clinical device, two people scoring the same tests).

**Avoid when.** The question is correlation rather than agreement (use a scatterplot, though correlation is not agreement); there is only one method.

**Visual grammar.** Mean of the two methods on x; difference on y; a solid bias line; dashed limit lines; points outside limits highlighted.

**Interactions.** Hover to identify cases; toggle a proportional (percentage) difference; link to a scatterplot of method A against method B.

**Build notes.** Compute mean and difference per pair, then mean difference plus or minus 1.96 SD. Any scatter library plus horizontal rules.

**Neighbors.** scatterplot: method A against B · control chart: limits around a centre over time · box plot: spread of differences

**Data forms.** Bland–Altman plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Bland-Alman Plot with CI's on LOA](https://api.openverse.org/v1/images/a6f45886-56f0-4437-b46c-6fb365375581/thumb/); [Bland-altman plot of three clinicians' ratings of burn size, using two different methods](https://api.openverse.org/v1/images/dd410287-c2ed-44b8-906e-3dbbfec55dd4/thumb/); [Bland-Altman Plot](https://api.openverse.org/v1/images/3f45415f-063d-4645-b098-db4a6f82dba8/thumb/) (4 corpus records)

---

### bode plot

**Tier:** specialist · **Data shape:** correlation / multivariate, measured signal · **Task:** read off a value, explain a mechanism

**Encodes.** A system's frequency response as two stacked plots against log frequency: gain in decibels and phase shift in degrees. Shows filter cut-offs, resonance and stability margins.

**Use when.** An electrical engineering, control systems or audio student is analysing filters, amplifiers or feedback loops. Useful in neuroscience and biomedical engineering for understanding filters applied to EEG or EMG signals (high-pass, notch, low-pass).

**Avoid when.** The system is not linear and time-invariant; the student needs the time-domain response (use a line chart). Beginners confuse linear and decibel scales; state that -3 dB is about 70% of amplitude.

**Visual grammar.** Shared log-frequency x axis; magnitude plot above, phase below; asymptote lines; corner frequencies and margins marked. Mark the -3 dB cut-off with a dashed line and label the slope in dB per decade.

**Interactions.** Adjust component values (R, C, gain) with sliders and see the curves move; hover for gain and phase at a frequency. Overlay a sample signal and show it before and after filtering at the chosen settings.

**Build notes.** Compute H(jw) numerically (python-control, scipy.signal.bode) and plot with log x. Pure JS is fine for simple transfer functions. scipy.signal.freqz for digital filters; plot frequency on a log axis in hertz.

**Neighbors.** nyquist plot: the same response in the complex plane · root locus: pole movement with gain · line chart: time-domain behaviour

**Data forms.** Bode plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Butterworth filter bode plot](https://api.openverse.org/v1/images/50626e1d-16cd-41f3-bc99-158ba2808b58/thumb/); [Butterworth filter bode plot sv](https://api.openverse.org/v1/images/78c6b094-fda5-44b9-8cfe-f0bbbe7316ea/thumb/); [Butterworth filter bode plot ru](https://api.openverse.org/v1/images/10e8b1e7-c5c2-4d17-b073-a558c5743e28/thumb/) (46 corpus records)

---

### burndown chart

**Tier:** specialist · **Data shape:** change over time, events in time · **Task:** see trend, plan / schedule

**Encodes.** Work remaining against time in a project or sprint, with an ideal straight line from the starting total to zero by the deadline. The gap between actual and ideal shows whether the team is on track.

**Use when.** A student is managing a group project, a thesis plan, or a revision schedule and wants to see whether the pace will meet a deadline; also when teaching agile methods.

**Avoid when.** Scope keeps changing so remaining work rises (use a burnup chart, which also shows total scope as a second line); the student needs the order of tasks (use a gantt chart).

**Visual grammar.** Days on x; remaining work on y from the total down to 0; an ideal line; the actual line; the deadline marked.

**Interactions.** Tick off tasks and watch the line update; project the finish date from the current slope; switch to a burnup view.

**Build notes.** Data is a daily log of remaining units. Any line-chart library; compute the ideal line from start total and deadline.

**Neighbors.** gantt chart [time-sequence]: the schedule of tasks · line chart: general trend · control chart: variation around a centre

**Data forms.** Burndown chart in `references/forms/time.md`

**Corpus examples.** [burndown-chart](https://api.openverse.org/v1/images/83a69ed8-4e70-439a-8484-1fd6643c7940/thumb/); [Sprint005 burndown chart 2nd July 2008](https://api.openverse.org/v1/images/0bd8fe45-5548-4662-9cf1-7fb068d4e82a/thumb/); [Burndown chart](https://api.openverse.org/v1/images/75a827c1-a06c-43de-9a78-ba16b7b05f0c/thumb/) (15 corpus records)

---

### control chart

**Tier:** specialist · **Data shape:** change over time, measured signal · **Task:** see trend, identify / classify

**Encodes.** A process measurement over time with a centre line and upper and lower control limits (usually plus or minus three standard deviations), so points outside limits or unusual runs flag a process change.

**Use when.** A student in engineering, quality management, lab methods or healthcare improvement is judging whether variation is routine or a real signal: lab instrument calibration, daily defect rates, wait times in a clinic.

**Avoid when.** Data are not a time-ordered process; the student just wants to see a trend (use a line chart); limits would be computed from too few points.

**Visual grammar.** Time on x; a centre line and dashed limit lines; out-of-limit points highlighted; optional zone bands for run rules.

**Interactions.** Highlight points that break Western Electric rules; recompute limits after a marked process change; hover for value and rule broken.

**Build notes.** Compute mean and sigma from a baseline period; draw with any line-chart library plus horizontal rules. Python libraries such as pyspc exist; plain JavaScript is easy.

**Neighbors.** line chart: no limits · burndown chart: progress against a plan line · growth percentile chart: an individual against reference bands

**Data forms.** Control chart in `references/forms/time.md`

**Corpus examples.** [Statistical Process Control Chart](https://api.openverse.org/v1/images/29be3ca6-6e4d-457d-b7b9-cb1e0d7f5a15/thumb/); [1999- Gun-related deaths USA](https://api.openverse.org/v1/images/0861a3ff-f19d-42ee-8790-cbbd5681047a/thumb/); [1910- Fertility rate - United States](https://api.openverse.org/v1/images/fecf5da3-50f8-4214-870a-dc569caef376/thumb/) (9 corpus records)

---

### ellingham diagram

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value, compare

**Encodes.** The standard free energy of formation of oxides (or sulfides) against temperature as straight lines; a lower line means a more stable compound, so the chart shows which metals can reduce which oxides.

**Use when.** A metallurgy or chemistry student is explaining smelting, reducing agents, or why carbon reduces iron oxide at high temperatures. Connects history (the Iron Age, smelting) with thermodynamics in a single picture, which suits interdisciplinary courses.

**Avoid when.** Only one reaction is of interest (compute delta G directly). Kinetics and practical conditions also matter; a favourable line crossing does not guarantee a fast reaction.

**Visual grammar.** Temperature on x; delta G on y; one line per reaction labelled; phase-change kinks; crossing points highlighted. Label carbon monoxide and carbon dioxide lines specially, since their crossing explains blast furnaces.

**Interactions.** Pick two lines and see the temperature above which reduction becomes favourable. Hover a crossing to show the reaction equation and the temperature.

**Build notes.** Lines from tabulated delta H and delta S; plot with any line library.

**Neighbors.** phase diagram: states across conditions · pourbaix diagram: aqueous stability · line chart: families of lines

**Corpus examples.** [Ellingham Richardson-diagram english](https://api.openverse.org/v1/images/ff605577-8c10-4568-89b8-6aba92f9cf26/thumb/); [Ellingham-Richardson](https://api.openverse.org/v1/images/f6bfea79-9ca9-49c0-935a-5cc59d632b49/thumb/); [Ellingham diagram](https://api.openverse.org/v1/images/befa07dd-0ae5-4d19-9630-68ec4827937b/thumb/) (3 corpus records)

---

### forest plot

**Tier:** specialist · **Data shape:** quantities by category, distribution · **Task:** compare

**Encodes.** Effect estimates from several studies or subgroups as points with horizontal confidence intervals, stacked in rows, with a vertical line of no effect and a pooled estimate (often a diamond) at the bottom.

**Use when.** A student is reading or writing a meta-analysis, comparing effect sizes across studies, or showing regression coefficients with intervals in psychology, medicine or ecology.

**Avoid when.** There is one estimate (state it in text); the student needs raw data distributions (use box plots).

**Visual grammar.** One row per study with its label; point size proportional to weight; interval whiskers; a reference line at 0 or 1 (log scale for ratios); the pooled diamond.

**Interactions.** Sort by effect or year; hover for sample size and weight; toggle studies in and out to see how the pooled estimate changes (leave-one-out).

**Build notes.** Data is {study, estimate, lower, upper, weight}. R metafor or Python forestplot for static versions; in the browser, error bars in Plotly or Vega-Lite.

**Neighbors.** funnel plot: checks publication bias in the same meta-analysis · box plot: raw spread · bar chart: point values without uncertainty

**Data forms.** Forest plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Generic forest plot](https://api.openverse.org/v1/images/f112d52c-d44a-4b87-930f-65c445d16513/thumb/); [A small forest plot](https://api.openverse.org/v1/images/c32be3a3-c1fe-418d-9155-39ca2775b781/thumb/); [Forest Plot - geograph.org.uk - 7199626](https://api.openverse.org/v1/images/0c19d945-3fa1-44d2-978f-d2c4e9b933a6/thumb/) (12 corpus records)

---

### funnel plot

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** identify / classify

**Encodes.** Each study's effect size against its precision (or sample size). Small studies scatter widely, large ones cluster, forming a funnel; asymmetry suggests publication bias.

**Use when.** A psychology or medical student is evaluating a meta-analysis or learning about the file-drawer problem and replication. Pairs naturally with a lesson on the replication crisis: students can see why small, surprising studies get published and large null results do not.

**Avoid when.** There are fewer than about 10 studies; the goal is to present effects themselves (use a forest plot). Do not read asymmetry as proof of bias; real differences between small and large studies (heterogeneity) can produce the same shape.

**Visual grammar.** Effect on x; standard error (inverted) or sample size on y; a vertical line at the pooled effect; diagonal pseudo-confidence lines forming the funnel.

**Interactions.** Add or remove hypothetical missing studies (trim-and-fill) and watch the pooled estimate move; hover to identify studies. Let the student hide studies below a significance threshold and watch the funnel become lopsided, which makes the file-drawer effect concrete.

**Build notes.** Scatter plus two computed lines from pooled effect plus or minus 1.96 times SE. Any plotting library. Most meta-analysis packages (R metafor funnel(), Python PythonMeta) output the data directly; label axes in plain words for non-specialists.

**Neighbors.** forest plot: the effect estimates themselves · scatterplot: general two-variable relation · volcano plot: effect against significance for many tests

**Data forms.** Funnel plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Signup.experiment.post-edit.funnel.dewiki](https://api.openverse.org/v1/images/de4549af-a409-406c-ab45-5f91c190f1c8/thumb/); [Signup.experiment.post-edit.funnel.itwiki](https://api.openverse.org/v1/images/73f86ffa-0cdc-4597-b469-57d462a2410b/thumb/); [Signup.experiment.pre-edit.funnel.itwiki](https://api.openverse.org/v1/images/9a1ab020-4a9a-4012-875c-a348b9f28eb1/thumb/) (13 corpus records)

---

### growth percentile chart

**Tier:** specialist · **Data shape:** change over time, distribution · **Task:** read off a value, compare

**Encodes.** A reference set of percentile curves (for example 3rd to 97th) of a body measurement by age, against which one child's measurements are plotted, so position reads as percentile.

**Use when.** A health science or nursing student is learning how paediatric growth is monitored, or explaining percentiles with a familiar example; also any case of tracking one individual against a reference distribution over age.

**Avoid when.** There is no reference population; the student is analysing a whole cohort rather than individuals (use box plots by age).

**Visual grammar.** Age on x, measurement on y with units; labelled percentile curves; the individual's points joined in order; separate charts by sex.

**Interactions.** Enter measurements and see the percentile computed; hover to show which percentile band a point sits in; toggle reference datasets (WHO versus CDC).

**Build notes.** Reference percentile tables (LMS parameters) are published by the WHO and CDC; draw curves as lines and the individual as a point series.

**Neighbors.** line chart: plain time series · control chart: an individual series against limits · box plot: percentiles of a cohort

**Data forms.** Growth percentile chart, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Growth of wealth inequality (US) area chart](https://api.openverse.org/v1/images/600999d6-c8f9-4cc2-9e35-3a4bdbed58a8/thumb/); [1989- Growth of wealth inequality (US) area chart](https://api.openverse.org/v1/images/a941af6c-3d84-478f-a97f-ee8169e66102/thumb/); [1989- Growing wealth inequality (US) including area chart](https://api.openverse.org/v1/images/2f991c74-77cb-468b-9953-a9dfd7b8eb9f/thumb/) (5 corpus records)

---

### hertzsprung-russell diagram

**Tier:** specialist · **Data shape:** correlation / multivariate, classification · **Task:** find relationships, identify / classify, explain a mechanism
**Also called:** colour-magnitude diagram

**Encodes.** Stars placed by temperature (or colour) against luminosity (or absolute magnitude). Most fall on the main sequence; giants, supergiants and white dwarfs form distinct regions that trace stellar evolution.

**Use when.** An astronomy student is classifying stars, explaining stellar life cycles, or estimating a cluster's age from its turn-off point. A colour-magnitude diagram is the observational version. A rich exploratory dataset: students can find clusters, the main sequence, and white dwarfs themselves before being told the names.

**Avoid when.** The student is studying one star's variability (use a light curve). Do not imply that stars move along the main sequence as they age; evolutionary tracks leave it.

**Visual grammar.** Temperature decreasing to the right (historic convention); luminosity on a log axis; points coloured by star colour; regions labelled. Use a log scale for luminosity and note the reversed temperature axis prominently.

**Interactions.** Hover for star names; animate a star's evolutionary track; load a cluster and fit an isochrone. Filter to one star cluster and estimate its age from the main-sequence turn-off.

**Build notes.** Gaia or HYG star catalogues; a scatter with reversed x and log y in Plotly or Vega-Lite. Gaia DR3 subsets are small enough for the browser when limited to bright stars.

**Neighbors.** scatterplot: general form · light curve: one star over time · phase diagram: regions as states of matter

**Data forms.** Hertzsprung–Russell diagram, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Image Hertzsprung-Russell Diagram](https://api.openverse.org/v1/images/c835e820-28ca-4687-a7ab-388644d510da/thumb/); [Image Hertzsprung-Russell Diagram II](https://api.openverse.org/v1/images/693f9a28-7eb5-4ff2-950a-5a661932dff6/thumb/); [Gaia’s Hertzsprung-Russell diagram ESA393151](https://api.openverse.org/v1/images/a4d43d94-5989-4efd-9ee1-8868014f71b3/thumb/) (63 corpus records)

---

### hodograph

**Tier:** specialist · **Data shape:** states & dynamics · **Task:** explain a mechanism

**Encodes.** The tip of a velocity vector traced over time or height, so the curve shows how direction and speed change. Used in meteorology for wind with altitude and in mechanics for orbits.

**Use when.** A meteorology student is reading wind shear for storm forecasting, or a physics student is studying velocity in orbital or projectile motion. Physics students can trace the hodograph of a planet's orbit, which is a circle, a surprising and memorable result.

**Avoid when.** Speed and direction are better shown separately over time (use line charts). Readers often confuse the hodograph's shape with the object's path; label it as velocity space.

**Visual grammar.** Polar or Cartesian velocity axes centred at zero; the curve with points labelled by height or time; range rings. Number points by height (or time) in order so the curve's direction is clear.

**Interactions.** Hover to show the vector at each level; animate the vector moving along the curve. Animate a wind profile changing through a day to show shear evolving.

**Build notes.** Convert speed and direction to u, v components; plot as a path. MetPy has hodograph helpers.

**Neighbors.** skew-t diagram: the companion temperature profile · phase portrait: trajectories in a state space · stereonet [instruments]: directions on a sphere · line chart: speed and direction over time

**Corpus examples.** [Kepler hodograph family](https://api.openverse.org/v1/images/d8b47676-d183-4c03-817f-7f9b5fb36278/thumb/); [Angular velocity hodograph](https://api.openverse.org/v1/images/5ea85c0c-0a00-4262-a794-02451b0a794d/thumb/); [Kepler hodograph](https://api.openverse.org/v1/images/21106a72-63dd-4ddd-9c6f-306b0bac7ef7/thumb/) (5 corpus records)

---

### hydrograph

**Tier:** specialist · **Data shape:** change over time · **Task:** see trend, read off a value

**Encodes.** River discharge (flow volume per second) over time at one gauge, often with rainfall as inverted bars above, showing lag time, peak flow and recession after a storm.

**Use when.** A geography or civil engineering student is analysing flood response, comparing urban and rural catchments, or studying the water cycle. A clear way to teach why paved urban areas flood faster: two hydrographs side by side make lag time and peak height comparable.

**Avoid when.** There is no time series of flow; the question is spatial (use a hydrological map). Do not compare gauges with very different catchment sizes without normalising discharge by area.

**Visual grammar.** Time on x; discharge on the left y; rainfall bars hanging from the top on a right axis; peak and lag time annotated. Use the same time axis for rainfall and discharge so lag time can be read horizontally.

**Interactions.** Select a storm event to zoom; adjust a land-use slider in a teaching model to see the peak sharpen; hover for values.

**Build notes.** USGS and national agencies publish gauge data; a dual-axis chart in Plotly or Vega-Lite layering. USGS Water Services provides JSON for US gauges; keep units (m3/s or cfs) visible.

**Neighbors.** rating curve: converts water level to discharge · line chart: general trend · hydrological map [maps]: where the river and catchment are

**Data forms.** Rating curve / hydrograph, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Argentina hydrographic map](https://api.openverse.org/v1/images/5183ffc0-0895-43c1-a476-9d4c9b450146/thumb/); [Emblem of the Spanish Navy Hydrographic School](https://api.openverse.org/v1/images/a9dc4e66-ccdc-4879-a40f-7e71db6d6eec/thumb/); [Manitoba Hydrographic Surveys Map Showing Location of Gauging Stations (1914)](https://api.openverse.org/v1/images/dc8a7522-19a6-446b-b7c8-fba02ea7ff66/thumb/) (7 corpus records)

---

### kaplan-meier survival curve

**Tier:** specialist · **Data shape:** change over time · **Task:** see trend, compare

**Encodes.** The estimated probability of surviving (or not yet experiencing an event) over time, as a step function that drops at each event, with censored cases marked as ticks.

**Use when.** A medical, public health or biostatistics student is comparing time-to-event between groups: treatment arms, patient subgroups, time until relapse, or even time until a student drops a course.

**Avoid when.** There is no censoring or time-to-event structure; the student needs hazard ratios across many covariates (use a forest plot of a Cox model).

**Visual grammar.** Time on x; survival probability from 1 down on y; stepped curves per group; censor ticks; a risk table of numbers at risk below the plot.

**Interactions.** Hover for survival at a time; toggle confidence bands; show the median survival line; switch groups.

**Build notes.** Python lifelines KaplanMeierFitter or R survival; in the browser, compute the product-limit estimate and draw a step line.

**Neighbors.** step chart: the general stepped form · line chart: continuous series · forest plot: hazard ratios by subgroup · life table: the actuarial table of the same idea

**Data forms.** Kaplan–Meier curve in `references/forms/time.md` · Kaplan–Meier survival curve, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Courbe survie locotracteurs Kaplan Meier](https://api.openverse.org/v1/images/09d9395f-7074-4341-8404-e49940835ed2/thumb/); [Kaplan-Meyer plot](https://api.openverse.org/v1/images/3b254aea-3db7-4c26-a7eb-0776e5fe226a/thumb/); [Satisfaction Schema2 survival wiki](https://api.openverse.org/v1/images/1a77d7ea-0966-44bd-9d5a-08158e0d7f29/thumb/) (9 corpus records)

---

### keeling curve

**Tier:** specialist · **Data shape:** change over time · **Task:** see trend, explain a mechanism

**Encodes.** Atmospheric CO2 concentration measured at Mauna Loa since 1958: a rising trend with a seasonal sawtooth from Northern Hemisphere plant growth.

**Use when.** An environmental or earth science student is explaining climate change evidence, seasonal cycles, or decomposing a time series into trend and seasonality. A strong first dataset for students learning time-series decomposition, because trend and seasonal components are both large and easy to see.

**Avoid when.** The data are not a long, regularly sampled series. Avoid starting the y axis at zero; the change of about 100 ppm becomes invisible, which is a common honest-scale debate worth raising with the student.

**Visual grammar.** Years on x; ppm CO2 on y; the monthly series in a thin line; the deseasonalised trend in a thicker line; an inset of one year's cycle. Label the seasonal amplitude and the annual growth rate directly on the chart.

**Interactions.** Zoom from decades to a single year; toggle trend and seasonal components; extend with projections. A toggle that overlays ice-core values to extend the record back hundreds of thousands of years.

**Build notes.** NOAA and Scripps publish the monthly data; a line chart with a moving average or STL decomposition (statsmodels).

**Neighbors.** line chart: general trend · area chart: volume over time · pollen diagram: longer climate records from cores

**Corpus examples.** [Mauna Loa CO2 monthly mean concentration](https://api.openverse.org/v1/images/7151983b-81bb-4f7c-8a62-cd6c4b47c4ea/thumb/); [Mauna Loa CO2 monthly mean concentration NO](https://api.openverse.org/v1/images/a96716ea-3a7f-4d72-b7e3-9df1652c2ade/thumb/) (4 corpus records)

---

### lexis diagram

**Tier:** specialist · **Data shape:** events in time, distribution · **Task:** read off a value

**Encodes.** Demographic events on a grid of calendar time (x) against age (y), so each person's life is a 45-degree line and the chart separates age, period and cohort effects.

**Use when.** A demography, epidemiology or sociology student is distinguishing age, period and cohort effects or explaining how rates are computed. Helps students reading studies about generations (millennials, baby boomers) see what a cohort effect means.

**Avoid when.** Only one of age, period or cohort matters (use a line chart). Cohort and age effects can be confounded in cross-sectional data; the diagram helps show why.

**Visual grammar.** Calendar time on x; age on y; diagonal life lines; cells of the grid as counting units; cohorts labelled. Use equal time units on both axes so life lines are at exactly 45 degrees.

**Interactions.** Highlight a cohort diagonal, a period column or an age row; shade cells by rate. Click a cell to show which cohort, age and year it belongs to.

**Build notes.** SVG grid with diagonal lines; shading as a heatmap.

**Neighbors.** population pyramid: age structure at one time · heatmap [grids-tables]: rates by age and year · spacetime diagram: the same diagonal geometry in physics · line chart: rates over time for one group

**Corpus examples.** none with a public image (1 corpus records)

---

### life table

**Tier:** specialist · **Data shape:** quantities by category, distribution · **Task:** read off a value

**Encodes.** A population's mortality by age in rows: for each age band, the number alive, deaths, probability of dying, and remaining life expectancy. A table form often paired with survival curves.

**Use when.** A demography, ecology, actuarial or public health student is computing life expectancy or comparing survivorship of species or populations. Ecology students compare type I, II and III survivorship using life tables; humanities students can use historical parish records to build one.

**Avoid when.** The student wants a visual pattern rather than exact values (plot a survivorship curve as a line chart). Period life expectancy is not a prediction for a person born today; label the type of table clearly.

**Visual grammar.** Age bands as rows; standard columns (lx, dx, qx, ex); clear units and radix (for example per 100,000). Show column abbreviations with plain-language headers (number alive, deaths, chance of dying).

**Interactions.** Edit death counts and see life expectancy recompute; toggle a linked survivorship line chart. A linked survivorship curve that updates as table values are edited.

**Build notes.** An HTML table with computed columns; formulas are standard and easy in JS or a spreadsheet. Spreadsheet formulas are a good way for students to build the table themselves.

**Neighbors.** kaplan-meier survival curve: survival as a curve · table [grids-tables]: general tabular data · population pyramid: age structure

**Corpus examples.** [On the Construction of Life-Tables, illustrated by a New Life-Table of the Healthy Districts of England](https://api.openverse.org/v1/images/57c4b7c1-e890-4754-bb4e-ee46e4ecf6eb/thumb/); [Life table for the aml data](https://api.openverse.org/v1/images/1c2ee231-0402-4e90-afed-725dc85b35fa/thumb/); [File:Conways game of life table on table.png](https://api.openverse.org/v1/images/348f8044-d2fb-4a50-b004-7f4bc73913f6/thumb/) (10 corpus records)

---

### light curve

**Tier:** specialist · **Data shape:** change over time, measured signal · **Task:** see trend, identify / classify

**Encodes.** The brightness of an astronomical object over time. Periodic dips reveal transiting exoplanets, regular pulses reveal variable stars, and a rise and fall reveals supernovae.

**Use when.** An astronomy or physics student is analysing telescope data (Kepler, TESS), finding a planet's transit, or measuring a variable star's period. Citizen-science projects such as Planet Hunters let students work with real light curves, which makes this a motivating hands-on representation.

**Avoid when.** Brightness is not measured over time; the student needs the object's spectrum (use a spectrogram or line chart of wavelength). Instrumental systematics (spacecraft rolls, gaps) can look like transits; show data-quality flags.

**Visual grammar.** Time on x (days or phase); relative flux or magnitude on y (magnitude axes run upside down); individual measurements as dots with a fitted model line. Mark transit depth and duration with annotations and give the period in days.

**Interactions.** Fold the curve by a period slider so transits line up; zoom into a dip; overlay a transit model with adjustable planet radius.

**Build notes.** Python lightkurve fetches Kepler and TESS data; in the browser, a scatter with a period-folding transform. For long missions use canvas rendering; folding by period requires only a modulo on time.

**Neighbors.** line chart: general series · signal trace [instruments]: instrument readings over time · hertzsprung-russell diagram: star populations

**Data forms.** Light curve, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [NASA’s Webb Confirms Its First Exoplanett - transit light curve](https://api.openverse.org/v1/images/2bc077aa-1dc0-4f43-8191-51a424e7ca8a/thumb/); [Light curve of Betelgeuse](https://api.openverse.org/v1/images/5c6d4b34-9f9e-4730-9a0f-8691101e2972/thumb/); [201 Penelope light curve](https://api.openverse.org/v1/images/5c6c1ec9-2ac2-45ea-9f09-c39f64645456/thumb/) (33 corpus records)

---

### manhattan plot

**Tier:** specialist · **Data shape:** quantities by category · **Task:** identify / classify, locate / navigate

**Encodes.** Statistical significance (-log10 p-value) for hundreds of thousands of genetic variants, ordered by chromosome position, so strong associations rise as skyscrapers above a genome-wide threshold line.

**Use when.** A genetics or bioinformatics student is reading or presenting a genome-wide association study (GWAS) and needs to locate significant loci. Good for introducing multiple-comparison correction, because the threshold line visibly moves when the number of tests changes.

**Avoid when.** Tests are not ordered along a genome or sequence; there are only a few tests (use a table or forest plot). A tall peak shows association, not causation or the causal gene; nearby genes in linkage share the signal.

**Visual grammar.** Chromosomes along x in alternating colours; -log10(p) on y; a horizontal significance line (often 5e-8); top hits labelled with gene names. Alternate two neutral colours by chromosome and reserve a highlight colour for significant hits.

**Interactions.** Zoom into a chromosome; hover for variant id, gene and p-value; click a peak to open a regional plot. A threshold slider that switches between nominal, Bonferroni and false-discovery corrections.

**Build notes.** Data is {chrom, pos, p}. Compute cumulative positions; render with WebGL or canvas for large sets (Plotly scattergl), or Python qmplot.

**Neighbors.** volcano plot: effect size against significance · karyotype ideogram [pictorial]: chromosome layout · scatterplot: the underlying mark

**Data forms.** Manhattan plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Genomic hairs Nature mars 2016 cc-by-sa4 graph fr](https://api.openverse.org/v1/images/1adc8498-8811-4191-85dd-cf76599ff6d7/thumb/); [Genomic hairs Nature mars 2016 cc-by-sa4 graph en](https://api.openverse.org/v1/images/e5d389ee-6603-4a6c-bb5e-1dfa8fd5ef6d/thumb/) (2 corpus records)

---

### mohr's circle

**Tier:** specialist · **Data shape:** states & dynamics · **Task:** read off a value, explain a mechanism

**Encodes.** The state of stress (or strain) at a point drawn as a circle in normal-stress against shear-stress space; rotating around the circle gives the stresses on planes at different angles, and the extremes give principal stresses.

**Use when.** A mechanical, civil or geology student is computing principal stresses or failure planes. Also useful for soil mechanics (failure envelopes) and for building intuition about tensor rotation in any physics course.

**Avoid when.** Software output alone is needed without understanding. Angles on the circle are double the physical angles; beginners miss this, so label it.

**Visual grammar.** Normal stress on x, shear on y; the circle with centre and radius labelled; points for the given planes; angles marked at double size. Show the physical element beside the circle, rotating in sync.

**Interactions.** Drag the stress inputs to resize the circle; rotate a plane angle and see the point move. Add a failure envelope line and see whether the circle touches it.

**Build notes.** Centre = (sx+sy)/2, radius from shear; SVG and a little trigonometry. Plain SVG with sliders; keep the sign convention stated.

**Neighbors.** stereonet [instruments]: orientations of planes · nomogram: graphical computation · phase portrait: geometry as calculation

**Data forms.** Mohr's circle, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Mohr Circle plane stress (angle)](https://api.openverse.org/v1/images/b8c8757d-2392-4366-b7c6-56d885d85ccf/thumb/); [Mohr Circle plane stress (pole)](https://api.openverse.org/v1/images/bf74caa7-c27a-4960-a668-4a4c8f0cde04/thumb/); [Mohr Circle example (pole)](https://api.openverse.org/v1/images/cfea218a-3be7-4dab-b421-f058888e3f70/thumb/) (26 corpus records)

---

### moody chart

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** The Darcy friction factor in pipe flow against Reynolds number for a family of relative roughness curves, separating laminar, transition and turbulent regimes.

**Use when.** A fluid mechanics or civil engineering student is computing head loss in pipes or learning flow regimes. Helps students see why laminar and turbulent flow behave so differently, a recurring conceptual hurdle.

**Avoid when.** An equation solver is available and the student only needs a number (compute it, but the chart still teaches regimes). Interpolating between roughness curves by eye introduces error; show computed values beside the chart.

**Visual grammar.** Log Reynolds number on x; log friction factor on y; the laminar line; a curve per roughness value labelled on the right; regime zones. Shade the transition zone and label laminar (f = 64/Re).

**Interactions.** Enter Reynolds number and roughness to see the point and value; highlight the regime. Animate a flow speed slider that moves the point across regimes.

**Build notes.** Compute curves from the Colebrook equation; plot on log axes.

**Neighbors.** nomogram: graphical calculation · phase diagram: regimes as regions · line chart: families of curves

**Corpus examples.** [Diagrama de Moody](https://api.openverse.org/v1/images/70f570c2-8085-4fcb-b65b-149339e9f6e8/thumb/); [Moody chart ar](https://api.openverse.org/v1/images/2f06c3c6-449c-4871-883f-870f72645c26/thumb/); [Moody Chart highlighting the smooth pipe line](https://api.openverse.org/v1/images/9c556529-559c-4fd3-a10b-3a609f9f39e1/thumb/) (2 corpus records)

---

### nomogram

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** A graphical calculator: two or more scaled lines arranged so that a straight edge laid across known values intersects the answer on another scale.

**Use when.** A student is learning how formulas were computed before electronic calculators, or needs an intuitive tool for a clinical or engineering formula (body surface area, dosage). Clinical nomograms (for example for predicting risk) are still used; students can see how a regression model becomes a paper tool.

**Avoid when.** Precision matters more than intuition (compute directly). Non-linear scales mislead if read as linear; label ticks densely.

**Visual grammar.** Parallel or curved scales with ticks and labels; an isopleth line connecting values; units on every scale. Use enough ticks for the needed precision and keep the scales parallel when possible.

**Interactions.** Drag the two ends of a ruler line and see the answer; highlight how scales relate to the formula. Show the formula and the computed value beside the ruler line.

**Build notes.** Python pynomo builds nomograms; interactive versions are SVG scales with a draggable line.

**Neighbors.** slide rule scale [instruments]: computation by sliding scales · psychrometric chart: multi-property lookup · moody chart: engineering lookup chart · line chart: families of curves for the same formula

**Corpus examples.** none with a public image (7 corpus records)

---

### nyquist plot

**Tier:** specialist · **Data shape:** correlation / multivariate, measured signal · **Task:** read off a value

**Encodes.** A transfer function's frequency response traced in the complex plane (real against imaginary) as frequency sweeps; encirclements of -1 indicate closed-loop instability.

**Use when.** A control engineering student is applying the Nyquist stability criterion or relating gain and phase margins. Most useful after students already understand bode plots; it then shows stability margins in one picture.

**Avoid when.** The audience needs gain and phase separately (use a bode plot). Beginners lose track of direction; always draw arrows for increasing frequency and include negative frequencies as a mirror.

**Visual grammar.** Real and imaginary axes at equal scale; the curve with arrows for increasing frequency; the critical point -1 marked. Zoom near the critical point; that is where the decision lies.

**Interactions.** A gain slider that scales the curve and shows when it encircles -1; hover for frequency at a point. Link each point to the corresponding frequency on a bode plot by hover.

**Build notes.** python-control nyquist_plot, or evaluate H(jw) in JS and draw a path.

**Neighbors.** bode plot: magnitude and phase against frequency · root locus: pole locations · smith chart: impedance in the complex plane · phase portrait: trajectories in a plane

**Corpus examples.** [G-Contour-for-Nyquist-plot](https://api.openverse.org/v1/images/89755242-dc6e-4336-9ead-a8a1d5484e9e/thumb/); [Nyquist grid](https://api.openverse.org/v1/images/998be4bb-cc01-42b9-8f1f-b425960d1f15/thumb/); [Johnson-nyquist-noise-power-spectral-density-of-ideal-resistor](https://api.openverse.org/v1/images/0fdbce5a-3273-4714-a75a-cc9f0cacb3c9/thumb/) (3 corpus records)

---

### pca biplot

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** find relationships

**Encodes.** Observations projected onto the first two principal components as points, with the original variables drawn as arrows showing how strongly and in which direction each loads on those components.

**Use when.** A student has many correlated variables (survey items, morphological measurements, gene expression) and wants to see the main axes of variation and which variables drive them.

**Avoid when.** There are only two or three variables (use a scatterplot); the audience has not met PCA and the point is a simple relationship.

**Visual grammar.** PC1 and PC2 axes labelled with percent variance explained; points coloured by group; variable arrows from the origin with labels; equal axis scaling.

**Interactions.** Choose which components to show; hover arrows to see loadings; toggle points or arrows; brush points to see their raw values.

**Build notes.** Compute with scikit-learn PCA or ml-pca in JS; draw points and arrows in SVG or Plotly. Standardise variables first and say so.

**Neighbors.** scatterplot: two raw variables · heatmap [grids-tables]: correlation matrix of the variables · network diagram [node-link]: variable relations as links

**Data forms.** PCA biplot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Cyrtodactylus santana (10.3897-zookeys.1139.96508.figure3) phylogeny PCA](https://api.openverse.org/v1/images/33d7d786-d239-402d-b684-c1b938f6728c/thumb/); [Locations, dates and MDS plot of ancient Eurasian hunter-gatherers (PCA)](https://api.openverse.org/v1/images/13869572-08b2-49cf-93e6-9a7405442a70/thumb/); [Procrustes-transformed PCA plot of genetic variation of worldwide populations](https://api.openverse.org/v1/images/403830a7-b18a-4b51-8d05-a7306a198035/thumb/) (20 corpus records)

---

### phase diagram

**Tier:** specialist · **Data shape:** states & dynamics, classification · **Task:** read off a value, explain a mechanism

**Encodes.** Regions of a substance's state (solid, liquid, gas, or alloy phases) across two conditions such as temperature and pressure or composition, separated by boundary lines with triple and critical points.

**Use when.** A chemistry, physics, materials or earth science student is predicting what phase exists under given conditions, or explaining boiling, melting and alloys. Also effective for everyday puzzles: why pressure cookers cook faster, why ice skates glide, why water boils at lower temperature on mountains.

**Avoid when.** The student is plotting a dynamical system's trajectories (use a phase portrait, which is a different idea despite the name). Beginners read boundary lines as gradual zones; emphasise that crossing a line is a phase change.

**Visual grammar.** Conditions on the axes with units; region labels; boundary curves; triple and critical points marked. Use a log pressure axis for water so the triple point and atmospheric pressure both fit.

**Interactions.** Drag a point to see which phase it is in; animate a path such as heating at constant pressure; hover boundaries for the process name.

**Build notes.** Region polygons or computed boundary curves (Clausius-Clapeyron) in SVG; for alloys use published data. For alloys, lever-rule calculations can run live in JS.

**Neighbors.** pourbaix diagram: stability regions by potential and pH · ellingham diagram: free energy by temperature · phase portrait: dynamics, not states

**Corpus examples.** [Iron carbon phase diagram](https://api.openverse.org/v1/images/9f8ba5ca-b397-4d22-a1b8-de62199457c4/thumb/); [NaHg phase diagram](https://api.openverse.org/v1/images/df09f31c-e60d-4248-a017-680bcca71f63/thumb/); [Bi-In phase diagram](https://api.openverse.org/v1/images/7c7a0c9c-751a-420d-8921-209d0de5740c/thumb/) (8 corpus records)

---

### phase portrait

**Tier:** specialist · **Data shape:** states & dynamics · **Task:** explain a mechanism

**Encodes.** Trajectories of a dynamical system in its state space (for example position against velocity, or predator against prey), with arrows of the vector field, showing fixed points, cycles and stability.

**Use when.** A math, physics, biology or neuroscience student is studying differential equations: pendulums, predator-prey models, neuron models such as FitzHugh-Nagumo. Especially helpful in computational neuroscience for understanding spiking and resting states of neuron models.

**Avoid when.** The student needs values over time (use line charts, ideally linked). Students often conflate trajectories with physical paths; label axes as state variables.

**Visual grammar.** State variables on the axes; a grid of small direction arrows; several trajectories; fixed points marked by stability type; nullclines optional. Draw nullclines in distinct dashed colours and mark fixed points as filled (stable) or open (unstable).

**Interactions.** Click to drop an initial condition and watch the trajectory integrate; sliders for parameters; a linked time-series view.

**Build notes.** Integrate with a simple Runge-Kutta in JS; draw a quiver field and paths in SVG or canvas. Keep integration step small and stop trajectories that leave the view.

**Neighbors.** bifurcation diagram: how behaviour changes with a parameter · line chart: each variable over time · state diagram [node-link]: discrete states, not continuous

**Data forms.** Phase portrait, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Phase Portrait Sadle](https://api.openverse.org/v1/images/50664615-e83d-4749-bfa2-84f3c2ec14c0/thumb/); [Pendulum phase portrait](https://api.openverse.org/v1/images/f8f7eca3-c953-4fa7-ab71-34b23a4cbb4a/thumb/); [Van der pols equation phase portrait](https://api.openverse.org/v1/images/09564285-a5ac-412a-9316-002d295777a5/thumb/) (26 corpus records)

---

### phillips curve

**Tier:** specialist · **Data shape:** correlation / multivariate, change over time · **Task:** find relationships, explain a mechanism

**Encodes.** The relationship between unemployment (x) and inflation (y) for an economy, usually as dated points joined in time order, showing the short-run trade-off and how it shifts.

**Use when.** An economics student is studying macroeconomic policy trade-offs, expectations, or why the relationship broke down in the 1970s. Works well for a class debate about whether policy can exploit a trade-off, since the scattered later decades contradict the clean early curve.

**Avoid when.** The student needs each variable's history on its own (use line charts); the question is not about the trade-off. Do not fit one curve through all decades without labelling eras; it hides the shifts that are the main lesson.

**Visual grammar.** Unemployment on x, inflation on y, both in percent; points labelled by year; a connecting path; an optional fitted curve per era.

**Interactions.** A year slider that draws the path; colour by decade; overlay theoretical curves for different expected inflation. Let students draw their own predicted curve before revealing the data for a chosen decade.

**Build notes.** A connected scatterplot of two time series; data from FRED or national statistics. Vega-Lite with order channel or Plotly lines+markers. FRED series UNRATE and CPIAUCSL give US data; compute inflation as year-over-year percentage change.

**Neighbors.** scatterplot: any two-variable relation · line chart: each series over time · phase portrait: trajectories in a state space

**Corpus examples.** [U.S. Phillips Curve 2000 to 2013](https://api.openverse.org/v1/images/1b69d571-e95f-4dc3-9980-cfa9535ff5e8/thumb/); [Early phillips curve](https://api.openverse.org/v1/images/5e93b92f-f362-4980-81ec-adeec6843c71/thumb/); [Phillips Curve](https://api.openverse.org/v1/images/2f290532-5dd5-4697-aac6-b727e70ce45a/thumb/) (4 corpus records)

---

### piper diagram

**Tier:** specialist · **Data shape:** part-to-whole, classification · **Task:** compare, identify / classify
**Also called:** stiff diagram

**Encodes.** The major ion chemistry of water samples: two ternary triangles (cations and anions) projected into a central diamond, so samples cluster by water type. The related Stiff diagram draws each sample as a polygon of ion concentrations.

**Use when.** A hydrogeology or environmental science student is classifying groundwater or tracing mixing between water sources. Field-course projects comparing springs, wells and rivers produce data that sort clearly on a Piper diagram.

**Avoid when.** There are few samples and few ions (use stacked bars). Concentration magnitude is lost (it shows proportions only); add a Stiff diagram or bar chart for totals.

**Visual grammar.** Two triangles with percentage ticks; a diamond above; points per sample coloured by site; water-type regions labelled. Draw the projection lines lightly so students see how a point in the diamond is derived.

**Interactions.** Hover a point to highlight it in all three plots; filter by site or date. Animate the projection from triangles to diamond for one sample.

**Build notes.** Convert concentrations to milliequivalent percentages and project; Python wqchartpy draws them.

**Neighbors.** soil texture triangle: a single ternary plot · stacked bar chart: ion composition per sample · pourbaix diagram: aqueous chemistry stability

**Data forms.** Piper / Stiff diagram, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Billie Piper jumps on the Winston bandwagon](https://api.openverse.org/v1/images/520ad0d1-8f87-4f57-baa4-edca817f08ea/thumb/); [Hydrochemical facies in the Piper diagram](https://api.openverse.org/v1/images/307db32e-a901-4a09-9cdc-fe4c9f5e84d4/thumb/); [Stiff diagram](https://api.openverse.org/v1/images/753bd0e4-8d4c-46fe-a279-7dfaf6472da8/thumb/) (7 corpus records)

---

### pollen diagram

**Tier:** specialist · **Data shape:** change over time · **Task:** see trend
**Also called:** ice core profile

**Encodes.** Changes in pollen or other proxies down a sediment or ice core, as side-by-side curves per taxon against depth or age, reconstructing past vegetation and climate. Ice core profiles show isotopes and gases the same way.

**Use when.** A geology, archaeology or environmental science student is reconstructing past climate or land use from core data. Archaeology students can relate forest clearance to farming arrival; climate students relate vegetation to warming and cooling periods.

**Avoid when.** There is one variable (use a line chart). Percentages are relative; a rise in one taxon can reflect a fall in another, a common misreading.

**Visual grammar.** Depth or age on a shared vertical axis increasing downward; one narrow panel per taxon with silhouette curves; zones marked across panels. Add exaggeration curves for rare taxa and shade zones across all panels.

**Interactions.** Hover a depth to show values in every panel; reorder panels; mark zones.

**Build notes.** R rioja or Python stratigraphic plotting; or small multiples in Vega-Lite with a shared y. Neotoma Paleoecology Database provides open pollen data.

**Neighbors.** geological section [drawings]: layers in space · line chart: one series · keeling curve: the modern instrumental record

**Corpus examples.** [Meerfelder Maar Gramineae count pollen diagram](https://api.openverse.org/v1/images/55d522c9-bf7d-4884-b629-0db52138df76/thumb/); [Meerfelder Maar late glacial pollen diagram ca 14600-10500](https://api.openverse.org/v1/images/dd97feaf-6288-4484-9347-1301a3938a92/thumb/); [Hawks tor pollen diagram 1](https://api.openverse.org/v1/images/4b069cdf-008c-4ed8-a3e4-7c25fd9fbe71/thumb/) (35 corpus records)

---

### pourbaix diagram

**Tier:** specialist · **Data shape:** states & dynamics, classification · **Task:** read off a value

**Encodes.** The thermodynamically stable species of an element in water as regions across electrode potential (E) and pH, showing where a metal corrodes, passivates or is immune.

**Use when.** A chemistry or materials student is studying corrosion, electrochemistry or aqueous speciation. Useful for environmental chemistry questions such as why iron rusts in some waters but not others, or for battery and electrolysis projects.

**Avoid when.** Kinetics rather than equilibrium matter; the system is not aqueous. Diagrams assume equilibrium and fixed concentrations; real systems with slow kinetics may differ.

**Visual grammar.** pH on x, potential on y; species regions labelled; water stability lines dashed; boundaries as lines. Shade corrosion, passivation and immunity regions in distinct colours and label them in words.

**Interactions.** Move a point and read the stable species; overlay conditions of a real environment. A concentration slider that shifts boundaries.

**Build notes.** pymatgen can generate Pourbaix diagrams; render regions as polygons. The Materials Project website provides diagrams for many elements to check against.

**Neighbors.** phase diagram: phases by temperature and pressure · ellingham diagram: oxide stability · piper diagram: water composition

**Corpus examples.** [Cu-pourbaix-diagram](https://api.openverse.org/v1/images/40afc7af-49a7-4dba-8031-346732615639/thumb/); [Pourbaix-diagram-for-H-2-O-Fe-system-T-25-o-C-Fe-2-10-ppm-Fe-3-10-6](https://api.openverse.org/v1/images/58a86bc4-3960-49ab-afed-e10d42a142c0/thumb/); [VinwaterPourbaixdiagram2](https://api.openverse.org/v1/images/661a95a1-31d8-4255-bf46-c62e569f5004/thumb/) (21 corpus records)

---

### psychrometric chart

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** The thermodynamic properties of moist air on one chart: dry-bulb temperature, humidity ratio, relative humidity curves, wet-bulb temperature, enthalpy and specific volume.

**Use when.** An HVAC, architecture or mechanical engineering student is designing heating, cooling or humidity control, or locating a thermal comfort zone. Good for architecture students designing passive cooling, or anyone asking why a fan or dehumidifier makes a room feel better.

**Avoid when.** Only one property is needed (compute it). Charts are for a stated atmospheric pressure (altitude); using a sea-level chart at altitude introduces error.

**Visual grammar.** Dry-bulb on x; humidity ratio on the right y; curved relative humidity lines; sloped wet-bulb and enthalpy lines; the comfort zone shaded. Label the most-used lines in plain words and keep the comfort zone clearly outlined.

**Interactions.** Click to place a state and read all properties; draw a process (cooling, humidifying) as a path. Animate an air-conditioning cycle as a path of states.

**Build notes.** Compute with psychrolib; draw curves in SVG or Plotly.

**Neighbors.** nomogram: multi-variable lookup · skew-t diagram: atmosphere profile · phase diagram: states across conditions · scatterplot: measured indoor conditions

**Data forms.** Psychrometric chart, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Psychrometric chart - PMV method](https://api.openverse.org/v1/images/ec4fc0b6-f1d3-42d3-ad60-df8a6426471b/thumb/); [Temperature-relative humidity chart - PMV method](https://api.openverse.org/v1/images/a1124f27-38a9-4246-ba37-ad8cfbba7a03/thumb/); [Humidity lines-SI-Wiki format](https://api.openverse.org/v1/images/33ff512d-678b-4e25-8dfe-6716dfd4c147/thumb/) (3 corpus records)

---

### q-q plot

**Tier:** specialist · **Data shape:** distribution · **Task:** see distribution, compare

**Encodes.** Quantiles of a sample against quantiles of a reference distribution (usually normal). Points on the diagonal mean the distributions match; curves and tails show skew and heavy tails.

**Use when.** A statistics student is checking a normality assumption before a t-test or regression, or comparing two samples' distributions. Also useful when a student is unsure whether to log-transform a variable: comparing q-q plots before and after shows the effect immediately.

**Avoid when.** The audience is not statistical (use a histogram with a normal curve); the sample is tiny. Beginners often over-read small wiggles at the ends; tails always scatter more, so add a confidence band before judging.

**Visual grammar.** Theoretical quantiles on x, sample quantiles on y; a 45-degree reference line; optional confidence band. Keep the aspect ratio square so the 45-degree line really is diagonal.

**Interactions.** Switch the reference distribution; link to a histogram so brushing tails highlights points; show residual q-q plots from a fitted model. A predict-then-reveal exercise: show a histogram, ask the student to sketch the q-q shape, then reveal it.

**Build notes.** Sort the sample, compute theoretical quantiles with an inverse CDF (jStat in JS, scipy.stats.probplot in Python), and plot as a scatter. For more than about 5,000 points, sample or use canvas; the shape stabilises quickly.

**Neighbors.** histogram: shows shape directly · box plot: quantiles summarised · scatterplot: general relation

**Data forms.** Q-Q plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [KBO diagram eccentricity](https://api.openverse.org/v1/images/9bce5bf8-3fec-4465-bd45-4e4539a99e63/thumb/); [QAPF diagram plutonites NL](https://api.openverse.org/v1/images/3e9f25f8-d9cb-4a62-bd06-bfc930358aec/thumb/); [WP April 2011, Editor Survey, Normal Q-Q plot for multilinear regression on WESI scores](https://api.openverse.org/v1/images/67daa37a-5c19-4ba4-bf46-911c988d3606/thumb/) (29 corpus records)

---

### ramachandran plot

**Tier:** specialist · **Data shape:** distribution, correlation / multivariate · **Task:** identify / classify

**Encodes.** The backbone dihedral angles (phi, psi) of each amino acid in a protein structure. Points cluster in allowed regions for alpha helices and beta sheets; points in disallowed regions flag errors.

**Use when.** A biochemistry or structural biology student is learning protein secondary structure or validating a structural model. Helpful for linking the abstract notion of bond angles to visible helices and sheets when paired with a 3D model.

**Avoid when.** The student needs the 3D shape itself (use an illustration or 3D molecular viewer). Glycine and proline behave differently; plot them separately or mark them, or students will misjudge outliers.

**Visual grammar.** Phi on x and psi on y from -180 to 180 degrees; shaded allowed regions; points per residue; glycine and proline sometimes separate. Shade favoured, allowed and disallowed regions in three steps.

**Interactions.** Hover to identify residues; link to a 3D viewer highlighting the residue; filter by secondary structure. Select a region to highlight all residues there on the 3D structure.

**Build notes.** Extract angles with Biopython or MDTraj; scatter with background contour regions. MolProbity provides validated reference regions.

**Neighbors.** scatterplot: general form · phase diagram: regions of stability · heatmap [grids-tables]: angle density

**Data forms.** Ramachandran plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Ramachandran plot Pro](https://api.openverse.org/v1/images/f8423cae-f8a7-42ca-988a-6dfe6f107d64/thumb/); [Ramachandran plot Gly](https://api.openverse.org/v1/images/c00d0c4f-ecd6-4c3d-8ddf-0aa935a569f0/thumb/); [Ramachandran plot pre-Pro](https://api.openverse.org/v1/images/34d8cb79-7869-48b1-9628-0b049ab51efb/thumb/) (5 corpus records)

---

### rating curve

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** The empirical relationship between water level (stage) at a river gauge and discharge, used to convert easy level readings into flow.

**Use when.** A hydrology or engineering student is learning how discharge is estimated or calibrating a gauge from field measurements. Also a gentle introduction to empirical curve fitting and extrapolation risk in a statistics or lab methods class.

**Avoid when.** The student needs flow over time (use a hydrograph). Extrapolating above the highest measured stage is unreliable; flood estimates often fail exactly there, so shade the extrapolated part.

**Visual grammar.** Stage on one axis, discharge on the other; measured points; a fitted power-law curve; often log axes. Show residuals or measurement uncertainty bars so students see the fit is not exact.

**Interactions.** Fit the curve live as points are added; read off discharge for a chosen stage. Let the student add a high-flow measurement and see how much the fitted curve changes.

**Build notes.** Fit Q = a(h - h0)^b by least squares; plot points and curve.

**Neighbors.** hydrograph: discharge over time · nomogram: graphical lookup for formulas · scatterplot: the general form

**Data forms.** Rating curve / hydrograph, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Theoretical rating curve for curbgutter system](https://api.openverse.org/v1/images/6ac6b173-8ec0-4021-b5f3-245932dae51e/thumb/); [Dancing rating curve](https://api.openverse.org/v1/images/907cb95e-33c7-4700-95e2-1d22bdb9029b/thumb/); [Rating curve](https://api.openverse.org/v1/images/8674861c-1e45-4ed2-a479-f95689ef303b/thumb/) (5 corpus records)

---

### roc curve

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** compare, read off a value

**Encodes.** A classifier's true-positive rate against its false-positive rate across all decision thresholds. The area under the curve summarises discrimination; the diagonal is chance.

**Use when.** A machine learning, psychology (signal detection) or diagnostic-testing student is comparing classifiers or choosing a threshold.

**Avoid when.** Classes are very imbalanced and the positive class matters most (add a precision-recall curve); there is one fixed threshold (use a confusion matrix as a table).

**Visual grammar.** Square axes from 0 to 1; the chance diagonal; one curve per model with AUC in the legend; the chosen threshold marked.

**Interactions.** Drag a threshold slider and see the point move along the curve while a confusion matrix updates; compare models by toggling curves.

**Build notes.** Compute with scikit-learn roc_curve or by sorting scores; plot as a line. Pair with a table for the confusion matrix.

**Neighbors.** table [grids-tables]: the confusion matrix at one threshold · line chart: general curve · scatterplot: raw scores by class

**Data forms.** ROC curve, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [ROC curve example highlighting sub-area with low sensitivity and low specificity](https://api.openverse.org/v1/images/58d49c74-06ab-44c8-a72a-31846469c210/thumb/); [Roc curve](https://api.openverse.org/v1/images/53b685c2-aab2-40fd-9439-bf4b8458d840/thumb/); [ROC Curve Youden J](https://api.openverse.org/v1/images/e4567c4b-9fe0-47af-a704-c85a58717788/thumb/) (24 corpus records)

---

### root locus

**Tier:** specialist · **Data shape:** states & dynamics · **Task:** explain a mechanism

**Encodes.** How the closed-loop poles of a feedback system move in the complex plane as a gain parameter varies from zero to infinity, showing where the system becomes unstable or oscillatory.

**Use when.** A control systems student is designing a controller gain or learning how poles relate to response speed and damping. Pairs well with a physical demonstration such as a balancing robot or cruise control, where gain changes visibly change behaviour.

**Avoid when.** The student needs frequency response (use a bode plot). The locus shows pole positions, not the response itself; always pair it with a step response for intuition.

**Visual grammar.** Complex plane with the imaginary axis as the stability boundary; open-loop poles as x and zeros as o; branches with arrows of increasing gain. Shade regions of acceptable damping and settling time so design targets are visible.

**Interactions.** Drag a gain slider and see current poles move along branches while a linked step response updates. Drag a pole or zero of the controller and redraw the locus live.

**Build notes.** python-control root_locus or MATLAB rlocus; in JS compute polynomial roots (math.js) over a gain sweep. Use numerical root finding over a gain sweep; plot with equal axis scaling.

**Neighbors.** bode plot: frequency response · nyquist plot: stability via encirclement · phase portrait: state trajectories

**Corpus examples.** [File:Root locus drawing for K over s.s+1.s2+4s+13.svg](https://api.openverse.org/v1/images/7b233cab-5a0a-4d2b-9db6-8e0564054dd5/thumb/); [Root Locus diagram](https://api.openverse.org/v1/images/958ee220-b29c-481a-954c-6b7c69df4bc2/thumb/); [Root Locus Plot](https://api.openverse.org/v1/images/ded65440-04b7-485a-9c30-842281b8c649/thumb/) (6 corpus records)

---

### skew-t diagram

**Tier:** specialist · **Data shape:** measured signal · **Task:** read off a value

**Encodes.** A vertical profile of the atmosphere from a weather balloon: temperature and dew point against pressure on skewed axes, with reference lines for lapse rates, used to judge stability and storm potential.

**Use when.** A meteorology student is forecasting thunderstorms, computing CAPE, or understanding atmospheric stability. Valuable in a severe-weather unit: students compare soundings from days with and without storms and identify the difference.

**Avoid when.** The audience is non-specialist (use a simple temperature-with-height line chart). The skewed isotherms confuse beginners; give a simple vertical temperature profile first.

**Visual grammar.** Log pressure decreasing upward; isotherms skewed 45 degrees; dry and moist adiabats; temperature and dew point lines; wind barbs at the side. Label CAPE and CIN areas directly and show the lifted parcel path in a contrasting colour.

**Interactions.** Lift a parcel and shade CAPE and CIN; hover for values at each level.

**Build notes.** MetPy SkewT in Python; sounding data from University of Wyoming archives. SounderPy and MetPy fetch soundings; render to SVG for interactivity.

**Neighbors.** hodograph: wind with height · weather map [maps]: horizontal view · psychrometric chart: air moisture properties

**Data forms.** Skew-T log-P diagram, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Annotated Skew T diagram](https://api.openverse.org/v1/images/115e1057-6422-41a1-8d64-6304eb6cca03/thumb/); [Information about skew t diagram](https://api.openverse.org/v1/images/ea91c101-2387-4fb1-abd1-ad324fcfd795/thumb/); [Skew-T](https://api.openverse.org/v1/images/76bad77e-7f81-4481-9800-ed97ca83f57e/thumb/) (3 corpus records)

---

### smith chart

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** read off a value

**Encodes.** Complex impedance or reflection coefficient mapped onto a circle, with circles of constant resistance and arcs of constant reactance, used for impedance matching in radio-frequency circuits.

**Use when.** An electrical engineering student is designing antenna matching networks or transmission lines. Useful once students know complex numbers; it turns tedious impedance arithmetic into geometry.

**Avoid when.** The circuit is not RF or the student only needs a number. Very dense grids overwhelm beginners; start with a simplified chart showing only a few circles.

**Visual grammar.** Unit circle; resistance circles and reactance arcs; normalised impedance points; paths for added components. Highlight the matched centre point and the unit circle edge.

**Interactions.** Add series or shunt components and watch the impedance move; read the reflection coefficient. Animate moving along a transmission line as rotation around the chart.

**Build notes.** scikit-rf plots Smith charts; in the browser compute conformal mapping in SVG.

**Neighbors.** nyquist plot: complex-plane frequency response · nomogram: graphical computation · radiation pattern diagram [instruments]: antenna output · mohr's circle: another calculation-by-circle tool

**Corpus examples.** [SmithChartLineLength](https://api.openverse.org/v1/images/fe5fa581-4840-4524-a367-9b0582ff3bff/thumb/); [Smith chart explanation](https://api.openverse.org/v1/images/4aa25488-f3e5-430c-911a-ca5ca89208d0/thumb/); [Bare Bones Smith Chart - Admittance with annotations](https://api.openverse.org/v1/images/49018cdc-0cec-4704-b251-b805efdca72a/thumb/) (7 corpus records)

---

### soil texture triangle

**Tier:** specialist · **Data shape:** part-to-whole, classification · **Task:** identify / classify, read off a value

**Encodes.** A ternary plot of sand, silt and clay percentages, divided into named texture classes (loam, clay loam, sandy loam), so any sample's composition maps to a class.

**Use when.** An agriculture, ecology or earth science student is classifying soil samples; also a good way to teach any three-part composition. Field sampling projects can feed straight into it, and students learn to read ternary plots, a skill reused in geology and chemistry.

**Avoid when.** There are more than three components (use stacked bars). Reading ternary axes is unfamiliar; beginners follow the wrong grid lines, so highlight the three lines through a point.

**Visual grammar.** An equilateral triangle with three percentage axes; class regions with names; sample points. Rotate tick labels to align with the grid direction each axis uses.

**Interactions.** Enter percentages and see the point and class; drag a point and watch percentages update. A quiz that hides class names until the student guesses.

**Build notes.** Ternary to Cartesian conversion is simple; Plotly scatterternary supports it directly. Class boundaries from the USDA system are public.

**Neighbors.** piper diagram: ternary plots for water chemistry · pie chart [proportion-flow]: one composition · classification chart [grids-tables]: named categories

**Data forms.** Soil texture triangle, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Soil textural triangle](https://api.openverse.org/v1/images/8363ba46-1e8a-47c1-96c9-831fc4db0834/thumb/); [[Manuscript plan of the Bulfinch Triangle, Boston, MA]](https://api.openverse.org/v1/images/2f4a09e8-6c29-4083-bf21-3e6ad4c6cf30/thumb/); [USDA Soil Texture](https://api.openverse.org/v1/images/74697e7f-ccfd-4297-91da-fee33a24e6c1/thumb/) (13 corpus records)

---

### spacetime diagram

**Tier:** specialist · **Data shape:** states & dynamics, physical structure / layout · **Task:** explain a mechanism
**Also called:** penrose diagram

**Encodes.** Events in relativity as points with space on x and time on y (in units where light travels at 45 degrees), with world lines of objects and light cones; Penrose diagrams compress infinite spacetime into a finite picture.

**Use when.** A physics student is learning special relativity (simultaneity, time dilation, the twin paradox) or the causal structure of black holes. A better route than equations for many learners: paradoxes resolve visually when two observers' axes are drawn together.

**Avoid when.** The audience needs ordinary position against time in Newtonian mechanics (use a line chart). Euclidean intuition misleads here; lengths on the page are not proper times, so label proper time along world lines.

**Visual grammar.** Time vertical, space horizontal; 45-degree light lines; world lines; light cones at key events; boosted axes for another observer. Keep units where light is exactly 45 degrees and show the second observer's axes in a distinct colour.

**Interactions.** A velocity slider that tilts another observer's axes so simultaneity changes; drag events to see causal relations.

**Build notes.** SVG with Lorentz transforms in JS; a few lines of math.

**Neighbors.** phase portrait: trajectories in a state space · line chart: position against time · timeline [time-sequence]: ordered events without space

**Corpus examples.** [Spacetime Diagram of Two Photons and a Slower than Light Object](https://api.openverse.org/v1/images/0451e746-4f41-44e0-aecb-669881f53946/thumb/); [Animated Spacetime Diagram - Length Contraction](https://api.openverse.org/v1/images/c5cb126f-1ee0-461b-a36b-b3833525ebc2/thumb/); [Doppler spacetime diagram for sound](https://api.openverse.org/v1/images/d0dbcbdd-3c05-4ea3-ba2c-ead566971383/thumb/) (67 corpus records)

---

### step chart

**Tier:** specialist · **Data shape:** change over time · **Task:** see trend, read off a value

**Encodes.** A value that stays constant between changes and then jumps, drawn as horizontal runs joined by vertical risers. It is honest about discrete updates where a sloped line would imply gradual change.

**Use when.** A student is showing something that changes in discrete steps: interest rates, tax brackets, a cumulative count of events, the number of people in a room, cumulative distribution functions, survival estimates.

**Avoid when.** The quantity really changes smoothly (use a line chart); the student cares about individual events more than the running level (use a timeline or bar chart).

**Visual grammar.** Horizontal segments at each value; vertical risers at change points; a clear choice of whether the step happens before or after each point; units on the y axis.

**Interactions.** Hover to show the value and the interval it held; mark the events that caused each step; a toggle between step and line to discuss why step is correct.

**Build notes.** Data is {x, y} sorted by x. Vega-Lite interpolate 'step-after', Plotly line_shape='hv', or d3.curveStepAfter.

**Neighbors.** line chart: continuous change · kaplan-meier survival curve: a step chart of survival probability · burndown chart: remaining work, often stepped

**Corpus examples.** [Tony Hayward: Another Big CEO Payout](https://api.openverse.org/v1/images/9e64ca11-00fb-469e-a60c-999a7d7a4301/thumb/); [Feedback Loops in Game Design](https://api.openverse.org/v1/images/e179a0ff-4a71-4f74-9658-f76c9bc42cdd/thumb/); [Relative Ratios of Camera Resolutions to Common Media Sizes](https://api.openverse.org/v1/images/4cb2df01-9ec0-4843-bc0f-aa51a2e0f66c/thumb/) (10 corpus records)

---

### volcano plot

**Tier:** specialist · **Data shape:** correlation / multivariate · **Task:** identify / classify

**Encodes.** Each gene, protein or test as a point by effect size (log fold change) on x and significance (-log10 p) on y. The most interesting hits sit high and far from the centre, forming a volcano shape.

**Use when.** A biology student is interpreting differential expression results (RNA-seq, proteomics) or any screen with many simultaneous tests.

**Avoid when.** There are only a few comparisons; effect size or significance alone is enough.

**Visual grammar.** Fold change on x centred at 0; -log10 p on y; threshold lines for both; up and down hits coloured differently; top hits labelled.

**Interactions.** Adjust the fold-change and p thresholds with sliders and count the hits; hover for gene names; click to show a gene's expression in a linked box plot.

**Build notes.** Data is {gene, log2fc, p}. Plotly scatter or Vega-Lite with computed -log10(p); EnhancedVolcano in R.

**Neighbors.** manhattan plot: significance ordered by genome position · scatterplot: the general form · heatmap [grids-tables]: expression across samples

**Data forms.** Volcano plot, a specialist form `scripts/pathfind.py` picks by column names (`references/choosing/specialists.md`)

**Corpus examples.** [Volcano Types Diagram](https://api.openverse.org/v1/images/b3a85a5a-ac1f-4c94-a940-20de1c3229ba/thumb/); [World map of Flickr and Twitter locations](https://api.openverse.org/v1/images/4357abff-881e-4d6f-b491-0cf42b39c53c/thumb/); [Farm Plot](https://api.openverse.org/v1/images/f0341637-eeef-42d5-854f-e7cecc4fb2b5/thumb/) (6 corpus records)

---
