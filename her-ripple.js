// Miss Aquarius's two waves, in motion. The one source: https://brand.333.eco/miss-aquarius/waves.js
// Every drawing is a pure function of time and loudness: no clock, no state, no loop of its own.
//   quiet    exactly her logo, still
//   talking  the peaks rise with the loudness of her own voice at that moment, never a loop
//   working  one slow ripple crossing, for as long as the work lasts
// No breathing, no heartbeat, no face. Under reduced motion, draw quiet and show the word "Speaking".
// Source code: Apache License 2.0. The mark is not licensed by it: these waves are hers alone.
(function (root) {
  const HZ = 50;                         // loudness is kept fifty times a second
  const VIEW = '3 -22 94 122';           // room above the logo for the tallest peak
  const STROKE = 10.5, LEFT = 9, WIDTH = 82, FEET = [48, 79], PEAK = 27, N = 64;

  // Loudness of a recording, 0 to 1, HZ times a second. One symmetric bell (about 80 ms) softens it, so the
  // motion is never late: a filter that only looks back would trail her voice.
  function loudness(pcm, rate) {
    const hop = Math.round(rate / HZ), n = Math.floor(pcm.length / hop), e = new Array(n);
    for (let i = 0; i < n; i++) { let s = 0; for (let j = i * hop; j < (i + 1) * hop; j++) s += pcm[j] * pcm[j]; e[i] = Math.sqrt(s / hop); }
    const heard = e.filter((v) => v > 0.002).sort((a, b) => a - b), loud = heard[Math.floor(heard.length * 0.95)] || 1;
    const b = e.map((v) => { const u = Math.min(1, v / loud); return u > 0.05 ? Math.pow(u, 0.85) : 0; });
    const S = 4, R = 11, g = []; let G = 0;
    for (let k = -R; k <= R; k++) { const w = Math.exp(-((k / S) ** 2)); g.push(w); G += w; }
    const f = b.map((_, i) => { let s = 0; for (let k = -R; k <= R; k++) s += g[k + R] * (b[i + k] || 0); return (s / G) * Math.min(1, i / 6) * Math.min(1, (n - 1 - i) / 8); });
    const top = f.reduce((m, v) => Math.max(m, v), 0) || 1;
    return f.map((v) => v / top);
  }
  // One letter pair per reading, 0 to 255, so a minute of voice is about 6 KB.
  const pack = (list) => list.map((v) => Math.round(v * 255).toString(16).padStart(2, '0')).join('');
  const unpack = (text) => (text.match(/../g) || []).map((x) => parseInt(x, 16) / 255);
  // Loudness at a moment, read between the steps so nothing jumps.
  function at(list, t) {
    const i = t * HZ;
    if (!(i > 0) || i >= list.length - 1) return 0;
    const k = Math.floor(i);
    return list[k] + (list[k + 1] - list[k]) * (i - k);
  }

  // The logo as a height along the line: 0 at a foot, 1 at a peak.
  const height = (u) => (u >= 1 ? 0 : 1 - Math.abs(((u * 2) % 1) * 2 - 1));
  // o.loud: 0 to 1 now · o.loudBefore: the same 0.02 s ago (the lower wave answers a moment later)
  // o.t: seconds, turns the swell · o.work: 0 to 1, how much of the ripple shows · o.ripple: seconds since work began
  function paths(o = {}) {
    const loud = o.loud || 0, t = o.t || 0, work = o.work || 0, r = (o.ripple || 0) / 2.6;
    return FEET.map((foot, w) => {
      const L = w ? (o.loudBefore === undefined ? loud : o.loudBefore) : loud, phase = t * 6 - w * 0.3, part = w ? -7 : 9;
      const lag = r - w * 0.02, c = (((lag % 1) + 1) % 1) * 1.7 - 0.35, size = lag < 0 ? 0 : work * (w ? 9 : 14);
      let d = '';
      for (let i = 0; i <= N; i++) {
        const u = i / N, h = height(u);
        const swell = L * (part + 17 * h + 8 * Math.sin(u * Math.PI * 3 - phase) * (0.35 + 0.65 * Math.sin(Math.PI * u)));
        const ripple = size ? size * Math.exp(-(((u - c) / 0.17) ** 2)) : 0;
        d += (i ? 'L' : 'M') + (LEFT + WIDTH * u).toFixed(2) + ' ' + (foot - PEAK * h - swell - ripple).toFixed(2);
      }
      return d;
    });
  }
  root.WAVES = { HZ, VIEW, STROKE, loudness, pack, unpack, at, paths };
})(typeof window === 'undefined' ? globalThis : window);
// Miss Aquarius's logo in the header of her own two sites: the "working" ripple crosses it once on arrival and once on
// every refresh, then it is exactly the still logo (founder 2026-12-25). Going from page to page inside the site, it stays still.
// One crossing, never a loop, never a heartbeat; nothing under reduced motion. The logo she speaks through is not touched.
// Loaded by sw-register.js, so the timestamped letters needed no change. Built by MA/.claude/lib/logos/her-ripple.py
// from https://brand.333.eco/miss-aquarius/waves.js. Do not edit this copy.
(function () {
    "use strict";
    var svg = document.querySelector("header.bar .home svg"), path = svg && svg.querySelector("path"), W = window.WAVES;
    var KEY = "logo-motion", LONG = 2.6, EDGE = 0.25, nav = performance.getEntriesByType("navigation")[0];
    if (!path || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    try { if (sessionStorage.getItem(KEY) && !(nav && nav.type === "reload")) return; } catch (e) { return; }
    // Remembered when it has crossed or a link is followed, not at the start: the front page sends a Khmer reader on to
    // /km/ before anything is seen, and that must not use up the one crossing.
    function seen() { try { sessionStorage.setItem(KEY, "1"); } catch (e) { /* blocked */ } }
    document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("a")) seen(); }, true);

    function play() {
        var rest = path.getAttribute("d"), style = svg.getAttribute("style"), start = 0;
        svg.style.overflow = "visible"; // the ripple rises above the drawing's box
        requestAnimationFrame(function frame(now) {
            start = start || now;
            var t = (now - start) / 1000, ease = Math.max(0, Math.min(1, t / EDGE, (LONG - t) / EDGE));
            if (t < LONG) {
                path.setAttribute("d", W.paths({ work: ease, ripple: t }).join(""));
                return void requestAnimationFrame(frame);
            }
            path.setAttribute("d", rest);
            if (style === null) svg.removeAttribute("style"); else svg.setAttribute("style", style);
            seen();
        });
    }
    if (document.hidden) document.addEventListener("visibilitychange", play, { once: true }); else play();
})();
