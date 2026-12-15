"use strict";

const feedback = document.querySelector("#feedback");
let feedbackTimer;

function announce(message) {
  feedback.textContent = message;
  feedback.hidden = false;
  window.clearTimeout(feedbackTimer);
  feedbackTimer = window.setTimeout(() => { feedback.hidden = true; }, 6500);
}

// Liked trips are saved on this device.
const likeStorageKey = "safarnama-likes";
const likeButtons = document.querySelectorAll("[data-like]");
let likedPackageIds = new Set();
try {
  const savedIds = JSON.parse(localStorage.getItem(likeStorageKey) || "[]");
  if (Array.isArray(savedIds)) likedPackageIds = new Set(savedIds);
} catch {
  // The buttons still work on this page when browser storage is unavailable.
}

const savedTripsButton = document.querySelector("[data-saved-only]");
const packageCountLabel = document.querySelector("[data-result-count]");
const noSavedTripsMessage = document.querySelector("[data-no-saved]");
const noMatchesMessage = document.querySelector("[data-no-matches]");
const resultCards = document.querySelectorAll("[data-catalog-results] [data-package-id]");
let showOnlySavedTrips = false;

function updateCatalogResults() {
  if (!savedTripsButton) return;
  let visibleCount = 0;
  for (const card of resultCards) {
    const isSaved = likedPackageIds.has(card.dataset.packageId);
    const showCard = matchesCatalogFilters(card) && (!showOnlySavedTrips || isSaved);
    card.hidden = !showCard;
    if (showCard) visibleCount += 1;
  }
  savedTripsButton.setAttribute("aria-pressed", String(showOnlySavedTrips));
  packageCountLabel.textContent = `${visibleCount} ${visibleCount === 1 ? "package" : "packages"}`;
  noSavedTripsMessage.hidden = !showOnlySavedTrips || visibleCount !== 0;
  if (noMatchesMessage) noMatchesMessage.hidden = showOnlySavedTrips || visibleCount !== 0;
}

if (savedTripsButton) {
  savedTripsButton.hidden = false;
  savedTripsButton.addEventListener("click", () => {
    showOnlySavedTrips = !showOnlySavedTrips;
    updateCatalogResults();
  });
  updateCatalogResults();
}

function updateLikeButtons() {
  for (const button of likeButtons) {
    const selected = likedPackageIds.has(button.dataset.like);
    button.setAttribute("aria-pressed", String(selected));
    button.firstElementChild.textContent = selected ? "♥" : "♡";
    button.lastElementChild.textContent = selected ? "Liked" : "Like";
  }
}

for (const button of likeButtons) {
  button.addEventListener("click", () => {
    const packageId = button.dataset.like;
    if (likedPackageIds.has(packageId)) likedPackageIds.delete(packageId);
    else likedPackageIds.add(packageId);
    try {
      localStorage.setItem(likeStorageKey, JSON.stringify([...likedPackageIds]));
    } catch {
      // Stay usable in browsers that restrict storage.
    }
    updateLikeButtons();
    updateCatalogResults();
    if (showOnlySavedTrips && button.closest("[data-package-id]")?.hidden) savedTripsButton.focus();
  });
}
updateLikeButtons();

// Printing uses the browser and the print styles in style.css.
const printTrip = document.querySelector("[data-print-trip]");
if (printTrip) {
  printTrip.hidden = false;
  printTrip.addEventListener("click", () => window.print());
}

// Use the device's share menu when available, then offer a way to copy the link.
for (const button of document.querySelectorAll("[data-share]")) {
  button.addEventListener("click", async () => {
    const url = new URL(button.dataset.share, window.location.origin).href;
    if (navigator.share) {
      try {
        await navigator.share({title: "Safarnama package", url});
        return;
      } catch (error) {
        if (error.name === "AbortError") return;
      }
    }
    try {
      await navigator.clipboard.writeText(url);
      announce("Link copied");
    } catch {
      window.prompt("Copy this package link", url);
    }
  });
}

// Check the file size while the visitor can still choose a replacement.
const blogForm = document.querySelector("#blog-form");
if (blogForm) {
  const photoInput = blogForm.elements.photos;
  const sizeWarning = blogForm.querySelector("[data-form-error]");
  const maximumPhotoBytes = 1_000_000;
  photoInput.addEventListener("change", () => {
    const selectedPhoto = photoInput.files[0];
    const isTooLarge = selectedPhoto && selectedPhoto.size > maximumPhotoBytes;
    const message = isTooLarge ? "This image is too large. Choose an image that is 1 MB or smaller." : "";
    photoInput.setCustomValidity(message);
    sizeWarning.textContent = message;
    sizeWarning.hidden = !isTooLarge;
  });
}
