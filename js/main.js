/* Portfolio · Jesús Mora Pérez de León · JS vanilla */
(function () {
  "use strict";
  document.documentElement.classList.add("js");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Menú móvil ---------- */
  var toggle = document.querySelector(".nav__toggle");
  var menu = document.getElementById("menu");
  function setMenu(open) {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.querySelector(".sr-only").textContent = open ? "Cerrar menú" : "Abrir menú";
    menu.classList.toggle("is-open", open);
  }
  toggle.addEventListener("click", function () {
    setMenu(toggle.getAttribute("aria-expanded") !== "true");
  });
  menu.addEventListener("click", function (e) {
    if (e.target.closest("a")) setMenu(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu.classList.contains("is-open")) { setMenu(false); toggle.focus(); }
  });

  /* ---------- Sombra de la barra al hacer scroll ---------- */
  var nav = document.querySelector(".nav");
  function onScroll() { nav.classList.toggle("is-scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Aparición al hacer scroll ---------- */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("is-visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* ---------- Enlace activo del menú ---------- */
  var links = Array.prototype.slice.call(document.querySelectorAll('.nav__menu ol a'));
  if ("IntersectionObserver" in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) {
          var on = a.getAttribute("href") === "#" + en.target.id;
          a.classList.toggle("is-active", on);
          if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    links.forEach(function (a) {
      var s = document.querySelector(a.getAttribute("href"));
      if (s) spy.observe(s);
    });
  }

  /* ---------- Timecode del visor (HH:MM:SS:FF a 25 fps) ---------- */
  var tc = document.getElementById("timecode");
  if (tc && !reduceMotion) {
    var start = performance.now();
    var pad = function (n) { return (n < 10 ? "0" : "") + n; };
    setInterval(function () {
      var f = Math.floor((performance.now() - start) / 40);
      var ff = f % 25, s = Math.floor(f / 25);
      tc.textContent = pad(Math.floor(s / 3600)) + ":" + pad(Math.floor(s / 60) % 60) + ":" + pad(s % 60) + ":" + pad(ff);
    }, 40);
  }

  /* ---------- Vídeo: no se carga nada hasta hacer clic ----------
     Para usar YouTube: en el botón .media--reel cambia data-embed por
     https://www.youtube-nocookie.com/embed/ID_DEL_VIDEO?autoplay=1           */
  var dialog = document.getElementById("player");
  var frameBox = dialog ? dialog.querySelector(".player__frame") : null;
  var lastTrigger = null;

  function closePlayer() {
    if (!dialog) return;
    frameBox.innerHTML = "";
    if (dialog.open && dialog.close) dialog.close();
    dialog.removeAttribute("open");
    if (lastTrigger) lastTrigger.focus();
  }

  document.querySelectorAll("[data-embed]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var src = btn.getAttribute("data-embed");
      if (!dialog || typeof dialog.showModal !== "function") { window.open(src.replace("embeddedfolderview?id=", "drive/folders/").replace("#grid", ""), "_blank", "noopener"); return; }
      lastTrigger = btn;
      var iframe = document.createElement("iframe");
      iframe.src = src;
      iframe.title = btn.getAttribute("data-embed-title") || "Vídeo";
      iframe.allow = "autoplay; fullscreen; picture-in-picture";
      iframe.allowFullscreen = true;
      iframe.loading = "lazy";
      frameBox.innerHTML = "";
      frameBox.appendChild(iframe);
      dialog.showModal();
    });
  });
  if (dialog) {
    dialog.querySelector(".player__close").addEventListener("click", closePlayer);
    dialog.addEventListener("close", function () { frameBox.innerHTML = ""; if (lastTrigger) lastTrigger.focus(); });
    dialog.addEventListener("click", function (e) { if (e.target === dialog) closePlayer(); });
  }
})();
