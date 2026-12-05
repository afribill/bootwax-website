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


  /* ---- Customer reviews -------------------------------------
     Renders the review section and adds Review + AggregateRating
     to the Product schema, but only when cfg.reviews holds real
     entries. Empty list: nothing renders, no rating markup. ---- */
  var reviews = Array.isArray(cfg.reviews) ? cfg.reviews.filter(function (r) {
    return r && r.rating > 0 && r.author && r.body;
  }) : [];

  function starRow(n) {
    var full = Math.round(n), out = "";
    for (var i = 1; i <= 5; i++) out += (i <= full ? "\u2605" : "\u2606");
    return out;
  }

  if (reviews.length) {
    var total = reviews.reduce(function (a, r) { return a + Number(r.rating); }, 0);
    var avg = Math.round((total / reviews.length) * 10) / 10;

    var sec = document.getElementById("reviews");
    if (sec) {
      sec.hidden = false;
      var starsEl = sec.querySelector(".stars");
      var textEl = sec.querySelector(".rating-text");
      var listEl = sec.querySelector(".review-list");
      if (starsEl) starsEl.textContent = starRow(avg);
      if (textEl) {
        textEl.textContent = avg + " out of 5 \u00b7 " + reviews.length +
          (reviews.length === 1 ? " review" : " reviews");
      }
      if (listEl) {
        listEl.innerHTML = "";
        reviews.forEach(function (r) {
          var li = document.createElement("li");
          li.className = "review";
          var head = document.createElement("div");
          head.className = "review-head";
          var st = document.createElement("span");
          st.className = "review-stars";
          st.textContent = starRow(r.rating);
          st.setAttribute("aria-label", r.rating + " out of 5 stars");
          var au = document.createElement("span");
          au.className = "review-author";
          au.textContent = r.author;
          head.appendChild(st); head.appendChild(au);
          if (r.date) {
            var dt = document.createElement("span");
            dt.className = "review-date";
            dt.textContent = r.date;
            head.appendChild(dt);
          }
          li.appendChild(head);
          if (r.title) {
            var h3 = document.createElement("h3");
            h3.className = "review-title";
            h3.textContent = r.title;
            li.appendChild(h3);
          }
          var bp = document.createElement("p");
          bp.className = "review-body";
          bp.textContent = r.body;
          li.appendChild(bp);
          listEl.appendChild(li);
        });
      }
    }

    try {
      var rBlock = document.querySelector('script[type="application/ld+json"]');
      var rData = JSON.parse(rBlock.textContent);
      (rData["@graph"] || []).forEach(function (node) {
        if (node["@type"] !== "Product") return;
        if (node["@id"] && node["@id"].indexOf("#kit") !== -1) return; /* wax only */
        node.aggregateRating = {
          "@type": "AggregateRating",
          "ratingValue": avg,
          "reviewCount": reviews.length,
          "bestRating": 5,
          "worstRating": 1
        };
        node.review = reviews.map(function (r) {
          return {
            "@type": "Review",
            "name": r.title || "Customer review",
            "reviewBody": r.body,
            "datePublished": r.date || undefined,
            "author": { "@type": "Person", "name": r.author },
            "reviewRating": {
              "@type": "Rating",
              "ratingValue": r.rating,
              "bestRating": 5,
              "worstRating": 1
            }
          };
        });
      });
      rBlock.textContent = JSON.stringify(rData);
    } catch (e) { /* schema stays as authored */ }
  }

  /* ---- Footer year ---- */
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
