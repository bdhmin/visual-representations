#!/usr/bin/env python3
"""Neutral measurements of a bench run's page, the same for every condition.

    python3 bench/harness/measure.py bench/runs-local/<run> [...]

Writes <run>/measure.json and <run>/shots/{desk-light,desk-dark,phone,phone-full}.png.
Measures at 1280x800 and 390x844: JavaScript errors, failed or outside requests,
a page wider than the screen, tiny text, overlapping text, small tap targets on the
phone, and (with the skill's verify_ui.py run as a plain clicker) dead, broken or
blocked controls. The published measurements used the checker from skill v1 for every run. Skill-specific checks (one chart, field map) are left out.
"""
import json, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
CHECKER = HERE.parent.parent / "skills" / "visual-representations" / "scripts" / "verify_ui.py"
NEUTRAL_KINDS = {"DEAD", "ERROR", "BLOCKED", "NEVER ENABLED", "OVERFLOW", "WIDE", "OFFSCREEN"}

PROBE = r"""
() => {
  const vis = el => { const s = getComputedStyle(el); if (s.display==='none'||s.visibility==='hidden'||+s.opacity===0) return false;
    const r = el.getBoundingClientRect(); return r.width>0 && r.height>0; };
  const texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || seen.has(el) || ['SCRIPT','STYLE','TITLE','OPTION'].includes(el.tagName)) continue;
    if (el.closest('[hidden],[aria-hidden="true"],details:not([open]) > :not(summary)')) continue;
    if (!vis(el)) continue; seen.add(el);
    const range = document.createRange(); range.selectNodeContents(n);
    const rects = [...range.getClientRects()].filter(r => r.width > 1 && r.height > 1);
    if (!rects.length) continue;
    const isSvg = el instanceof SVGElement;
    const size = isSvg ? Math.min(...rects.map(r => r.height)) * 0.75 : parseFloat(getComputedStyle(el).fontSize);
    texts.push({el, rects, size, text: n.textContent.trim().slice(0, 40)});
  }
  const tiny = texts.filter(t => t.size < 10.5).map(t => t.text);
  let overlaps = 0; const examples = [];
  const flat = texts.slice(0, 700).flatMap((t, i) => t.rects.map(r => ({i, r, text: t.text})));
  for (let a = 0; a < flat.length; a++) for (let b = a + 1; b < flat.length; b++) {
    const A = flat[a], B = flat[b]; if (A.i === B.i) continue;
    const ex = texts[A.i].el, bx = texts[B.i].el; if (ex.contains(bx) || bx.contains(ex)) continue;
    const w = Math.min(A.r.right, B.r.right) - Math.max(A.r.left, B.r.left), h = Math.min(A.r.bottom, B.r.bottom) - Math.max(A.r.top, B.r.top);
    if (w <= 0 || h <= 0) continue;
    const small = Math.min(A.r.width * A.r.height, B.r.width * B.r.height);
    if (w * h > 0.25 * small) { overlaps++; if (examples.length < 6) examples.push(A.text + ' / ' + B.text); }
  }
  const ctl = [...document.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],[role=tab],[role=switch],[data-action]')].filter(vis);
  const smallTargets = ctl.filter(el => { const r = el.getBoundingClientRect(); return r.width < 24 || r.height < 24; }).length;
  const se = document.scrollingElement;
  return {texts: texts.length, tiny: tiny.length, tiny_examples: tiny.slice(0, 6), overlaps, overlap_examples: examples,
          controls: ctl.length, small_targets: smallTargets, overflow_px: Math.max(0, se.scrollWidth - innerWidth),
          page_height: se.scrollHeight, svg: document.querySelectorAll('svg').length, canvas: document.querySelectorAll('canvas').length,
          title: document.title, h1: (document.querySelector('h1')||{}).textContent || ''};
}
"""


def find_page(run):
    out = run / "out"
    if (out / "index.html").is_file():
        return out / "index.html"
    pages = sorted(out.rglob("*.html")) if out.is_dir() else []
    return pages[0] if pages else None


def probe(browser, page_path, shots, width, height, scheme, shot_name, full_name=None):
    ctx = browser.new_context(viewport={"width": width, "height": height}, color_scheme=scheme,
                              device_scale_factor=1, is_mobile=width < 500, has_touch=width < 500)
    tab = ctx.new_page()
    errors, failed, outside = [], [], set()
    tab.on("pageerror", lambda e: errors.append(str(e)[:200]))
    tab.on("console", lambda m: m.type == "error" and errors.append("console: " + m.text[:200]))
    tab.on("requestfailed", lambda r: failed.append(r.url[:120]))
    tab.on("request", lambda r: (not r.url.startswith(("file:", "data:", "blob:", "about:"))) and outside.add(r.url.split("/")[2]))
    tab.goto(page_path.as_uri(), wait_until="load", timeout=30000)
    tab.wait_for_timeout(1200)
    m = tab.evaluate(PROBE)
    tab.screenshot(path=str(shots / f"{shot_name}.png"))
    if full_name:
        tab.screenshot(path=str(shots / f"{full_name}.png"), full_page=True, clip={"x": 0, "y": 0, "width": width, "height": min(m["page_height"], 4000)})
    ctx.close()
    m.update(errors=errors[:10], failed_requests=failed[:10], outside_hosts=sorted(outside))
    return m


def checker(page):
    try:
        p = subprocess.run([sys.executable, str(CHECKER), str(page), "--json", "--viewports", "1280x800,390x844"],
                           capture_output=True, text=True, timeout=900)
        d = json.loads(p.stdout)
    except Exception as e:
        return {"error": str(e)[:200]}
    out = {}
    for vp, items in d.get("viewports", {}).items():
        fails = [i for i in items if i.get("status") == "FAIL" and i.get("kind") in NEUTRAL_KINDS]
        out[vp] = {"checked": sum(1 for i in items if i.get("status") in ("PASS", "FAIL", "WARN") and i.get("selector")),
                   "fails": len(fails), "fail_kinds": sorted({i["kind"] for i in fails}),
                   "examples": [f"{i['kind']}: {i.get('label','')[:40]} ({i.get('detail','')[:80]})" for i in fails[:6]]}
    return out


def measure(run):
    run = pathlib.Path(run).resolve()
    page = find_page(run)
    res = {"run": run.name, "page": str(page.relative_to(run)) if page else None}
    r = json.loads((run / "result.json").read_text()) if (run / "result.json").is_file() else {}
    res.update(cost_usd=r.get("total_cost_usd"), minutes=round((r.get("duration_ms") or 0) / 60000, 1), turns=r.get("num_turns"),
               finished=r.get("subtype"))
    if page:
        shots = run / "shots"; shots.mkdir(exist_ok=True)
        res["files"] = sorted(str(p.relative_to(run / "out")) for p in (run / "out").rglob("*") if p.is_file())
        res["page_kb"] = round(page.stat().st_size / 1024, 1)
        with sync_playwright() as p:
            b = p.chromium.launch()
            res["desk"] = probe(b, page, shots, 1280, 800, "light", "desk-light")
            res["desk_dark"] = {k: v for k, v in probe(b, page, shots, 1280, 800, "dark", "desk-dark").items() if k in ("errors", "overlaps", "tiny")}
            res["phone"] = probe(b, page, shots, 390, 844, "light", "phone", "phone-full")
            b.close()
        res["controls"] = checker(page)
    (run / "measure.json").write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    for a in sys.argv[1:]:
        r = measure(a)
        d, ph = r.get("desk", {}), r.get("phone", {})
        c = r.get("controls", {})
        print(f"{r['run']:22} page={r['page']} errors={len(d.get('errors', []))} overlaps={d.get('overlaps')}/{ph.get('overlaps')} "
              f"tiny={d.get('tiny')}/{ph.get('tiny')} overflow={ph.get('overflow_px')} smallTargets={ph.get('small_targets')} "
              f"ctlFails={[v.get('fails') for v in c.values()] if isinstance(c, dict) else c} outside={d.get('outside_hosts')}")
