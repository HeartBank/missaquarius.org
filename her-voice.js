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
// Press Miss Aquarius's logo: she introduces herself, and her two waves move with her voice. Quiet is exactly the still logo.
// The motion is the loudness of this recording at that moment: never a loop, never by itself, no breath and no heartbeat.
// With reduced motion the logo stays still and the words below it show that she is speaking.
// Built from https://brand.333.eco/miss-aquarius/ (waves.js and its recording). Do not edit this copy.
(function () {
    var VOICE = "000206112547789cbcd6e5eae6dac7af93765a402a1a0f08040101000000000102040a14243c5a7da1c2ddf0fafaf0dec4a9907c706965605b585a63758da7beced5d3cbbfb1a2928272615143372e27231f1b17130e0b08080c15243a55728ca1aeb4b6b8bbc0c7cdd2d3d2cdc4b8a997826c55402e1e130b060301000000000000000000010308101d314b6988a3b8c4c7c1b5a4907a66534439333237455a728a9ba098856b5139271a110c080605080e1a2d476789a9c0cac6b8a38d7d75798699b1c7dae6eae5d8c4ad96837979859bb6d1e9f9fffcf0dfcbb7a79a8e82777070788797a4a9a59b8d817c808a99a6aca89a856b533e302723222221201d19140f0a0604020100000000000103060d192c456384a1b9c8cecbc1b19d86705c4c423f445267829db4c1c3b8a28565482e1b0f0703020203070f1c2f486686a5bed0d9d9d0c1ac947b634f40363438455a738da1acab9f896f543b27180d07030100000000000000", BREAKS = [0, 0.6, 2.6, 5.3]; // when each line of the caption begins, at her own pauses
    var button = document.getElementById("hear-her"), line = document.getElementById("hear-line");
    if (!button || !line) return;
    var path = button.querySelector("path"), rest = path.getAttribute("d"), hint = line.innerHTML, W = window.WAVES;
    var said = JSON.parse(line.getAttribute("data-words")), loud = W.unpack(VOICE), still = matchMedia("(prefers-reduced-motion: reduce)");
    var audio = null, speaking = false, shown = -1;

    function quiet() {
        speaking = false;
        shown = -1;
        audio.pause();
        path.setAttribute("d", rest);
        line.innerHTML = hint;
        line.style.minHeight = "";
        button.setAttribute("aria-pressed", "false");
    }
    function frame() {
        if (!speaking) return;
        if (audio.ended) return quiet();
        var t = audio.currentTime, n = 0;
        while (n < BREAKS.length - 1 && t >= BREAKS[n + 1]) n++;
        if (n !== shown) line.textContent = said[(shown = n)];
        if (!still.matches) path.setAttribute("d", W.paths({ loud: W.at(loud, t), loudBefore: W.at(loud, t - 0.02), t: t }).join(""));
        requestAnimationFrame(frame);
    }
    button.addEventListener("click", function () {
        if (speaking) return quiet(); // a second press stops her
        if (!audio) audio = new Audio("/her-voice.m4a");
        audio.currentTime = 0;
        speaking = true;
        line.style.minHeight = line.offsetHeight + "px"; // the page below does not move as the words change
        button.setAttribute("aria-pressed", "true");
        audio.play().then(frame, quiet);
    });
    button.disabled = false;
})();
