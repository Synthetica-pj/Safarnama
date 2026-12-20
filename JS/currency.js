"use strict";

// The site shows prices in two currencies only: USD and PKR.
// To change the exchange rate, change this one number:
const PKR_PER_USD = 276.4990;

const currencySwitch = document.querySelector("[data-currency-switch]");
const currencyStorageKey = "safarnama-currency";
const wholeNumberFormat = new Intl.NumberFormat("en-US", {maximumFractionDigits: 0});
const twoDecimalFormat = new Intl.NumberFormat("en-US", {minimumFractionDigits: 2, maximumFractionDigits: 2});
const budgetCurrencySelect = document.querySelector("[data-default-currency] select[name=budget_currency]");
let visitorChoseBudgetCurrency = false;
budgetCurrencySelect?.addEventListener("change", () => { visitorChoseBudgetCurrency = true; });

// Read the visitor's last choice (USD or PKR). USD is the default.
function preferredBrowserCurrency() {
  try {
    const savedCurrency = localStorage.getItem(currencyStorageKey);
    if (savedCurrency === "USD" || savedCurrency === "PKR") return savedCurrency;
  } catch {
    // Saving is not available, so we simply use USD.
  }
  return "USD";
}
let displayCurrency = preferredBrowserCurrency();

// Turn a USD amount into the currency being displayed.
function convertUsd(usd) {
  if (displayCurrency === "PKR") return usd * PKR_PER_USD;
  return usd;
}

// Turn a number into text such as "$1,176" or "PKR 325,000".
function formatPrice(amount, showCents = false) {
  if (displayCurrency === "PKR") return `PKR ${wholeNumberFormat.format(amount)}`;
  const numberFormat = showCents ? twoDecimalFormat : wholeNumberFormat;
  return `$${numberFormat.format(amount)}`;
}

// Used by the catalog filters: takes USD, returns text in the chosen currency.
function formatUsdPrice(usd) {
  return formatPrice(convertUsd(usd));
}

// Update every price on the page. Prices are written in the HTML in USD.
function showPrices() {
  for (const price of document.querySelectorAll("[data-price-amount]")) {
    const {priceAmount, priceCents, priceSubtract, pricePrefix = ""} = price.dataset;
    let amount = convertUsd(Number(priceAmount));
    if (Number(priceSubtract)) {
      // Guide allowance = rounded total minus rounded base, so the numbers add up.
      amount = Math.round(amount) - Math.round(convertUsd(Number(priceSubtract)));
    }
    price.textContent = pricePrefix + formatPrice(amount, priceCents === "true");
  }
  for (const button of currencySwitch.querySelectorAll("[data-currency]")) {
    button.setAttribute("aria-pressed", String(button.dataset.currency === displayCurrency));
  }
  if (budgetCurrencySelect && !visitorChoseBudgetCurrency) {
    budgetCurrencySelect.value = displayCurrency;
  }
}

// When a visitor clicks the USD or PKR button, remember it and update the prices.
for (const button of currencySwitch.querySelectorAll("[data-currency]")) {
  button.addEventListener("click", () => {
    displayCurrency = button.dataset.currency;
    try {
      localStorage.setItem(currencyStorageKey, displayCurrency);
    } catch {
      // Switching still works until the visitor leaves this page.
    }
    showPrices();
    document.dispatchEvent(new Event("safarnama-currency-change"));
  });
}

// A page restored with the Back button may show old prices, so refresh them.
window.addEventListener("pageshow", event => {
  if (!event.persisted) return;
  displayCurrency = preferredBrowserCurrency();
  showPrices();
  document.dispatchEvent(new Event("safarnama-currency-change"));
});
showPrices();
