/* Part 107 Field Prep settings. Never put secret API keys here. */
window.P107_CONFIG = {
  siteName: "Part 107 Field Prep",
  // Site origin lives in site.config.json and is written into pages by set_site_url.py.
  price: 15,
  provider: "stripe",
  stripe: {
    checkoutUrl: "https://buy.stripe.com/fZu3cw4kC1EJco4carcIE03",
    productId: "prod_VtvhnvxhBKp4to",
    priceId: "price_1Us7qBIOhZqXcXBdN0gkO8gP",
    paymentLinkId: "plink_1Us7qFIOhZqXcXBdn1lbrZOf"
  },
  sections: {
    regulations: { name: "Regulations", desc: "Part 107 general provisions, operating rules, certification, registration, and waivers" },
    overpeople: { name: "Operations over people", desc: "107.39 and Categories 1-4, open-air assemblies, and moving vehicles" },
    recurrent: { name: "Recurrent training", desc: "24-calendar-month recency and the online recurrent courses" },
    remoteid: { name: "Remote ID", desc: "Part 89: standard Remote ID, broadcast modules, and FRIAs" },
    airspace: { name: "Airspace & charts", desc: "Airspace classes, special use airspace, LAANC authorizations, and sectional chart reading" },
    weather: { name: "Weather", desc: "METARs, TAFs, other weather sources, density altitude, and weather hazards" },
    loading: { name: "Loading & performance", desc: "Weight, center of gravity, load factor, and performance" },
    operations: { name: "Operations & human factors", desc: "Emergencies, CRM, radio, ADM, physiology, airport operations, and maintenance" }
  },
  examQuestions: 60,
  examMinutes: 120,
  passPercent: 70
};
