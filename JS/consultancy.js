"use strict";

const consultancyForm = document.querySelector("#consult-form");
const draftInstructions = consultancyForm.querySelector("[data-draft-instructions]");
const draftResult = consultancyForm.querySelector("[data-draft-result]");
const draftLink = consultancyForm.querySelector("[data-draft-link]");

// "Plan this trip" links carry the trip name and country in the address.
const tripDetails = new URLSearchParams(location.search);
const packageName = tripDetails.get("package");
if (packageName) {
  const selectedTrip = consultancyForm.querySelector("[data-selected-trip]");
  selectedTrip.querySelector("strong").textContent = packageName;
  selectedTrip.hidden = false;
  consultancyForm.elements.namedItem("package").value = packageName;
  consultancyForm.elements.namedItem("destination").value = tripDetails.get("destination") || "";
}

function clearDraft() {
  draftLink.removeAttribute("href");
  draftResult.hidden = true;
  draftInstructions.hidden = false;
}

consultancyForm.addEventListener("submit", event => {
  event.preventDefault();
  const budgetCurrency = consultancyForm.elements.namedItem("budget_currency").value;
  const draftLines = [];
  for (const field of consultancyForm.querySelectorAll("[data-draft-label]")) {
    const value = field.value.trim();
    if (!value) continue;
    const currencyPrefix = field.name === "budget" && budgetCurrency ? `${budgetCurrency} ` : "";
    draftLines.push(`${field.dataset.draftLabel}: ${currencyPrefix}${value}`);
  }
  const body = draftLines.join("\r\n");
  const {recipient, subject} = consultancyForm.dataset;
  draftLink.href = `mailto:${recipient}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  draftInstructions.hidden = true;
  draftResult.hidden = false;
  draftLink.focus();
});

consultancyForm.addEventListener("input", clearDraft);
document.addEventListener("safarnama-currency-change", clearDraft);
consultancyForm.querySelector("button[type=submit]").disabled = false;
