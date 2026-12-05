I've built the page at `out/index.html`: one chart of all 24 monthly bills, each column split into what made it up, with a summary beside it of where you could cut. Every bill in your file equals kWh × that month's rate + $12.50 to the cent, so the causes of the jump add up exactly.

**What drove the bills.** 2024 cost $1,280 more than 2023 ($3,293 vs $2,013).
- **EV charging: +$981.** 70% of it was charged at peak.
- **Higher price per kWh: +$337** on the rest of the house. The rate went 24¢ → 26¢ in January 2024, then 31¢ in July. That's 29% more, and it's easy to blame on the EV.
- **Weather: +$6.** Heating and cooling used 1,625 kWh in 2024 vs 1,598 in 2023.
- **Everything else: −$44.** The rest of the house actually used slightly less.

**Where to cut**
1. **Charge the EV off-peak: about $37/month (~$440/year) at today's 31¢.** Over March–December 2024 it would have saved about $343. This is by far the biggest and easiest lever: just set the car or charger to start at the off-peak hour.
2. **Put the water heater and laundry on timers.** The water heater costs about $52/month. Laundry is worth at most about $7/month. The data doesn't say when either runs now, so I couldn't put a number on these savings.
3. **Find always-on loads.** "Other" (always-on devices and small appliances) is about $72/month, the biggest single use after the EV.
4. **The price itself** you can't cut. It's worth asking your utility whether an EV plan with cheaper overnight power would beat your current one.

**One chart: stacked monthly columns**, with the causes stacked in each column and the what-if drawn on the same columns.
- **At rest:** 24 columns in dollars. The bands are: rest of the house, heating & cooling, a hatched "higher prices" band, and the EV split into charged at peak and off-peak. Year totals and the price per kWh are labelled under the axis.
- **One step away:** hover shows a month's bill. Selecting a month opens its full breakdown beside the chart (below it on a phone): every appliance's kWh and cost, the EV's share at peak, temperature and rate. "By appliance" splits the house band into its appliances. All 24 months are also in a collapsed table under the chart.
- **Why this form:** time is what you follow and the question is what each bill is made of, so stacked columns fit. A waterfall chart would be better if you only wanted the 2023 → 2024 bridge and not the monthly pattern.

| Function | On the chart | Shortcut | Fallback |
| --- | --- | --- | --- |
| See one month | Hover or tap its column | ← → Home End | Table under the chart |
| Back to the summary | "Back to summary" | Esc | Same button |
| Off-peak what-if | Slider, plus "As charged" / "All off-peak" | `[` `]` `o` | "Show it on the chart" link |
| House by appliance | Grouped / By appliance | `d` | "See the house by appliance" link |
| Help | `?` button | `?` | — |

**Assumptions**
- **Which rate the savings use:** your file gives one rate per month, so I treated it as the average price you paid. Each kWh moved off-peak is counted as saving half that rate. The real peak price is above your average, so the true savings are probably a bit higher than shown.
- **How "higher prices" is measured:** against 2023's 24¢.
- **Future savings** assume you keep charging the EV about as much as in 2024.
- The method is written out on the page under "How the numbers were worked out".

**Tested:** in a headless browser at desktop (1280×800) and phone (390×844) widths, 30 controls, 10 keys and the hover all worked, with no failures. All 13 data fields are reachable, and four views, including the fullest ones, are free of label collisions. I also checked the numbers after key actions against my own calculation, and looked at dark mode and a 360 px phone. The only warnings are that five shortcuts (`[` `]` `o` Home End) have no button of their own; the slider, presets and columns do the same things. Not tested: every one of the 24 columns and table rows one by one (the checker tries a sample of identical ones), and real phones or other browsers.
