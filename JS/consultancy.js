"use strict";

const consultancyForm = document.querySelector("#consult-form");
const draftInstructions = consultancyForm.querySelector("[data-draft-instructions]");
const draftResult = consultancyForm.querySelector("[data-draft-result]");
const draftLink = consultancyForm.querySelector("[data-draft-link]");
const prepareButton = consultancyForm.querySelector("button[type=submit]");

async function prefillTrip() {
  const packageId = new URLSearchParams(window.location.search).get("package");
  if (!packageId || !/^[A-Z]{2}\d+$/.test(packageId)) return;

  try {
    // Use the details already written in the package's HTML.
    const response = await fetch(`/packages/${packageId}`, {signal: AbortSignal.timeout(4000)});
    if (!response.ok) return;

    const head = (await response.text()).split("</head>", 1)[0];
    const packagePage = new DOMParser().parseFromString(head, "text/html");
    const packageName = packagePage.title.replace(/ · Safarnama$/, "").trim();
    const packageCountry = packagePage.querySelector('meta[name="destination"]')?.content.trim();
    if (!packageName || !packageCountry) return;

    const selectedTrip = consultancyForm.querySelector("[data-selected-trip]");
    selectedTrip.querySelector("strong").textContent = packageName;
    selectedTrip.hidden = false;
    consultancyForm.elements.namedItem("package").value = packageName;
    const destinationInput = consultancyForm.elements.namedItem("destination");
    if (!destinationInput.value) destinationInput.value = packageCountry;
  } catch {
    // The visitor can still enter a destination if the package lookup fails.
  }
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
prefillTrip().finally(() => { prepareButton.disabled = false; });
