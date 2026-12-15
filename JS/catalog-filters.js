"use strict";

const catalogFilterForm = document.querySelector("#filters");
const filterCheckboxes = catalogFilterForm ? [...catalogFilterForm.querySelectorAll("input[type=checkbox]")] : [];
const catalogQuery = new URLSearchParams(location.search);
const filterNames = ["country", "tour", "group", "days", "theme", "pace", "budget"];
const selectedFilters = new Map();

for (const name of filterNames) {
  selectedFilters.set(name, new Set(catalogQuery.getAll(name)));
}
for (const checkbox of filterCheckboxes) {
  checkbox.checked = selectedFilters.get(checkbox.name).has(checkbox.value);
}
const knownCountries = new Set(filterCheckboxes.filter(checkbox => checkbox.name === "country").map(checkbox => checkbox.value));
const matchingCountries = [...selectedFilters.get("country")].filter(country => knownCountries.has(country));
selectedFilters.set("country", new Set(matchingCountries));

function matchesCatalogFilters(card) {
  const days = Number(card.dataset.days);
  let tripLength = "long";
  if (days <= 7) tripLength = "short";
  else if (days <= 14) tripLength = "medium";

  // Each filter group must match. Within a group, any selected value can match.
  for (const [name, selectedValues] of selectedFilters) {
    if (!selectedValues.size) continue;
    const cardValue = name === "days" ? tripLength : card.dataset[name];
    const cardOptions = name === "country" ? [cardValue] : cardValue.split(" ");
    if (!cardOptions.some(option => selectedValues.has(option))) return false;
  }
  return true;
}

function filterRemovalLink(name, value) {
  // Keep the other selections so the new URL can be shared or bookmarked.
  const params = new URLSearchParams();
  for (const [key, item] of catalogQuery) {
    if (key !== name || item !== value) params.append(key, item);
  }
  return `/packages?${params}`;
}

if (catalogFilterForm) {
  const selectedCountry = matchingCountries.length === 1 ? matchingCountries[0] : "";
  const countryLabel = document.querySelector("[data-filter-country]");
  const heading = document.querySelector(".catalog-heading");
  const cover = [...heading.querySelectorAll("[data-country-cover]")].find(
    template => template.dataset.countryCover === selectedCountry
  );
  if (cover) {
    countryLabel.textContent = selectedCountry;
    countryLabel.hidden = false;
    heading.append(cover.content.cloneNode(true));
  }

  const dailyEstimates = new Map();
  const cards = document.querySelectorAll("[data-catalog-results] [data-package-id]");
  for (const card of cards) {
    if (card.dataset.country !== selectedCountry) continue;
    const tier = card.dataset.budget;
    const estimates = dailyEstimates.get(tier) || [];
    estimates.push(Number(card.dataset.landUsd) / Number(card.dataset.days));
    dailyEstimates.set(tier, estimates);
  }

  const budgetLegend = catalogFilterForm.querySelector("[data-budget-label]");
  const chips = document.querySelector("[data-filter-chips]");
  const chipTemplate = document.querySelector("#filter-chip-template");

  function showFilterDetails() {
    budgetLegend.textContent = selectedCountry && displayCurrency === "PKR" ? "Budget (PKR)" : "Budget";
    for (const range of catalogFilterForm.querySelectorAll("[data-budget-range]")) {
      const estimates = dailyEstimates.get(range.dataset.budgetRange);
      range.hidden = !estimates;
      if (!estimates) continue;
      const low = formatUsdPrice(Math.min(...estimates));
      const high = formatUsdPrice(Math.max(...estimates));
      range.textContent = displayCurrency === "PKR" ? `${low.slice(4)}–${high.slice(4)}` : `${low}–${high.slice(1)}`;
    }

    chips.replaceChildren();
    // The chips reflect the URL even when the visitor is editing the form.
    for (const name of filterNames) {
      for (const selected of selectedFilters.get(name)) {
        const input = filterCheckboxes.find(option => option.name === name && option.value === selected);
        if (!input) continue;
        let label = input.nextElementSibling.firstChild.textContent.trim();
        const estimates = name === "budget" && dailyEstimates.get(selected);
        if (estimates) {
          label += ` · ${formatUsdPrice(Math.min(...estimates))} to ${formatUsdPrice(Math.max(...estimates))} per day`;
        }
        const chip = chipTemplate.content.firstElementChild.cloneNode(true);
        chip.href = filterRemovalLink(name, selected);
        chip.setAttribute("aria-label", `Remove ${label}`);
        chip.querySelector("[data-filter-chip-label]").textContent = label;
        chips.append(chip);
      }
    }
    chips.hidden = !chips.childElementCount;
  }

  document.addEventListener("safarnama-currency-change", showFilterDetails);
  showFilterDetails();
}
