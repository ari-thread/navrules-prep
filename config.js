/* Nav Rules Field Prep settings. Never put secret API keys here. */
window.NR_CONFIG = {
  siteName: "Nav Rules Field Prep",
  price: 19,
  provider: "stripe",
  stripe: {
    checkoutUrl: "https://buy.stripe.com/eVqbJ23gy8374VCb6ncIE05",
    productId: "prod_Vu6nxVp6bgNE25",
    priceId: "price_1UsIZRIOhZqXcXBdrCeQIcra",
    paymentLinkId: "plink_1UsIaRIOhZqXcXBdAGlDA07k"
  },
  sections: {
    general: { name: "General & definitions", desc: "Rules 1-3: application, responsibility, and definitions" },
    steering: { name: "Steering & sailing", desc: "Rules 4-19: look-out, safe speed, narrow channels, meeting, crossing, overtaking, restricted visibility" },
    lights: { name: "Lights & shapes", desc: "Rules 20-31: navigation lights, day shapes, and Annex I" },
    sound: { name: "Sound & light signals", desc: "Rules 32-37: maneuvering signals, fog signals, distress signals" },
    inland: { name: "Inland-only rules", desc: "Inland Rules and Annex V provisions that differ from the International Rules" }
  },
  examQuestions: 50,
  examMinutes: 210,
  passPercent: 90
};
