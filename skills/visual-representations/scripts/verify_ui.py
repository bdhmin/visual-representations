#!/usr/bin/env python3
"""Click every control of an HTML visualization in a real browser and report what does not work.

Usage:
  python verify_ui.py page.html                 # desktop and phone widths
  python verify_ui.py page.html --json          # machine-readable report
  python verify_ui.py page.html --all           # test every repeated mark, not a sample of each kind
  python verify_ui.py page.html --viewports 1280x800
  python verify_ui.py page.html --shots out/    # save a screenshot of every state the clutter check measures

For each control it reloads the page, reaches the control (replaying the clicks that reveal it),
performs a real mouse click or fills the field, and compares the page before and after.

FAIL  dead control (nothing changed), click blocked or off-screen, JavaScript error,
      control that is never enabled, action with no control, key or gesture with no effect,
      page wider than the phone viewport, text under 10.5px on a phone, text under 3:1 contrast
      against what is behind it (checked in the light and the dark scheme).
      more than one chart on screen at once (a dashboard) in any measured state,
      clutter in the resting view or any declared stress state: lines through marks, too many crossings,
      more lines than marks, overlapping labels.
      a field in the declared field map that its interaction never shows (hidden data).
WARN  page loads anything from the network, text under 10.5px on a desktop,
      no field map or no stress states declared, hit area under 24 px, field with no visible effect, keys not checked (no contract).

Pages that follow references/interaction/ui-contract.md are checked more strictly: state() must change, every
action must be reachable, and declared keys and gestures are exercised.

Needs: pip install playwright && playwright install chromium. Exit code 1 on any FAIL, 2 if no browser.
"""
import argparse, json, os, re, sys, tempfile
from urllib.parse import urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Playwright is not installed. Run: pip install playwright && playwright install chromium")
    sys.exit(2)

RESET = (':root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
         'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}')

# Runs in the page: finds visible controls, describes each so it can be found again after a reload.
DISCOVER = r"""
() => {
  const NATIVE = 'button,a[href],input,select,textarea,summary,[role=button],[role=tab],[role=switch],[role=option],[data-action],[onclick]';
  const POINTERS = new Set(['pointer','grab','crosshair','cell','move','zoom-in','zoom-out']);
  const vis = el => { if (el.closest('[hidden],[aria-hidden="true"]')) return false;
    const fold = el.closest('details:not([open])'); if (fold && !el.closest('summary')) return false;
    const dlg = el.closest('dialog'); if (dlg && !dlg.open) return false;
    const openDlg = document.querySelector('dialog[open]'); if (openDlg && !openDlg.contains(el) && openDlg.matches(':modal')) return false;
    const s = getComputedStyle(el); if (s.display==='none'||s.visibility==='hidden'||+s.opacity===0&&el.tagName!=='INPUT') return false;
    const r = el.getBoundingClientRect(); return r.width>0&&r.height>0; };
  const found = new Set(document.querySelectorAll(NATIVE));
  document.querySelectorAll('body *').forEach(el => {            // delegated handlers: outermost element with a pointer cursor
    const c = getComputedStyle(el).cursor;
    if (POINTERS.has(c) && (!el.parentElement || getComputedStyle(el.parentElement).cursor !== c)) found.add(el);
  });
  const nested = el => { let p = el.parentElement; while (p) { if (found.has(p) && p.tagName!=='BODY') return true; p = p.parentElement; } return false; };
  const out = [], seen = {};
  [...found].forEach(el => {
    if (el.tagName==='BODY'||el.tagName==='HTML'||el.tagName==='LABEL'||el.tagName==='svg'||!vis(el)||nested(el)) return;
    if (el.tagName==='INPUT'&&el.type==='hidden') return;
    const data = [...el.attributes].filter(a=>a.name.startsWith('data-')&&!['data-tip','data-id'].includes(a.name));
    let sel = el.id ? '#'+CSS.escape(el.id) : data.length ? data.map(a=>`[${a.name}="${CSS.escape(a.value)}"]`).join('') : '';
    const tag = el.tagName.toLowerCase();
    const label = (el.getAttribute('aria-label')||el.textContent||el.placeholder||el.value||el.getAttribute('title')||'').trim().replace(/\s+/g,' ').slice(0,50);
    const action = el.dataset.action||el.dataset.change||'';
    const active = el.getAttribute('aria-pressed')==='true'||el.getAttribute('aria-selected')==='true';
    const row = {label, tag, type:el.type||'', disabled:!!el.disabled, href:el.getAttribute('href')||'', effect:el.dataset.effect||'', action, active};
    if (!sel) { const classes = el.getAttribute('class')?'.'+[...el.classList].map(c=>CSS.escape(c)).join('.'):'';
      sel = tag+classes; out.push({sel, index:[...document.querySelectorAll(sel)].indexOf(el), family:sel, ...row}); return; }
    const family = el.id ? sel : tag+'|'+data.map(a=>a.name).join('|')+'|'+action;
    out.push({sel, index:Math.max([...document.querySelectorAll(sel)].indexOf(el),0), family, ...row});
  });
  return out;
}
"""

# A page's meaningful condition. With the contract, its declared state; otherwise the DOM.
SIGNATURE = r"""
(ignore) => {
  const v = window.__viz;
  const open = [...document.querySelectorAll('details,dialog')].map(e=>e.open).join();
  if (v && v.state) { try { return 'state:'+JSON.stringify(v.state())+'\u0002'+open; } catch (e) { return 'state-error:'+e; } }
  const clone = document.body.cloneNode(true);
  clone.querySelectorAll('script,style').forEach(n=>n.remove());
  let html = clone.innerHTML.replace(/\s(style|data-tip)="[^"]*"/g,'');
  const vals = [...document.querySelectorAll('input,textarea,select')].filter(e=>e!==ignore).map(e=>e.type==='checkbox'||e.type==='radio'?e.checked:e.value).join('\u0001');
  return html+'\u0002'+vals+'\u0002'+open;
}
"""

POINT = r"""
(el) => {
  el.scrollIntoView({block:'center',inline:'center',behavior:'instant'});
  const inside = (hit) => hit && (hit===el||el.contains(hit)||hit.contains(el)&&hit.closest('label')===hit);
  const box = el.getBoundingClientRect();
  // A control passes if a person can click some part of it: try each line box and shape, then a grid.
  const rects = [...el.getClientRects(), ...[...el.querySelectorAll('circle,rect,path,text,span,svg')].map(s=>s.getBoundingClientRect())];
  const points = rects.filter(r=>r.width&&r.height).map(r=>[r.left+r.width/2, r.top+r.height/2]);
  for (const fx of [.1,.3,.5,.7,.9]) for (const fy of [.2,.5,.8]) points.push([box.left+box.width*fx, box.top+box.height*fy]);
  for (const [x,y] of points) {
    if (x<0||y<0||x>=innerWidth||y>=innerHeight) continue;
    if (inside(document.elementFromPoint(x,y))) return {x,y,w:box.width,h:box.height}; }
  const x = box.left+box.width/2, y = box.top+box.height/2; const hit = document.elementFromPoint(x,y);
  return {blocked:true, by: hit?(hit.id?'#'+hit.id:hit.tagName.toLowerCase()+(hit.className&&hit.className.baseVal===undefined?'.'+hit.className:'')):'off-screen', w:box.width, h:box.height};
}
"""

# Measures visual clutter in the state on screen: connections, crossings and label collisions.
CLUTTER = r"""
() => {
  const shown = el => { if (el.closest('[hidden],defs,marker,clipPath')) return false; let n = el;
    while (n && n.nodeType===1) { const s = getComputedStyle(n); if (s.display==='none'||s.visibility==='hidden'||+s.opacity<.05) return false; n = n.parentElement; } return true; };
  const painted = c => c && c!=='none' && c!=='transparent' && !/rgba\(.*,\s*0\)$/.test(c);
  const out = {edges:0, marks:0, through:0, crossings:0, overlaps:0, examples:[]};
  document.querySelectorAll('svg').forEach(svg => {
    const R = svg.getBoundingClientRect(); if (!R.width) return;
    const marks = [...svg.querySelectorAll('rect,circle,ellipse')].filter(shown).filter(m => { const s = getComputedStyle(m), r = m.getBoundingClientRect();
      return painted(s.fill) && r.width>=8 && r.height>=8 && r.width<R.width*.6 && r.height<R.height*.6; }).map(m => m.getBoundingClientRect());
    const boxes = marks.filter(m => m.width>=20 && m.height>=14);
    const edges = [...svg.querySelectorAll('path,line,polyline')].filter(shown).filter(e => { const s = getComputedStyle(e); return !painted(s.fill) && painted(s.stroke) && e.getTotalLength && e.getTotalLength()>=24; }).slice(0,160)
      .map(e => { const m = e.getScreenCTM(), L = e.getTotalLength(), n = Math.min(120, Math.max(4, Math.ceil(L/8))), pts = [];
        for (let i=0;i<=n;i++) { const p = e.getPointAtLength(L*i/n); pts.push([p.x*m.a+p.y*m.c+m.e, p.x*m.b+p.y*m.d+m.f]); } return pts; });
    const inBox = (p,b,pad) => p[0]>b.left-pad&&p[0]<b.right+pad&&p[1]>b.top-pad&&p[1]<b.bottom+pad;
    // Connectors end at a box. Lines that do not are data (a trend, a contour): they may cross, that is what they show.
    const connectors = all => all.filter(pts => boxes.some(b => inBox(pts[0],b,8)||inBox(pts[pts.length-1],b,8)));
    edges.splice(0, edges.length, ...connectors(edges));
    out.edges += edges.length; out.marks += boxes.length;
    edges.forEach(pts => { const ends = boxes.filter(b => inBox(pts[0],b,8)||inBox(pts[pts.length-1],b,8));
      if (boxes.some(b => !ends.includes(b) && pts.some(p => inBox(p,b,-2)))) out.through++; });
    const near = (p,q) => Math.hypot(p[0]-q[0],p[1]-q[1])<14;
    const cross = (a,b,c,d) => { const f=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); return f(a,b,c)*f(a,b,d)<0 && f(c,d,a)*f(c,d,b)<0; };
    const bb = pts => { const xs=pts.map(p=>p[0]), ys=pts.map(p=>p[1]); return [Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]; };
    const bbs = edges.map(bb);
    for (let i=0;i<edges.length;i++) for (let j=i+1;j<edges.length;j++) { const A=bbs[i],B=bbs[j]; if (A[2]<B[0]||B[2]<A[0]||A[3]<B[1]||B[3]<A[1]) continue;
      const P=edges[i],Q=edges[j]; const ends=[P[0],P[P.length-1],Q[0],Q[Q.length-1]]; let hit=false;
      for (let a=0;a<P.length-1&&!hit;a++) for (let b=0;b<Q.length-1;b++) if (cross(P[a],P[a+1],Q[b],Q[b+1]) && !ends.some(e=>near(e,P[a]))) { hit=true; break; }
      if (hit) out.crossings++; }
    const texts = [...svg.querySelectorAll('text')].filter(shown).filter(t=>t.textContent.trim()).map(t=>({t,r:t.getBoundingClientRect()}));
    const area = (a,b) => Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left))*Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));
    for (let i=0;i<texts.length;i++) { const A=texts[i];
      for (let j=i+1;j<texts.length;j++) { const B=texts[j]; if (area(A.r,B.r)>.15*Math.min(A.r.width*A.r.height,B.r.width*B.r.height)) { out.overlaps++; if (out.examples.length<4) out.examples.push(A.t.textContent.trim().slice(0,30)+' / '+B.t.textContent.trim().slice(0,30)); } }
      marks.filter(m=>m.width<40&&m.height<40).forEach(m => { const inner=A.r.left>=m.left&&A.r.right<=m.right; if (!inner&&area(A.r,m)>12) { out.overlaps++; if (out.examples.length<4) out.examples.push(A.t.textContent.trim().slice(0,30)+' runs into a mark'); } }); }
  });
  return out;
}
"""

# Measures what a reader sees: text too small to read and text too faint against what is behind it.
LOOK = r"""
() => {
  const rgba = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);
    return {r:v[0], g:v[1], b:v[2], a: v.length > 3 ? v[3] : 1}; };
  const lum = c => { const f = x => { x /= 255; return x <= .03928 ? x/12.92 : Math.pow((x+.055)/1.055, 2.4); }; return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b); };
  const ratio = (a, b) => { const A = lum(a), B = lum(b); return (Math.max(A,B)+.05)/(Math.min(A,B)+.05); };
  const over = (top, under) => ({r: top.r*top.a+under.r*(1-top.a), g: top.g*top.a+under.g*(1-top.a), b: top.b*top.a+under.b*(1-top.a), a: 1});
  const shown = el => { if (el.closest('[hidden],defs,title,desc,details:not([open]) > :not(summary)')) return false; let n = el;
    while (n && n.nodeType === 1) { const s = getComputedStyle(n); if (s.display==='none'||s.visibility==='hidden'||+s.opacity<.05) return false; n = n.parentElement; } return true; };
  // What is painted behind a point: the first element under it (below the text) with a fill or background.
  const behind = (el, x, y) => { const stack = document.elementsFromPoint(x, y); let base = {r:255,g:255,b:255,a:1}, layers = [];
    const svgText = el instanceof SVGElement;
    for (const e of stack) { if (svgText ? (e === el || el.contains(e) || e instanceof SVGTextElement || e.tagName === 'tspan') : (e !== el && el.contains(e))) continue;
      const s = getComputedStyle(e); let c = null;
      if (e instanceof SVGElement && !(e instanceof SVGSVGElement)) { if (['rect','circle','path','polygon','ellipse'].includes(e.tagName)) { c = rgba(s.fill); if (c) c.a *= (+s.fillOpacity||1) * (+s.opacity||1); } }
      else c = rgba(s.backgroundColor);
      if (c && c.a > 0) { layers.push(c); if (c.a >= .99) break; } }
    let col = layers.length && layers[layers.length-1].a >= .99 ? layers.pop() : rgba(getComputedStyle(document.documentElement).backgroundColor) || base;
    if (col.a < .99) col = over(col, rgba(getComputedStyle(document.body).backgroundColor) || base);
    if (col.a < .99) col = over(col, base);
    while (layers.length) col = over(layers.pop(), col);
    return col; };
  const out = {tiny: 0, tinyEx: [], faint: 0, faintEx: [], texts: 0};
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const seen = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode, el = n.parentElement; if (!el || seen.has(el) || !n.textContent.trim()) continue;
    if (['SCRIPT','STYLE','OPTION','NOSCRIPT'].includes(el.tagName) || !shown(el) || el.closest(':disabled,[aria-disabled="true"]')) continue; seen.add(el);
    const rg = document.createRange(); rg.selectNodeContents(n); const r = [...rg.getClientRects()].find(q => q.width > 1 && q.height > 1);
    if (!r || r.bottom < 0 || r.right < 0 || r.top > innerHeight*3) continue; out.texts++;
    const s = getComputedStyle(el), svg = el instanceof SVGElement, label = n.textContent.trim().slice(0, 30);
    const px = svg ? r.height * .78 : parseFloat(s.fontSize) * (r.height / Math.max(1, parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.2) > .9 ? 1 : r.height / (parseFloat(s.fontSize)*1.2));
    if (px < 10.5) { out.tiny++; if (out.tinyEx.length < 4) out.tinyEx.push(`${label} (${px.toFixed(1)}px)`); }
    const fg = rgba(svg ? s.fill : s.color); if (!fg) continue; fg.a *= (svg ? (+s.fillOpacity||1) : 1) * (+s.opacity||1);
    const cx = Math.min(innerWidth-1, Math.max(0, r.left + r.width/2)), cy = r.top + r.height/2;
    if (cy < 0 || cy >= innerHeight) continue;
    const bg = behind(el, cx, cy), shownFg = fg.a < 1 ? over(fg, bg) : fg, c = ratio(shownFg, bg);
    const big = px >= 18 || px >= 14 && +s.fontWeight >= 700;
    if (c < (big ? 2.5 : 3.0)) { out.faint++; if (out.faintEx.length < 4) out.faintEx.push(`${label} (${c.toFixed(1)}:1)`); }
  }
  return out;
}
"""

# Counts charts on screen. Small multiples inside [data-facets] count as one.
PANELS = r"""
() => {
  // Only charts on screen together count: a story of sections, one chart each, is not a dashboard.
  const big = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    const seen = Math.min(r.bottom, innerHeight) - Math.max(r.top, 0);
    return r.width >= 240 && r.height >= 140 && seen >= Math.min(140, r.height * .5) && s.display !== 'none' && s.visibility !== 'hidden' && !el.closest('[hidden],details:not([open]),dialog:not([open])'); };
  const charts = [...document.querySelectorAll('svg,canvas')].filter(big).filter(el => !el.parentElement.closest('svg'));
  const groups = new Set(charts.map(el => el.closest('[data-facets]') || el));
  return {charts: groups.size, linked: !!(window.__viz && window.__viz.linked)};
}
"""

CONTRACT = r"""
() => { const v = window.__viz; if (!v) return null;
  const a = v.actions||{}; return {actions:Object.fromEntries(Object.entries(a).map(([k,x])=>[k,{keys:x.keys||[],also:!!x.alsoOnControl,setup:x.setup||[],effect:x.effect||'',arg:x.arg===undefined?null:x.arg,label:x.label||''}])),
    gestures:(v.gestures||[]).map(g=>({name:g.name,setup:g.setup||[],steps:g.steps,effect:g.effect||''})),
    stress:(v.stress||[]).map(g=>({name:g.name,setup:g.setup||[]})),
    reveal:(v.reveal||[]).map(r=>({field:r.field,at:r.at||'rest',setup:r.setup||[],expect:String(r.expect||'')}))}; }
"""


class Tester:
    def __init__(self, browser, url, viewport, sample, log):
        self.ctx = browser.new_context(viewport={"width": viewport[0], "height": viewport[1]})
        # A fixed random seed, so quizzes and shuffles repeat identically on every reload.
        self.ctx.add_init_script("(()=>{let s=12345;Math.random=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}})()")
        self.page = self.ctx.new_page()
        self.url, self.sample, self.vp = url, sample, viewport
        self.errors = []
        self.results = []
        self.outside = set()
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.page.on("console", lambda m: self.errors.append(m.text) if m.type == "error" and "ERR_" not in m.text and "Failed to load resource" not in m.text else None)
        self.page.on("dialog", lambda d: (self.errors.append(f"native {d.type}() dialog was used"), d.dismiss()))
        self.ctx.route("**/*", self._route)

    def _route(self, route):
        host = urlparse(route.request.url).netloc
        if host and not route.request.url.startswith(("data:", "blob:")):
            self.outside.add(host)
        if route.request.url.startswith("file:") or host in ("cdnjs.cloudflare.com", "cdn.jsdelivr.net", "unpkg.com", "code.jquery.com"):
            return route.continue_()
        return route.abort()      # fonts and anything else: no network dependency in the test

    def load(self):
        self.errors.clear()
        self.page.goto(self.url, wait_until="load")
        self.page.wait_for_timeout(60)

    def locate(self, c):
        loc = self.page.locator(c["sel"])
        return loc.nth(c["index"]) if loc.count() > c["index"] else None

    def discover(self):
        return self.page.evaluate(DISCOVER)

    def sig(self):
        return self.page.evaluate(SIGNATURE, None)

    def perform(self, c):
        """Act on a control the way a person would. Returns (status, detail, handle)."""
        loc = self.locate(c)
        if loc is None:
            return "GONE", "could not be found again", None
        h = loc.element_handle()
        if c["tag"] in ("textarea",) or (c["tag"] == "input" and c["type"] in ("", "text", "search", "email", "url", "tel", "number", "date", "time", "month", "range")):
            p = h.evaluate(POINT)
            if p.get("blocked"):
                return "BLOCKED", f"covered by {p['by']}", h
            value = {"date": "2030-06-15", "time": "12:30", "month": "2030-06", "number": "3", "range": None}.get(c["type"], "test")
            if c["type"] == "range":
                h.evaluate("e=>{e.value=e.max?(+e.max+ +e.min)/2+1:51;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}")
            else:
                h.focus(); h.fill(value); h.press("Tab") if c["type"] not in ("search",) else None
            return "OK", "", h
        if c["tag"] == "select":
            h.evaluate("e=>{e.selectedIndex=(e.selectedIndex+1)%e.options.length;e.dispatchEvent(new Event('change',{bubbles:true}))}")
            return "OK", "", h
        p = h.evaluate(POINT)
        if p.get("blocked"):
            return "BLOCKED", f"covered by {p['by']}", h
        self.size = (p["w"], p["h"])
        self.page.mouse.click(p["x"], p["y"])
        return "OK", "", h

    def replay(self, path):
        self.load()
        for step in path:
            st, _, _ = self.perform(step)
            if st != "OK":
                return False
            self.page.wait_for_timeout(40)
        return True

    def test(self, c, path):
        if not self.replay(path):
            return dict(status="FAIL", kind="UNREACHABLE", detail="could not repeat the clicks that reveal it"), []
        loc = self.locate(c)
        if c["tag"] == "a" and c["href"] and not c["href"].startswith("#"):
            return dict(status="PASS", kind="LINK", detail=c["href"]), []
        before = self.sig()
        before_controls = {x["sel"] + str(x["index"]) for x in self.discover() if not x["disabled"]}
        self.size = None
        st, detail, h = self.perform(c)
        self.page.wait_for_timeout(120)
        if st != "OK":
            return dict(status="FAIL", kind=st, detail=detail), []
        if self.errors:
            return dict(status="FAIL", kind="ERROR", detail=self.errors[0][:200]), []
        try:
            after = self.page.evaluate(SIGNATURE, h if h and c["tag"] in ("input", "textarea", "select") else None)
            before2 = before
            if c["tag"] in ("input", "textarea", "select") and not before.startswith("state:"):
                # the field's own value is not an effect: compare with it ignored
                self.replay(path); l2 = self.locate(c); before2 = self.page.evaluate(SIGNATURE, l2.element_handle()) if l2 else before
                self.replay(path); self.perform(c); self.page.wait_for_timeout(120); l3 = self.locate(c)
                after = self.page.evaluate(SIGNATURE, l3.element_handle()) if l3 else "gone"
        except Exception:
            after = "navigated"
        revealed = [x for x in self.discover() if not x["disabled"] and x["sel"] + str(x["index"]) not in before_controls]
        changed = after != before2
        warn = ""
        if self.size and min(self.size) < 24 and c["tag"] in ("button", "a", "input", "summary"):
            warn = f"hit area {self.size[0]:.0f}x{self.size[1]:.0f}px, under 24"
        if changed or c["effect"] == "external":
            return dict(status="WARN" if warn else "PASS", kind="WORKS", detail=warn), revealed
        if c["active"]:
            return dict(status="PASS", kind="ALREADY ACTIVE", detail=""), revealed
        if c["tag"] in ("input", "textarea", "select"):
            return dict(status="WARN", kind="NO EFFECT", detail="changing this field changed nothing else on the page"), revealed
        return dict(status="FAIL", kind="DEAD", detail="clicking it changed nothing"), revealed

    def crawl(self, depth=2, limit=160):
        self.load()
        if self.errors:
            self.results.append(dict(label="page load", path=[], status="FAIL", kind="ERROR", detail=self.errors[0][:200]))
        queue = [(c, []) for c in self.discover()]
        done, families, disabled, enabled = set(), {}, {}, set()
        tested = 0
        while queue and tested < limit:
            c, path = queue.pop(0)
            ident = c["sel"] + "#" + str(c["index"])
            if c["disabled"]:
                disabled.setdefault(ident, c)
                continue
            if ident in done:
                continue
            done.add(ident)
            enabled.add(ident)
            families[c["family"]] = families.get(c["family"], 0) + 1
            cap = self.sample * (3 if c["tag"] in ("button", "input", "select", "textarea", "a") else 1) if self.sample else None
            if cap and families[c["family"]] > cap:
                continue
            r, revealed = self.test(c, path)
            tested += 1
            self.results.append(dict(label=c["label"] or c["sel"], selector=c["sel"], via=[p["label"] for p in path], action=c["action"], **r))
            if len(path) < depth and r["status"] != "FAIL":
                queue += [(x, path + [c]) for x in revealed]
        for k, c in disabled.items():
            if k not in enabled:
                self.results.append(dict(label=c["label"] or c["sel"], selector=c["sel"], via=[], action=c["action"], status="FAIL",
                                         kind="NEVER ENABLED", detail="stayed disabled through every path tested"))
        if queue:
            self.results.append(dict(label="crawl", via=[], status="WARN", kind="LIMIT", detail=f"stopped after {limit} tests; {len(queue)} not reached"))
        return tested

    def check_contract(self):
        self.load()
        k = self.page.evaluate(CONTRACT)
        if not k:
            self.results.append(dict(label="contract", via=[], status="WARN", kind="NO CONTRACT",
                                     detail="no window.__viz: keyboard shortcuts and gestures were not checked"))
            return
        reached = {r.get("action") for r in self.results if r.get("action")}
        for name, a in k["actions"].items():
            if a["also"]:
                pass
            elif not a["keys"] and name not in reached:
                self.results.append(dict(label=f"action {name}", via=[], status="FAIL", kind="NO WAY TO RUN", detail="no control reached it and it has no key"))
            elif name not in reached and a["keys"]:
                self.results.append(dict(label=f"action {name}", via=[], status="WARN", kind="KEY ONLY", detail="no control on the page runs it"))
            for key in a["keys"]:
                self.load()
                for s in a["setup"]:
                    self.page.evaluate("s=>window.__viz.act(...s)", s if isinstance(s, list) else [s])
                self.page.wait_for_timeout(30)
                before = self.page.evaluate(SIGNATURE, None)
                self.page.evaluate("document.activeElement&&document.activeElement.blur&&document.activeElement.blur()")
                self.page.keyboard.press(key)
                self.page.wait_for_timeout(100)
                after = self.page.evaluate(SIGNATURE, None)
                ok = (after != before or a["effect"] == "external") and not self.errors
                self.results.append(dict(label=f"key {key} ({name})", via=[], status="PASS" if ok else "FAIL", kind="WORKS" if ok else ("ERROR" if self.errors else "DEAD KEY"),
                                         detail=self.errors[0][:200] if self.errors else ("" if ok else "pressing it changed nothing")))
        for g in k["gestures"]:
            self.load()
            for s in g["setup"]:
                self.page.evaluate("s=>window.__viz.act(...s)", s if isinstance(s, list) else [s])
            before = self.page.evaluate(SIGNATURE, None)
            problem = ""
            for st in g["steps"]:
                try:
                    self._gesture(st)
                except Exception as e:
                    problem = str(e).split("\n")[0][:160]
                    break
            self.page.wait_for_timeout(120)
            after = self.page.evaluate(SIGNATURE, None)
            ok = not problem and not self.errors and (after != before or g["effect"] == "external")
            self.results.append(dict(label=f"gesture {g['name']}", via=[], status="PASS" if ok else "FAIL", kind="WORKS" if ok else "DEAD GESTURE",
                                     detail=problem or (self.errors[0][:200] if self.errors else ("" if ok else "the gesture changed nothing"))))

    def _gesture(self, st):
        def center(sel):
            h = self.page.locator(sel).first.element_handle()
            p = h.evaluate(POINT)
            if p.get("blocked"):
                raise RuntimeError(f"{sel} covered by {p['by']}")
            return p["x"], p["y"]
        t = st["type"]
        if t == "dblclick":
            x, y = center(st["target"]); self.page.mouse.dblclick(x, y)
        elif t == "hover":
            x, y = center(st["target"]); self.page.mouse.move(x, y)
        elif t == "contextmenu":
            x, y = center(st["target"]); self.page.mouse.click(x, y, button="right")
        elif t == "wheel":
            x, y = center(st["target"]); self.page.mouse.move(x, y); self.page.mouse.wheel(0, st.get("dy", -200))
        elif t == "drag":
            x, y = center(st["from"])
            if "to" in st:
                x2, y2 = center(st["to"])
            else:
                x2, y2 = x + st.get("dx", 0), y + st.get("dy", 0)
            self.page.mouse.move(x, y); self.page.mouse.down(); self.page.mouse.move((x + x2) / 2, (y + y2) / 2, steps=4)
            self.page.mouse.move(x2, y2, steps=4); self.page.mouse.up()
        else:
            raise RuntimeError(f"unknown gesture step {t}")

    def check_clutter(self, shots=None):
        """Measure the resting view and every worst case the page declares."""
        self.load()
        k = self.page.evaluate(CONTRACT) or {}
        declared = k.get("stress", [])
        if not declared:
            self.results.append(dict(label="clutter", via=[], status="WARN", kind="NO STRESS STATES",
                                     detail="declare window.__viz.stress so the fullest states are measured, not only the resting view"))
        for st in [{"name": "resting view", "setup": []}] + declared:
            self.load()
            for a in st["setup"]:
                self.page.evaluate("s=>window.__viz.act(...s)", a if isinstance(a, list) else [a])
            self.page.wait_for_timeout(80)
            m = self.page.evaluate(CLUTTER)
            panes = self.page.evaluate(PANELS)
            if panes["charts"] > 1 and not panes["linked"]:
                self.results.append(dict(label=f"one visualization: {st['name']}", via=[], status="FAIL", kind="DASHBOARD",
                                         detail=f"{panes['charts']} charts on screen; build one visualization for the task"))
            problems = []
            if m["through"]:
                problems.append(f"{m['through']} of {m['edges']} lines pass through marks")
            if m["crossings"] > max(2, m["edges"] * 0.5):
                problems.append(f"{m['crossings']} line crossings for {m['edges']} lines")
            if m["edges"] >= 12 and m["edges"] > m["marks"]:
                problems.append(f"{m['edges']} lines for {m['marks']} marks")
            if m["overlaps"]:
                problems.append(f"{m['overlaps']} label collisions ({'; '.join(m['examples'])})")
            ok = not problems
            self.results.append(dict(label=f"clutter: {st['name']}", via=[], status="PASS" if ok else "FAIL", kind="CALM" if ok else "CLUTTER",
                                     detail="; ".join(problems) if problems else f"{m['edges']} lines, {m['crossings']} crossings"))
            if shots:
                os.makedirs(shots, exist_ok=True)
                name = re.sub(r"\W+", "-", st["name"]).strip("-")
                self.page.screenshot(path=os.path.join(shots, f"{self.vp[0]}-{name}.png"), full_page=True)

    def check_reveal(self):
        """Every field in the data must be reachable from the stem; fields kept out of the stem must not show at rest."""
        self.load()
        k = self.page.evaluate(CONTRACT) or {}
        fields = k.get("reveal", [])
        if not fields:
            self.results.append(dict(label="field map", via=[], status="WARN", kind="NO FIELD MAP",
                                     detail="declare window.__viz.reveal so every field is checked for a way to open it"))
            return
        seen = "() => (document.body.innerText||'')"
        rest = self.page.evaluate(seen)
        for f in fields:
            if not f["expect"]:
                self.results.append(dict(label=f"field {f['field']}", via=[], status="FAIL", kind="HIDDEN DATA", detail="no expect text to look for"))
                continue
            if f["at"] != "rest" and f["expect"] in rest:
                self.results.append(dict(label=f"field {f['field']}", via=[], status="WARN", kind="NOT PROGRESSIVE",
                                         detail=f"already visible at rest, though mapped to {f['at']}"))
            self.load()
            for a in f["setup"]:
                self.page.evaluate("s=>window.__viz.act(...s)", a if isinstance(a, list) else [a])
            self.page.wait_for_timeout(80)
            ok = f["expect"] in self.page.evaluate(seen) and not self.errors
            self.results.append(dict(label=f"field {f['field']} ({f['at']})", via=[], status="PASS" if ok else "FAIL",
                                     kind="REACHABLE" if ok else ("ERROR" if self.errors else "HIDDEN DATA"),
                                     detail="" if ok else (self.errors[0][:200] if self.errors else f"'{f['expect'][:40]}' did not appear")))

    def check_look(self, shots=None):
        """Text a reader can see, in the light and the dark scheme: big enough and dark enough against what is behind it."""
        for scheme in ("light", "dark"):
            self.page.emulate_media(color_scheme=scheme)
            self.load()
            self.page.wait_for_timeout(150)
            m = self.page.evaluate(LOOK)
            if m["tiny"]:
                self.results.append(dict(label=f"text size ({scheme})", via=[], status="FAIL" if self.vp[0] < 600 else "WARN", kind="TINY TEXT",
                                         detail=f"{m['tiny']} of {m['texts']} texts render under 10.5px, e.g. {'; '.join(m['tinyEx'])}. Draw at real pixel size (redraw on resize) instead of scaling a viewBox down"))
            if m["faint"]:
                self.results.append(dict(label=f"contrast ({scheme})", via=[], status="FAIL", kind="LOW CONTRAST",
                                         detail=f"{m['faint']} texts under 3:1 against what is behind them, e.g. {'; '.join(m['faintEx'])}"))
            if shots and scheme == "dark":
                os.makedirs(shots, exist_ok=True)
                self.page.screenshot(path=os.path.join(shots, f"{self.vp[0]}-dark.png"), full_page=True)
        self.page.emulate_media(color_scheme="light")
        if self.outside:
            self.results.append(dict(label="network", via=[], status="WARN", kind="NEEDS NETWORK",
                                     detail="loads " + ", ".join(sorted(self.outside)) + "; inline it, or the page breaks offline and in sandboxes"))

    def check_layout(self):
        self.load()
        w = self.page.evaluate("()=>({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})")
        if w["scroll"] > w["client"] + 1:
            self.results.append(dict(label="page width", via=[], status="FAIL", kind="OVERFLOW", detail=f"page is {w['scroll']}px wide in a {w['client']}px window"))


def prepared_url(path):
    """Artifact-style pages have no skeleton; wrap them the way they are published."""
    src = open(path, encoding="utf-8").read()
    if re.match(r"\s*<!doctype", src, re.I):
        return "file:///" + os.path.abspath(path).replace("\\", "/")
    tmp = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8")
    tmp.write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{RESET}</style></head><body>{src}</body></html>')
    tmp.close()
    return "file:///" + tmp.name.replace("\\", "/")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--viewports", default="1280x800,390x844")
    ap.add_argument("--all", action="store_true", help="test every repeated mark instead of 4 of each kind")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("--shots", help="folder for screenshots of the resting view and each stress state")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    url = prepared_url(a.page)
    report = {}
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception as e:
            print("Chromium could not start. Run: playwright install chromium\n" + str(e).split("\n")[0])
            sys.exit(2)
        for spec in a.viewports.split(","):
            w, h = map(int, spec.lower().split("x"))
            t = Tester(b, url, (w, h), None if a.all else 4, None)
            t.crawl(depth=a.depth)
            t.check_contract()
            t.check_layout()
            t.check_look(a.shots)
            t.check_clutter(a.shots)
            t.check_reveal()
            report[spec] = t.results
            t.ctx.close()
        b.close()
    fails = sum(r["status"] == "FAIL" for rs in report.values() for r in rs)
    if a.json:
        print(json.dumps({"fails": fails, "viewports": report}, indent=1, ensure_ascii=False))
    else:
        for spec, rs in report.items():
            n = {s: sum(r["status"] == s for r in rs) for s in ("PASS", "WARN", "FAIL")}
            print(f"\n{spec}: {n['PASS']} pass, {n['WARN']} warn, {n['FAIL']} fail")
            for r in rs:
                if r["status"] != "PASS":
                    via = f"  (after: {' > '.join(r['via'])})" if r.get("via") else ""
                    print(f"  {r['status']} {r['kind']}: {r['label']}{via}" + (f" - {r['detail']}" if r.get("detail") else ""))
        print(f"\n{'ALL CONTROLS WORK' if not fails else str(fails) + ' FAILURES'}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
