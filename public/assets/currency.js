"use strict";

const currencySwitch = document.querySelector("[data-currency-switch]");
const currencyStorageKey = "safarnama-currency";
// How many units of each currency equal one USD.
const currencyRates = {USD: 1, PKR: Number(currencySwitch.dataset.pkrRate), SAR: 3.75, JPY: 160.94};
const wholeAmount = new Intl.NumberFormat("en-US", {maximumFractionDigits: 0});
const centAmount = new Intl.NumberFormat("en-US", {minimumFractionDigits: 2, maximumFractionDigits: 2});
const defaultBudgetCurrency = document.querySelector("[data-default-currency] select[name=budget_currency]");
let budgetCurrencyEdited = false;
defaultBudgetCurrency?.addEventListener("change", () => { budgetCurrencyEdited = true; });

function preferredBrowserCurrency() {
  try {
    const savedCurrency = localStorage.getItem(currencyStorageKey);
    if (savedCurrency === "USD" || savedCurrency === "PKR") return savedCurrency;
  } catch {
    // The currency buttons still work on this page when storage is unavailable.
  }
  return currencySwitch.dataset.initialCurrency;
}
let displayCurrency = preferredBrowserCurrency();

function formatPrice(amount, currency, cents = false) {
  if (currency === "PKR") return `PKR ${wholeAmount.format(amount)}`;
  return `$${(cents ? centAmount : wholeAmount).format(amount)}`;
}

function formatUsdPrice(usd) {
  return formatPrice(usd * currencyRates[displayCurrency], displayCurrency);
}

function showPrices() {
  for (const price of document.querySelectorAll("[data-price-amount]")) {
    const {priceAmount, priceUnit = "USD", priceCents, priceSubtract, pricePrefix = "", publishedPrice} = price.dataset;
    const original = Number(priceAmount);
    const rate = currencyRates[displayCurrency] / currencyRates[priceUnit];
    let amount = original * rate;
    if (Number(priceSubtract)) {
      // The rounded guide allowance plus the rounded base must equal the trip total.
      amount = Math.round(amount) - Math.round(Number(priceSubtract) * rate);
    }
    const published = publishedPrice && priceUnit !== displayCurrency ? ` (${priceUnit} ${wholeAmount.format(original)} published)` : "";
    price.textContent = pricePrefix + formatPrice(amount, displayCurrency, priceCents === "true") + published;
  }
  for (const button of currencySwitch.querySelectorAll("[data-currency]")) {
    button.setAttribute("aria-pressed", String(button.dataset.currency === displayCurrency));
  }
  if (defaultBudgetCurrency && !budgetCurrencyEdited) {
    for (const option of defaultBudgetCurrency.options) option.defaultSelected = option.value === displayCurrency;
    defaultBudgetCurrency.value = displayCurrency;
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
