// The light in the drawings leans a little when the viewer moves the pointer or the page. Nothing here runs by itself:
// no timer and no loop, only an answer to the viewer. Under reduced motion it does nothing.
(function () {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var root = document.documentElement, want = 0, asked = false;
    function set() { asked = false; root.style.setProperty("--lean", want.toFixed(3)); }
    function lean(v) { want = Math.max(-1, Math.min(1, v)); if (!asked) { asked = true; requestAnimationFrame(set); } }
    addEventListener("pointermove", function (e) { if (e.pointerType !== "touch") lean((e.clientX / innerWidth) * 2 - 1); }, { passive: true });
    addEventListener("scroll", function () { lean(Math.sin(scrollY / 240)); }, { passive: true });
})();
