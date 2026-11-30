(function () {
  var t = document.getElementById("lead-t");
  if (t) t.value = Date.now();
  // Reveal-on-scroll (skipped when the user prefers reduced motion)
  var els = document.querySelectorAll(".reveal");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduce && "IntersectionObserver" in window) {
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach(function (el) { io.observe(el); });
  }
  // Load Turnstile only when the quote form is near the screen (keeps first load light)
  var form = document.querySelector(".quote-form");
  var loaded = false;
  function loadTurnstile() {
    if (loaded) return; loaded = true;
    var s = document.createElement("script");
    s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js";
    s.async = true; s.defer = true;
    document.head.appendChild(s);
  }
  if (form) {
    if ("IntersectionObserver" in window) {
      var fo = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { loadTurnstile(); fo.disconnect(); } }, { rootMargin: "600px 0px" });
      fo.observe(form);
    } else loadTurnstile();
    form.addEventListener("focusin", loadTurnstile, { once: true });
  }
  // "Get a quote" buttons preselect the service in the form
  var sel = form && form.querySelector("[name=type]");
  document.querySelectorAll("a[data-type]").forEach(function (a) {
    a.addEventListener("click", function () {
      var v = a.getAttribute("data-type");
      if (!sel) return;
      for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === v) sel.selectedIndex = i;
    });
  });
  // Hide the sticky mobile text bar while the quote section or footer is on screen
  var bar = document.querySelector(".m-textbar");
  var quote = document.getElementById("quote");
  var foot = document.querySelector(".site-footer");
  if (bar && "IntersectionObserver" in window) {
    var vis = new Set();
    var bo = new IntersectionObserver(function (en) {
      en.forEach(function (e) { e.isIntersecting ? vis.add(e.target) : vis.delete(e.target); });
      bar.classList.toggle("hide", vis.size > 0);
    });
    [quote, foot, document.querySelector(".h-hero")].forEach(function (el) { if (el) bo.observe(el); });
  }
})();
