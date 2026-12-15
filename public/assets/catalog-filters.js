"use strict";

const catalogFilterForm = document.querySelector("#filters");
const catalogFilterInputs = catalogFilterForm ? [...catalogFilterForm.querySelectorAll("input[type=checkbox]")] : [];
const catalogQuery = new URLSearchParams(location.search);
const activeCatalogFilters = new Map();

for (const input of catalogFilterInputs) {
  input.checked = catalogQuery.getAll(input.name).includes(input.value);
  if (input.name !== "country") activeCatalogFilters.set(input.name, new Set(catalogQuery.getAll(input.name)));
}
const knownCountries = new Set(catalogFilterInputs.filter(input => input.name === "country").map(input => input.value));
const matchingCountries = [...new Set(catalogQuery.getAll("country"))].filter(country => knownCountries.has(country));
activeCatalogFilters.set("country", new Set(matchingCountries));

function matchesCatalogFilters(card) {
  const days = Number(card.dataset.days);
  const length = days <= 7 ? "short" : days <= 14 ? "medium" : "long";
  for (const [name, selected] of activeCatalogFilters) {
    if (!selected.size) continue;
    const value = card.dataset[name];
    const options = name === "days" ? [length] : name === "country" ? [value] : value.split(" ");
    if (!options.some(option => selected.has(option))) return false;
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
  const country = matchingCountries.length === 1 ? matchingCountries[0] : "";
  const countryLabel = document.querySelector("[data-filter-country]");
  const heading = document.querySelector(".catalog-heading");
  const cover = [...heading.querySelectorAll("[data-country-cover]")].find(template => template.dataset.countryCover === country);
  if (cover) {
    countryLabel.textContent = country;
    countryLabel.hidden = false;
    heading.append(cover.content.cloneNode(true));
  }

  const dailyEstimates = new Map();
  const cards = document.querySelectorAll("[data-catalog-results] [data-package-id]");
  for (const card of cards) {
    if (card.dataset.country !== country) continue;
    const tier = card.dataset.budget;
    const estimates = dailyEstimates.get(tier) || [];
    estimates.push(Number(card.dataset.landUsd) / Number(card.dataset.days));
    dailyEstimates.set(tier, estimates);
  }

  const budgetLegend = catalogFilterForm.querySelector("[data-budget-label]");
  const chips = document.querySelector("[data-filter-chips]");

  function showFilterDetails() {
    budgetLegend.textContent = country && displayCurrency === "PKR" ? "Budget (PKR)" : "Budget";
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
    for (const name of ["country", "tour", "group", "days", "theme", "pace", "budget"]) {
      for (const selected of activeCatalogFilters.get(name)) {
        const input = catalogFilterInputs.find(option => option.name === name && option.value === selected);
        if (!input) continue;
        let label = input.nextElementSibling.firstChild.textContent.trim();
        const estimates = name === "budget" && dailyEstimates.get(selected);
        if (estimates) {
          label += ` · ${formatUsdPrice(Math.min(...estimates))} to ${formatUsdPrice(Math.max(...estimates))} per day`;
        }
        const chip = document.createElement("a");
        chip.className = "tag remove";
        chip.href = filterRemovalLink(name, selected);
        chip.setAttribute("aria-label", `Remove ${label}`);
        const close = document.createElement("span");
        close.textContent = "×";
        close.setAttribute("aria-hidden", "true");
        chip.append(`${label} `, close);
        chips.append(chip);
      }
    }
    chips.hidden = !chips.childElementCount;
  }

  document.addEventListener("safarnama-currency-change", showFilterDetails);
  showFilterDetails();
}
