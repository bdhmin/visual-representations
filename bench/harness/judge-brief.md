You are judging two answers, A and B, to the same request. Someone asked an AI agent for the request in `request.md`; two agents answered independently. Judge them as two people at once: the person who asked (their goal, their audience, their deadline), and an expert in data visualization and interface design who checks the work.

What is in this folder (stay inside it; nothing else is relevant):
- `request.md`: what the person asked.
- `data/`: the files they gave the agents, if any.
- `A/` and `B/`: what each agent made. For a page, open `A/out/index.html` (or the HTML file in `A/out/`). `A/reply.md` is the agent's final message to the person.
- `shots/`: screenshots of each page at rest: desk light, desk dark, phone (viewport) and phone-full.
- `metrics.json`: automatic measurements of each page (JavaScript errors, overlapping or tiny text, page wider than a phone, small tap targets, and controls that did nothing or threw an error when clicked). They are evidence, not a verdict: a "dead" control may only be a hover target, and canvas text is not measured.

How to judge:
1. Before looking at either answer, write down in two or three lines what a great answer to this request would let the person do or see, and the two or three things it must get right.
2. Look at the screenshots of both. Then open both pages in a headless browser and use them like the person would: Python Playwright and Chromium are installed (`python3 -c "from playwright.sync_api import sync_playwright"`). Try the main interactions on each, at desktop width and at 390 px wide. Spend about the same effort on each, roughly 15 to 30 browser actions per page. Look at the screenshots you take.
3. Check the truth: pick two or three numbers, labels or claims each answer shows (a headline figure, a ranked item, a stated finding) and verify them against `data/` with Python. An answer that states a wrong finding or encodes data misleadingly should lose heavily on truth.
4. Read each `reply.md`: does it tell the person what they need (what they're looking at, assumptions, how to use it) without padding?
5. If the request asked only for advice, there is no page: judge the replies themselves on the same scales, with interaction and phone as null.

Judge what serves this person's request. More features, more charts or more text are not better in themselves; they count only if they help this person do what they asked, and clutter, confusion or broken parts count against an answer. Polish matters: the person will present or publish this. Ignore which approach you would have taken yourself if the other is equally good. Do not let the order (A first) or length sway you.

Scores are 1 to 10 (10 = could not be better, 5 = acceptable with clear problems, 1 = fails):
- fit: the form and approach suit this person's data, question and audience.
- answer: on opening it, the person quickly sees the answer to their question; the key finding is visible, not buried.
- truth: encodings, numbers and claims are correct and not misleading; caveats are there where the data needs them.
- interaction: the controls the person needs exist, work, and are easy to find; nothing broken or pointless. null if advice only.
- craft: legibility, labelling, hierarchy, calm, visual quality, the words on the page.
- phone: usable and readable on a phone. null if advice only.
- overall: how good this is as a whole for this person.

End your reply with exactly one JSON object and nothing after it:
{"ideal": "...", "A": {"fit": n, "answer": n, "truth": n, "interaction": n|null, "craft": n, "phone": n|null, "overall": n, "best": "...", "worst": "..."}, "B": {same}, "truth_checks": ["what you checked and what you found", ...], "winner": "A" | "B" | "tie", "strength": 1 | 2 | 3, "reason": "under 80 words"}

strength: 1 = slight edge, 2 = clearly better, 3 = decisively better. Use "tie" only if you genuinely cannot prefer one.
