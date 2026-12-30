(function () {
  "use strict";
  const L = window.EPA_LICENSE;
  const C = window.EPA_CORE;
  const CFG = window.NR_CONFIG;
  const STORE = "navrules-field-prep-v1";
  const heading = document.getElementById("unlock-heading");
  const status = document.getElementById("unlock-status");
  const section = document.getElementById("session-section");
  const input = document.getElementById("restore-code");
  const label = document.getElementById("restore-label");
  const buy = document.getElementById("buy-link");

  function readState() {
    const raw = localStorage.getItem(STORE);
    if (!raw) return C.initialState();
    const data = JSON.parse(raw);
    if (!data || typeof data !== "object" || Array.isArray(data)) return C.initialState();
    return data;
  }

  function display(lic, message) {
    const active = L.storedLicenseValid(lic, CFG, location);
    heading.textContent = active ? "Nav Rules Pro is unlocked" : "Unlock Nav Rules Pro";
    status.textContent = message || (active ? "Your Nav Rules Pro access is saved in this browser." : "Return here from Stripe after purchasing Nav Rules Pro, or restore a previous purchase.");
    section.hidden = false;
    input.value = active && lic.provider === "stripe" ? lic.key : "";
    label.textContent = active && lic.provider === "stripe" ? "Your checkout session code" : "Checkout session code or return link";
    const checkout = L.safeUrl(CFG.stripe.checkoutUrl);
    buy.hidden = active || !checkout;
    if (checkout) buy.href = checkout;
    buy.textContent = "Buy Nav Rules Pro for $" + CFG.price;
  }

  async function activate(code) {
    const res = await L.verify(code, CFG);
    if (!res.ok) {
      let existing = null;
      try { existing = readState().license; } catch (_) { /* keep error visible */ }
      display(existing, res.message);
      return;
    }
    try {
      const data = readState();
      data.license = res.license;
      localStorage.setItem(STORE, JSON.stringify(data));
      display(data.license, "Thank you. Nav Rules Pro is now unlocked in this browser.");
      try {
        const url = new URL(location.href);
        url.searchParams.delete("session_id");
        history.replaceState(null, "", url.pathname + url.search + url.hash);
      } catch (_) { /* activation already saved */ }
    } catch (_) {
      display(null, "This browser could not save your Pro access. Enable browser storage and try again.");
      input.value = res.license.key;
    }
  }

  document.getElementById("restore-form").addEventListener("submit", e => {
    e.preventDefault();
    activate(input.value);
  });

  const params = new URLSearchParams(location.search);
  if (params.has("session_id")) {
    const id = params.get("session_id");
    if (/^cs_[A-Za-z0-9_]+$/.test(id)) activate(id);
    else {
      let lic = null;
      try { lic = readState().license; } catch (_) { /* show error */ }
      display(lic, "No valid checkout session was found. This link did not unlock Nav Rules Pro.");
    }
  } else {
    let lic = null;
    try { lic = readState().license; } catch (_) { /* show restore form */ }
    display(lic);
  }
})();
