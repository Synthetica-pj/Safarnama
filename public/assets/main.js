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

const savedToggle = document.querySelector("[data-saved-only]");
const catalogResults = document.querySelector("[data-catalog-results]");
const resultCount = document.querySelector("[data-result-count]");
const noLikedTrips = document.querySelector("[data-no-saved]");
const noMatches = document.querySelector("[data-no-matches]");
const resultCards = catalogResults?.querySelectorAll("[data-package-id]");
let savedOnly = false;

function updateCatalogResults() {
  if (!savedToggle) return;
  let visibleCount = 0;
  for (const card of resultCards) {
    card.hidden = !matchesCatalogFilters(card) || (savedOnly && !likedPackageIds.has(card.dataset.packageId));
    if (!card.hidden) visibleCount += 1;
  }
  savedToggle.setAttribute("aria-pressed", String(savedOnly));
  resultCount.textContent = `${visibleCount} ${visibleCount === 1 ? "package" : "packages"}`;
  noLikedTrips.hidden = !savedOnly || visibleCount !== 0;
  if (noMatches) noMatches.hidden = savedOnly || visibleCount !== 0;
}

if (savedToggle) {
  savedToggle.hidden = false;
  savedToggle.addEventListener("click", () => {
    savedOnly = !savedOnly;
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
    if (savedOnly && button.closest("[data-package-id]")?.hidden) savedToggle.focus();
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

// Large blog photos are compressed before the normal HTML form submits.
const maxUploadBytes = 1_000_000;
const maxResizeEdge = 1300;
const resizeThresholdBytes = 990_000;
const blogForm = document.querySelector("#blog-form");
if (blogForm) blogForm.addEventListener("submit", prepareBlogPhotos);

async function resizedPhoto(file) {
  if (file.size < resizeThresholdBytes) return file;
  const image = await createImageBitmap(file);
  const scale = Math.min(1, maxResizeEdge / Math.max(image.width, image.height));
  const canvas = document.createElement("canvas");
  canvas.width = Math.max(1, Math.round(image.width * scale));
  canvas.height = Math.max(1, Math.round(image.height * scale));
  const context = canvas.getContext("2d");
  context.fillStyle = "#fff";
  context.fillRect(0, 0, canvas.width, canvas.height);
  context.drawImage(image, 0, 0, canvas.width, canvas.height);
  image.close();
  const compressed = await new Promise(resolve => canvas.toBlob(resolve, "image/jpeg", .78));
  if (!compressed || compressed.size > maxUploadBytes) throw new Error("Choose smaller photos.");
  return new File([compressed], file.name.replace(/\.[^.]+$/, "") + ".jpg", {type: "image/jpeg"});
}

async function prepareBlogPhotos(event) {
  const form = event.currentTarget;
  const input = form.elements.photos;
  const files = Array.from(input.files);
  const error = form.querySelector("[data-form-error]");
  error.hidden = true;
  if (files.length < 1 || files.length > 3 || files.some(file => !["image/jpeg", "image/png"].includes(file.type))) {
    event.preventDefault();
    error.textContent = "Choose one to three JPG or PNG photos.";
    error.hidden = false;
    return;
  }
  if (files.every(file => file.size <= maxUploadBytes)) return;
  event.preventDefault();
  const submit = form.querySelector("button");
  submit.disabled = true;
  try {
    const resizedFiles = await Promise.all(files.map(resizedPhoto));
    const uploadFiles = new DataTransfer();
    for (const file of resizedFiles) uploadFiles.items.add(file);
    input.files = uploadFiles.files;
    submit.disabled = false;
    form.requestSubmit();
  } catch {
    submit.disabled = false;
    error.textContent = "These photos could not be resized. Choose photos under 1 MB each.";
    error.hidden = false;
  }
}
