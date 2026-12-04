/* ==========================================================
   bootwax.ca — launch-state wiring
   Reads window.SITE_CONFIG (config.js). Change nothing here.
   ========================================================== */
(function () {
  "use strict";

  var cfg = window.SITE_CONFIG || {};
  var labels = cfg.labels || {};
  var isLive = cfg.launchStatus === "live";
  var kitLive = cfg.kitStatus === "live";

  /* ---- Main CTAs (hero + header) ---- */
  Array.prototype.forEach.call(document.querySelectorAll(".js-cta"), function (el) {
    if (isLive && cfg.amazonUrl) {
      el.textContent = labels.live || "Buy on Amazon.ca";
      el.href = cfg.amazonUrl;
      el.setAttribute("rel", "noopener nofollow sponsored");
      el.setAttribute("target", "_blank");
      el.setAttribute("aria-label", (labels.live || "Buy on Amazon.ca") + " (opens in a new tab)");
    } else {
      el.textContent = labels.comingSoon || "Get notified at launch";
      el.href = "#signup";
      el.removeAttribute("target");
      el.removeAttribute("rel");
    }
  });

  /* ---- Kit CTA ---- */
  Array.prototype.forEach.call(document.querySelectorAll(".js-kit-cta"), function (el) {
    if (kitLive && cfg.kitAmazonUrl) {
      el.textContent = labels.kitLive || "Buy the kit on Amazon.ca";
      el.href = cfg.kitAmazonUrl;
      el.setAttribute("rel", "noopener nofollow sponsored");
      el.setAttribute("target", "_blank");
    } else {
      el.textContent = labels.kitComingSoon || "Notify me";
      el.href = "#signup";
    }
  });

  /* ---- Kit price ---- */
  var kitPrice = document.querySelector(".js-kit-price");
  if (kitPrice) {
    if (kitLive && cfg.kitPrice) {
      kitPrice.textContent = "$" + cfg.kitPrice + " " + (cfg.currency || "CAD");
      kitPrice.hidden = false;
    } else {
      kitPrice.hidden = true;
    }
  }

  /* ---- Hero meta line ---- */
  var note = document.querySelector(".js-price-note");
  if (note) {
    if (isLive) {
      note.textContent = cfg.price
        ? "$" + cfg.price + " " + (cfg.currency || "CAD")
        : "Available now on Amazon.ca";
    } else {
      note.textContent = "Launching soon";
    }
  }

  /* ---- Keep Product schema honest once the product is live ---- */
  if (isLive || kitLive) {
    try {
      var block = document.querySelector('script[type="application/ld+json"]');
      var data = JSON.parse(block.textContent);
      (data["@graph"] || []).forEach(function (node) {
        if (node["@type"] !== "Product" || !node.offers) return;
        var isKit = node["@id"] && node["@id"].indexOf("#kit") !== -1;
        var live = isKit ? kitLive : isLive;
        if (!live) return;
        var url = isKit ? cfg.kitAmazonUrl : cfg.amazonUrl;
        var price = isKit ? cfg.kitPrice : cfg.price;
        node.offers.availability = "https://schema.org/InStock";
        if (url) node.offers.url = url;
        if (price) {
          node.offers.price = price;
          node.offers.priceCurrency = cfg.currency || "CAD";
          node.offers.priceSpecification.price = price;
        }
      });
      block.textContent = JSON.stringify(data);
    } catch (e) { /* schema stays as authored */ }
  }

  /* ---- Smooth-scroll in-page links, respecting reduced motion ---- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    var id = a.getAttribute("href");
    if (id === "#" || id.length < 2) return;
    var target = document.querySelector(id);
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    target.setAttribute("tabindex", "-1");
    target.focus({ preventScroll: true });
    if (history.replaceState) history.replaceState(null, "", id);
    /* put the cursor in the email field when heading to the sign-up */
    if (id === "#signup") {
      var input = document.querySelector('#signup input[type="email"]');
      if (input) setTimeout(function () { input.focus({ preventScroll: true }); }, reduce ? 0 : 420);
    }
  });


  /* ---- Sticky mobile call to action: out of the way at the top
         of the page and while the sign-up form is on screen ---- */
  var bar = document.getElementById("mobileCta");
  if (bar && "IntersectionObserver" in window) {
    var watched = [document.querySelector(".hero"), document.getElementById("signup")].filter(Boolean);
    var visible = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        visible[en.target.id || "hero"] = en.isIntersecting;
      });
      var anyVisible = Object.keys(visible).some(function (k) { return visible[k]; });
      bar.setAttribute("data-hidden", anyVisible ? "true" : "false");
    }, { threshold: 0.18 });
    watched.forEach(function (el) { io.observe(el); });
  }


  /* ---- "What it's for" cards bulge in as they reach the screen ---- */
  var useList = document.getElementById("useList");
  if (useList) {
    var cards = Array.prototype.slice.call(useList.querySelectorAll(".use-card"));
    if ("IntersectionObserver" in window && cards.length) {
      useList.setAttribute("data-reveal", "on");   /* arms the hidden state */
      var cardIO = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          var i = cards.indexOf(en.target);
          en.target.style.animationDelay = (i % 3) * 70 + "ms";
          en.target.classList.add("is-in");
          cardIO.unobserve(en.target);
        });
      }, { threshold: 0.35, rootMargin: "0px 0px -8% 0px" });
      cards.forEach(function (c) { cardIO.observe(c); });
    }
  }

  /* ---- Footer year ---- */
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
