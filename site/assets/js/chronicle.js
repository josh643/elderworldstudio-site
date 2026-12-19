(function () {
  var dialog = document.getElementById("shot-lightbox");
  if (!dialog) return;
  var img = dialog.querySelector("[data-lb-img]");
  var cap = dialog.querySelector("[data-lb-cap]");
  var items = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
  if (!items.length) return;
  var index = 0;

  function captionFor(el) {
    return el.getAttribute("data-caption") || "";
  }

  function srcFor(el) {
    return el.getAttribute("href") || (el.querySelector("img") && el.querySelector("img").getAttribute("src")) || "";
  }

  function altFor(el) {
    var nested = el.querySelector("img");
    return (nested && nested.getAttribute("alt")) || captionFor(el);
  }

  function show(n) {
    index = (n + items.length) % items.length;
    var el = items[index];
    img.src = srcFor(el);
    img.alt = altFor(el);
    cap.textContent = captionFor(el);
    if (typeof dialog.showModal === "function") {
      if (!dialog.open) dialog.showModal();
    } else if (!dialog.open) {
      dialog.setAttribute("open", "");
    }
  }

  items.forEach(function (el, i) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      show(i);
    });
  });

  var closeBtn = dialog.querySelector("[data-lb-close]");
  var prevBtn = dialog.querySelector("[data-lb-prev]");
  var nextBtn = dialog.querySelector("[data-lb-next]");
  if (closeBtn) closeBtn.addEventListener("click", function () { dialog.close(); });
  if (prevBtn) prevBtn.addEventListener("click", function () { show(index - 1); });
  if (nextBtn) nextBtn.addEventListener("click", function () { show(index + 1); });
  dialog.addEventListener("click", function (e) {
    if (e.target === dialog) dialog.close();
  });
  document.addEventListener("keydown", function (e) {
    if (!dialog.open) return;
    if (e.key === "ArrowLeft") show(index - 1);
    if (e.key === "ArrowRight") show(index + 1);
  });
})();
