"use strict";

const currencySwitch = document.querySelector("[data-currency-switch]");
const currencyStorageKey = "safarnama-currency";
// How many units of each currency equal one USD.
const currencyRates = {USD: 1, PKR: 276.4990, SAR: 3.75, JPY: 160.94};
const wholeNumberFormat = new Intl.NumberFormat("en-US", {maximumFractionDigits: 0});
const twoDecimalFormat = new Intl.NumberFormat("en-US", {minimumFractionDigits: 2, maximumFractionDigits: 2});
const budgetCurrencySelect = document.querySelector("[data-default-currency] select[name=budget_currency]");
let visitorChoseBudgetCurrency = false;
budgetCurrencySelect?.addEventListener("change", () => { visitorChoseBudgetCurrency = true; });

function preferredBrowserCurrency() {
  try {
    const savedCurrency = localStorage.getItem(currencyStorageKey);
    if (savedCurrency === "USD" || savedCurrency === "PKR") return savedCurrency;
  } catch {
    // The currency buttons still work on this page when storage is unavailable.
  }
  return "USD";
}
let displayCurrency = preferredBrowserCurrency();

function formatPrice(amount, currency, showCents = false) {
  if (currency === "PKR") return `PKR ${wholeNumberFormat.format(amount)}`;
  const numberFormat = showCents ? twoDecimalFormat : wholeNumberFormat;
  return `$${numberFormat.format(amount)}`;
}

function formatUsdPrice(usd) {
  return formatPrice(usd * currencyRates[displayCurrency], displayCurrency);
}

function showPrices() {
  for (const price of document.querySelectorAll("[data-price-amount]")) {
    const {priceAmount, priceUnit = "USD", priceCents, priceSubtract, pricePrefix = "", publishedPrice} = price.dataset;
    const publishedAmount = Number(priceAmount);
    const conversionRate = currencyRates[displayCurrency] / currencyRates[priceUnit];
    let convertedAmount = publishedAmount * conversionRate;
    if (Number(priceSubtract)) {
      // The rounded guide allowance plus the rounded base must equal the trip total.
      convertedAmount = Math.round(convertedAmount) - Math.round(Number(priceSubtract) * conversionRate);
    }
    const publishedNote = publishedPrice && priceUnit !== displayCurrency
      ? ` (${priceUnit} ${wholeNumberFormat.format(publishedAmount)} published)`
      : "";
    price.textContent = pricePrefix + formatPrice(convertedAmount, displayCurrency, priceCents === "true") + publishedNote;
  }
  for (const button of currencySwitch.querySelectorAll("[data-currency]")) {
    button.setAttribute("aria-pressed", String(button.dataset.currency === displayCurrency));
  }
  if (budgetCurrencySelect && !visitorChoseBudgetCurrency) {
    for (const option of budgetCurrencySelect.options) option.defaultSelected = option.value === displayCurrency;
    budgetCurrencySelect.value = displayCurrency;
  }
}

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
// A page restored by Back may have been cached before the last currency change.
window.addEventListener("pageshow", event => {
  if (!event.persisted) return;
  displayCurrency = preferredBrowserCurrency();
  showPrices();
  document.dispatchEvent(new Event("safarnama-currency-change"));
});
showPrices();
