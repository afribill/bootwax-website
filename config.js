/* ============================================================
   bootwax.ca — SITE CONFIG
   Change the values here to flip the whole site from
   "coming soon" to "buy now". Nothing else needs editing.
   ============================================================ */

window.SITE_CONFIG = {

  /* ---- LAUNCH SWITCH -------------------------------------
     "coming-soon"  → buttons say "Get notified at launch"
                      and scroll to the email sign-up form.
     "live"         → buttons say "Buy on Amazon.ca"
                      and link to amazonUrl below.
     ------------------------------------------------------- */
  launchStatus: "coming-soon",

  /* ---- AMAZON ---------------------------------------------
     Paste the full Amazon.ca product URL once it's live.
     Keep the ?tag= / ref= parameters if you use them.
     -------------------------------------------------------- */
  amazonUrl: "https://www.amazon.ca/dp/REPLACE-WITH-ASIN",

  /* ---- PRICE ----------------------------------------------
     Shown in the hero and in the Product schema only once
     launchStatus is "live". Set to null to hide it entirely.
     -------------------------------------------------------- */
  price: "29.99",
  currency: "CAD",

  /* ---- KIT (second product, launching later) --------------- */
  kitStatus: "coming-soon",          // "coming-soon" | "live"
  kitAmazonUrl: "https://www.amazon.ca/dp/REPLACE-WITH-KIT-ASIN",
  kitPrice: "34.99",                 // shown once kitStatus is "live"

  /* ---- BUTTON LABELS --------------------------------------- */
  labels: {
    comingSoon: "Get notified at launch",
    live: "Buy on Amazon.ca",
    kitComingSoon: "Notify me",
    kitLive: "Buy the kit on Amazon.ca"
  },

  /* ---- MERCHANT DETAILS (Google Search structured data) -----
     Google flags a product listing as incomplete without these.
     Defaults below match Amazon.ca's standard terms, which is
     where the product is sold. Confirm both against your own
     Seller Central settings and adjust if they differ.
     ----------------------------------------------------------- */
  returnDays: 30,                    // Amazon.ca standard return window
  returnFeeFree: true,               // true = buyer pays nothing to return
  shippingCost: "0.00",              // delivery charge to the buyer
  handlingDays: [1, 2],              // business days to dispatch
  transitDays: [2, 5],               // business days in transit

  /* ---- CUSTOMER REVIEWS -------------------------------------
     Star ratings appear in Google only once this list holds real
     reviews from real customers. Add each as:

       { author: "First L.", rating: 5, date: "2027-01-15",
         title: "Short headline", body: "What they wrote." }

     Leave the list empty until you have genuine reviews. An empty
     list renders no review section and emits no rating markup,
     which is the correct and safe state before launch.
     ----------------------------------------------------------- */
  reviews: [],

  /* ---- LINKS ------------------------------------------------ */
  shopUrl:      "https://oakmerewoodcare.com",
  pinterestUrl: "https://pin.it/2ZcLnbKUu",
  email:        "hello@oakmerewoodcare.com"
};
