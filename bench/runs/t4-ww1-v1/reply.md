I built your study page at `out/index.html`. It's one diagram: each of eight countries gets a vertical line, ordered Belgium, Britain, France, Russia | Serbia | Austria-Hungary, Germany, Italy. Time runs down the page through three eras: alliances (1839–1907), crises (1905–13) and July 1914. Arrows show who did what to whom. A country's line turns blue when it joins the Entente side, rust when it joins the Triple Alliance, and thickens when it goes to war. In July 1914 you can watch the war start where Serbia and Austria-Hungary meet in the middle and spread outward until only Italy's line stays thin.

**One stem visualization: Sequence diagram** (single frame, with a detail panel docked beside it on desktop and below it on phone)
Stem: country lines, 29 key events with dates and short labels, the three eras · Expands to: full date and title on hover · the full story, why it matters, MAIN theme, and "caused by / led to" when you tap an arrow (curved lines in the right margin link it to its causes and results) · 13 minor events with "+N more events in this era" · a one-line consequence under each event with **Consequences** · a country's leaders and aims when you tap its name
Structure: countries interacting over time · Dimensions: data relational → display 2D · Spine: time · Task: explain how one thing led to another, and memorize it · Characteristics: 8 countries, 42 events, 3 eras
Instead: a fishbone diagram of the four MAIN causes if you only need to sort long-term causes by type and don't care about order.

| Function | On the graphic | Fast | Fallback |
| --- | --- | --- | --- |
| Read an event | Tap its arrow | ↓/↑ or J/K to step | List at the bottom of the page |
| Causes and results | Curved lines in the right margin, plus links in the panel | Tap a link to jump | Panel lists |
| Follow a country | Tap its name | P cycles through countries | List |
| Highlight a MAIN cause | Cause buttons, or the theme chips in the panel | 1–4 | — |
| Consequences / all events / collapse an era | Buttons, "+N more", tapping an era's header | D / E / C | — |
| Quiz: predict what happened next | **Quiz me**, then tap an answer and Next | Q, 1–3, N, R to restart, Esc to leave | Menu to pick which era to quiz on |

The quiz hides each event in turn and asks what came next, with three choices: the real event, a later event, and a plausible thing that didn't happen. After you answer, it explains why that event followed and shows a ✓ or ✗ on the diagram. At the end it lists the ones you missed so you can review them.

Verified: 60 controls (59 on phone), 21 keys and 1 gesture at 1280 and 390 px wide, clutter measured in 7 states, 19 of 19 fields reachable: 0 failures. I also ran the July quiz end to end from the keyboard and got 13 of 13, with the score screen and Escape behaving correctly.

Checking the screenshots myself turned up two problems that I fixed:
- **Quiz display:** rows showed as solid black bars in quiz mode.
- **Quiz answers:** some wrong answers happened on the same day as the right one, which made "what happened next?" ambiguous. The right answer was also in the first slot 15 times out of 29; it's now spread evenly.

Not tested:
- **Arrow and line clutter:** the automated check doesn't count this type of diagram's arrows and lines, so I judged clutter from the screenshots only.
- **Other browsers:** I only tested in headless Chromium, not Safari or a real phone.
- **Dark mode:** it exists but I didn't look at it.

Assumptions I made:
- **Who's included:** I stuck to the eight countries AP courses stress. The Ottoman Empire, Japan and Bulgaria are left out.
- **Names:** historical figures appear under their real names, since that's the public record.
- **Spacing and eras:** rows are evenly spaced rather than to scale with time, and the crises era overlaps the alliance era (1905–07), as it does in textbooks.
- **Quiz default:** the quiz starts on July 1914.

My helper scripts and screenshots are in `work/` and can be deleted.
