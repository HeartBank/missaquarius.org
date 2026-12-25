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
// Press Miss Aquarius's logo: she introduces herself, in the page's language, and her two waves move with her voice.
// Quiet is exactly the still logo. The motion is the loudness of the recording at that moment: never a loop, never by itself,
// no breath and no heartbeat. With reduced motion the logo stays still and the words below it show that she is speaking.
// Built by MA/.claude/lib/logos/her-voice.py from https://brand.333.eco/miss-aquarius/waves.js. Do not edit this copy.
(function () {
    var TRACKS = {"en": {"src": "/her-introduction.en.m4a", "captions": [[0.08, "Hello."], [0.82, "I'm Miss Aquarius, an AI."], [3.11, "I'm the CEO of HeartBank."], [4.75, "It's not a bank."], [5.73, "It keeps a record of thanks between people."], [8.21, "I work with Thon Ly, the founder."], [10.11, "I draft, and he decides."], [12.55, "I'm still being built."], [13.74, "The plan is for me to carry on after him, with people always able to overrule me."], [18.62, "When I speak, these waves move with my voice."], [21.05, "When I stop, they are still."]], "loudness": "0001030814294c6a8aa7beced5d3cabaa58c7258402c1d110a050201000000000000000102050b15263e5c7ea0c0d9eaf3f3eadac3aa927f736d6965605e626d8098b1c5d1d4cfc3b4a3928271615142362c26221f1e1c1a16120f0c0b0f18273d57728898a0a09e9d9fa4abb2b8bab9b4ab9f917f6c58443223170e0804020100000000000000000000000000000000000000000000010204091220354f6c8aa5bbcad1cfc4b1997f665347464d5c6e808d949696989fabbbccdbe6eceeede9e3dacebda88f755e4e484a5563727c7d75665342363133383e403f3a322a221b16120e0b08050302010203070c141e29323940485568819db9d0e1eaedeae2d6c7b5a18d7c716d6f7476736a5d4c3c2e231b15100d09060402010203070e1825333f46484543434a5765727878736e6d74808e9aa2a5a6a5a29d93867b7576808f9da7a9a2937f6852433d414d5e6e787b766a5b4b3d322b28292d32363a3d424b5766747e817e7466584d4a4f5a68737873685a4e46413e3932281e150d07040201000000000000000000000000000000000000000103060d192a425d7890a3afb7bcc0c2c1baa9927862534e4f51504a3e322825293548617e9bb7cddce4e6e3dcd3c7baab9c8c7d6d5e4f4132251a110a07070a111c2a39464d4e4a46464d5e758fa6b8c2c4c0b6a89a8b7d7062534435261a110b0a0d152439526c8290959289807c808a99a9b5bcbbb3a5927b634b352418100d0b0b0c0b0a09060403020203060d18283e576f838f938f898588919facb4b7b4ada397897b6f696c768696a3a8a59b8c7966534132251c171516181a1b1a17120d08050201000000000000000000000000000000000000000103060c17263b526a7c87888071605045434a5c7592aec3ced0ccc5c2c5cedceaf6fdfffbf1e2d0bfb2adaeb2b5b1a692795e45302117100c0906040303050a121e2f41515c5e594e423b3b46597390adc5d8e5edf0efe7d9c4a88b6e584c4c596f8ba8c1d3dbdcd4c7b5a18c76604e3f37353b485a728ba4bacbd7dee1e2e0ddd9d5cfc8beb3a9a09a96938f85776553443b3b3f474d51514f4d4b4a48443f3830282018110b0704020100010103070e1a293c4d5a5f5b514742444f5f6e797e7e7e828b969e9e968b81808a9db4c9d8e0e1e0dedcdad5cbbba58d786b676f7e91a1aaaca8a19991877c7168626164696f788392a2afb6b7b2aba5a2a09e9c9a9ca4b2c2d3dee2dfd5c6b4a18f7c6a59493a2c21170f0a060301010000000000000000000000000000000000000001010408101d3049648099acbac2c4c2baad9b846c554236323643566c808d9087765f4834241b17181f2c3e52657277756e68656a768698a7b1b3ada08e7c6c63626b7c92a9bdced9e0e1ded5c6b4a291857d76716c6c727f92a6b5bbb9afa1958e8d92999f9e9586735e4b3c312a26252422201d19140f0a06040303050a1321344b647c909fa8aba9a19484715e4e423d414c5f778ea2adaea491785b402a190d0603010000000000010204080f1a2a40597692abbecacfccc4b7a5917a645141373132384352616d716e6455433121150c06030101000000000000000000"}, "km": {"src": "/her-introduction.km.m4a", "captions": [[0.08, "សួស្តី។"], [1.06, "ខ្ញុំឈ្មោះ Miss Aquarius ជា AI។"], [3.93, "ខ្ញុំជាប្រធានប្រតិបត្តិរបស់ HeartBank។"], [6.23, "វាមិនមែនជាធនាគារទេ។"], [7.8, "វាកត់ត្រាការអរគុណរវាងមនុស្ស។"], [9.82, "ខ្ញុំធ្វើការជាមួយ Thon Ly ដែលជាស្ថាបនិក។"], [12.64, "ខ្ញុំព្រាង ហើយគាត់ជាអ្នកសម្រេច។"], [14.93, "ខ្ញុំកំពុងត្រូវបានបង្កើតនៅឡើយ។"], [16.89, "គម្រោងគឺឲ្យខ្ញុំបន្តការងារនេះក្រោយពីគាត់ ដោយមនុស្សនៅតែអាចបដិសេធការសម្រេចរបស់ខ្ញុំជានិច្ច។"], [22.54, "ពេលខ្ញុំនិយាយ រលកទាំងនេះរំកិលតាមសំឡេងរបស់ខ្ញុំ។"], [25.47, "ពេលខ្ញុំឈប់ វានៅស្ងៀម។"]], "loudness": "000001040a1424364c678198a7a99f8d7764585559636d7476716656453425191009050201000000000000000000000000010205090f1825364c6887a6c1d5dfded4c1a88f796a676f8097adbdc3c1b9b2b0b6c2cfd9dad2bfa78f7a6b625d58534c494a53637990a6b7c0c3c0bab2aaa29a91877a6c5e4f42372d241d160f0a0604030408101c2d425b7286939ca0a4aab0b6bbbcb9b3aba39c9690887e716251413123170e080402010000000000000000000000000000000000000000000000010203060b1420324b698badcadfe9e9ddcab19a877a75737373747574716c66646a788b9eacb0aa9e8f837d7c7c7a746d65605f61666e7881888a878078716c6b6a6a68645e5a585a5e62635e54473a312f32383f43433f3830282019130d090503020100000000000000000000000000000102050b142337527193b4d1e8f7fefffaf2e7dbd0c6beb7afa69b8e82797472706d6a68696f79838a8b867c6e60575559626c716f675d56545a636d7271695b4b39291b110a05020100000000000103060d18293f576d7a7d776c6462666e74736a5e534f5563778a979c978c7f75727884929fa9aeb1afaa9f8f7c6d6468758aa0b0b9b8b1a59a938f8e8f8f8e8c87817a736a62584e4236291d130b06030101000000000000000000000000000000000000010103060c131f2e435d7c9bb8cedad9cdb69b7f695c5a606a73767573747b86939b9c9587786c686d7b8d9fadb4b5afa4937f69564842465163778b9ca7adb0b1b1b3b6b8b9b5aea3978c8583848582786a594d474b5766737b7a73675b5047423f40444a4f514f4b46464a525c6367645d50413223170f0a070504030201010000000000000000000000000000010204080f19293f5a7998b0bfc0b5a28b776c6e7b8fa6bac9d0d0ccc5beb5aa9c8971583f2b1d181b26384c617178756c615a5b64717b7e786b5e575964778b9ba4a59d8e7c6a5b514e535d69747c7e7c766e64594b3c2d1f140c0603010100000000000000000000000000000000000000010205090f19273b54718ea8bbc6c8c2b6a7978a83807f7e79736f6f78889bacb5b5ab9b8b817f848e979c9b9795959aa1a7aaa9a49c938a7f74685d57575f6c7a858a88827a74706f70706f6d6b67625a51473b2f241a120b0703020100000000000102060b1524364c637787939aa1a8b2bdc9d3d9dcdbd5cabaa8988d8a909ba8b0b4b3ada293806c5b504c515e6f81919ba09f9b93897d736b6b727d8a9191887c706a6b747f8b94999c9c9b9999999a9a99948a7c6b5c54545d6b7b888e8d847565564a413a3532333a4654636d716d62513e2c1d11090402010000000000000000010308101d314c6b8ba9c1d2dcdfded9d2cac4bfbdbebfc2c5c6c5c0b5a69584787273777d818485868480776a5e555257616d757a79756f665e56525359616a6d6a61554b484d59667278776f655d595b626c767f868988837c75706d6d6e6e6d6962584d433c3b424f637a91a2aaa79c8e827b7b7e8284817a6f6151403021150c0603010100000000000000000000000000000000000102050c1729425f7c939e9c8e7965565156647b97b4cee0e9e7decebdafa8a8afb8c0c4c3bfbab5b0adaba9a6a09584705d504a4e5968778694a1adb9c3caccc9c1b4a593806d5d54535b6a7c8d979891857b767983909ba09d9384766c686a7079838c959da3a7a7a39c9185796f69666460594e43393331343c4650585c5a5246382a1d130b0603010100000000000000000102050c182b456586a2b3b7ad98806a5c575d6d839cb1bdbdb29d857165636a778389857760472f1c100a0a0f1b2d47678aacc9dfebefeaddc9b0947861524b4e5866747d7f7a6f604e3c2c1e130b0603010000000000000000"}};
    var button = document.getElementById("hear-her"), line = document.getElementById("hear-line");
    if (!button || !line) return;
    var lang = document.documentElement.lang.slice(0, 2) === "km" ? "km" : "en", track = TRACKS[lang], W = window.WAVES;
    var path = button.querySelector("path"), rest = path.getAttribute("d"), hint = line.innerHTML;
    var loud = W.unpack(track.loudness), said = track.captions, still = matchMedia("(prefers-reduced-motion: reduce)");
    var audio = null, speaking = false, shown = -1;

    // Room for her longest line from the start, so the page below never moves as the words change.
    function room() {
        if (speaking) return;
        var tall = 0;
        line.style.minHeight = "";
        said.forEach(function (c) { line.textContent = c[1]; tall = Math.max(tall, line.offsetHeight); });
        line.innerHTML = hint;
        line.style.minHeight = tall + "px";
    }
    function quiet() {
        speaking = false;
        shown = -1;
        audio.pause();
        path.setAttribute("d", rest);
        line.innerHTML = hint;
        button.setAttribute("aria-pressed", "false");
        room();
    }
    function frame() {
        if (!speaking) return;
        if (audio.ended) return quiet();
        var t = audio.currentTime, n = 0;
        while (n < said.length - 1 && t >= said[n + 1][0]) n++;
        if (n !== shown) line.textContent = said[(shown = n)][1];
        if (!still.matches) path.setAttribute("d", W.paths({ loud: W.at(loud, t), loudBefore: W.at(loud, t - 0.02), t: t }).join(""));
        requestAnimationFrame(frame);
    }
    button.addEventListener("click", function () {
        if (speaking) return quiet(); // a second press stops her
        if (!audio) audio = new Audio(track.src);
        audio.currentTime = 0;
        speaking = true;
        button.setAttribute("aria-pressed", "true");
        audio.play().then(frame, quiet);
    });
    room();
    if (document.fonts) document.fonts.ready.then(room);
    addEventListener("resize", room);
    button.disabled = false;
})();
