// Punom local site behaviour. No network calls. No tracking.
(function () {
  "use strict";
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");
  function label() {
    if (!toggle) return;
    var dark = root.getAttribute("data-theme") !== "light";
    toggle.textContent = dark ? "Light mode" : "Dark mode";
    toggle.setAttribute("aria-pressed", dark ? "false" : "true");
    toggle.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
  }
  label();
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("punom-theme", next); } catch (e) { /* private mode */ }
      label();
    });
  }
  var menuBtn = document.querySelector("[data-menu-btn]");
  var nav = document.querySelector("nav.main");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  // Research filter chips
  var chips = document.querySelectorAll("[data-filter]");
  if (chips.length) {
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        chips.forEach(function (c) { c.setAttribute("aria-pressed", "false"); });
        chip.setAttribute("aria-pressed", "true");
        var f = chip.getAttribute("data-filter");
        document.querySelectorAll("[data-group]").forEach(function (card) {
          card.hidden = f !== "all" && card.getAttribute("data-group") !== f;
        });
      });
    });
  }
  // Reveal on scroll, respecting reduced motion
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var items = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  }
  // Contact summary builder: prepares text locally, sends nothing.
  var form = document.querySelector("form.enquiry");
  if (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var data = new FormData(form);
      var out = document.querySelector("output.summary");
      var lines = [
        "Punom enquiry summary (prepared locally, not sent)",
        "Name: " + (data.get("name") || "Not stated"),
        "Organisation: " + (data.get("organisation") || "Not stated"),
        "Topic: " + (data.get("topic") || "Not stated"),
        "Message: " + (data.get("message") || "Not stated")
      ];
      if (out) { out.textContent = lines.join("\n"); out.focus(); }
    });
  }
  var year = document.querySelector("[data-year]");
  if (year) year.textContent = String(new Date().getFullYear());
})();
