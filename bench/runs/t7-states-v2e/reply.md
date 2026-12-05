**Unemployment rose in 30 states and D.C. from 2019 to 2024, and by a point or more in seven of them** — `out/index.html`

**Check the data before you publish.** Several values in `states.csv` don't match the official state figures as I remember them. For example, the file has Alaska at 3.0% in 2019, which I recall as about 6%, and Mississippi at 3.1%, which I recall as about 5.5%. I had no internet access to check, so please compare the file against the BLS state figures. If the numbers change, the headline and the band counts will change too.

The graphic ranks every state by how much its rate changed. A hollow dot marks 2019 and a solid dot marks 2024; orange means it rose and blue means it fell. The change is printed at the end of each row.
- **Find your state:** the search box stays pinned to the top of the screen as readers scroll. Typing "Ohio", "OH" or "dc" jumps to that row and opens a short card: both rates, its rank, how it compares with all states combined, its labor force and roughly how many people are unemployed. A partial name like "new" shows tappable matches.
- **Other controls:** a **Map** button switches to a tile map coloured by change. You can also reorder the list (by change, by 2024 rate, or A–Z) and show the rates on every row. A full table is at the bottom.
- **On phones:** it's built for phone width, not shrunk. It's long (51 rows), which is why the search stays visible.

**Also in the data:**
- Most states moved little: 33 of 51 changed by half a point or less. The biggest drop was 0.8 points, in Arkansas.
- Combined, the rate went from 3.6% to 4.0%. That 0.4-point rise is twice the typical state's 0.2, because big states rose: California by 0.9 and Texas by 0.6. This is labelled on the "All states" row.
- No region stands out. In every census region the typical state moved 0.1 to 0.4 points, and the biggest rises are spread around the country. So region appears only in each state's card.

**Assumptions and caveats, all stated in the notes under the chart:**
- "All states" weights each state by its 2024 labor force for both years, because the file has no 2019 labor force.
- The unemployed counts are the 2024 rate times the 2024 labor force, rounded.
- With only two years, the 2020 pandemic spike between them isn't shown.
- Changes of a tenth or two of a point may just be survey noise.
- The source line reads "Data: states.csv". Replace it with the original source.

**Checked:**
- An automated check clicked through every control at desktop (1280 px) and phone (390 px) widths, in light and dark mode: no failures.
- I tested search, the match buttons, map taps and the pinned search bar on a simulated phone. Two bugs turned up and are fixed: tapping a match or a map square straight after typing did nothing.
- The headline numbers, the combined rate and Nevada's card figures match a separate recalculation from the CSV.
- Not tested: a real iPhone or Android device. In particular, I haven't seen how their own keyboard suggestion lists look.
