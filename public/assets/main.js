"use strict";

const feedback = document.querySelector("#feedback");
let feedbackTimer;

function announce(message) {
  feedback.textContent = message;
  feedback.hidden = false;
  window.clearTimeout(feedbackTimer);
  feedbackTimer = window.setTimeout(() => { feedback.hidden = true; }, 6500);
}

let likes = new Set();
try {
  const saved = JSON.parse(localStorage.getItem("safarnama-likes") || "[]");
  if (Array.isArray(saved)) likes = new Set(saved);
} catch {
  // The buttons still work on this page when browser storage is unavailable.
}

const savedToggle = document.querySelector("[data-saved-only]");
const catalogResults = document.querySelector("[data-catalog-results]");
const resultCount = document.querySelector("[data-result-count]");
const noSaved = document.querySelector("[data-no-saved]");
const noMatch = catalogResults?.querySelector(".empty:not([data-no-saved])");
const resultCards = catalogResults?.querySelectorAll("[data-package-id]");
let savedOnly = false;

function renderSavedTrips() {
  if (!savedToggle) return;
  let visible = 0;
  for (const card of resultCards) {
    card.hidden = savedOnly && !likes.has(card.dataset.packageId);
    if (!card.hidden) visible += 1;
  }
  savedToggle.setAttribute("aria-pressed", String(savedOnly));
  resultCount.textContent = `${visible} ${visible === 1 ? "package" : "packages"}`;
  noSaved.hidden = !savedOnly || visible !== 0;
  if (noMatch) noMatch.hidden = savedOnly;
}

if (savedToggle) {
  savedToggle.hidden = false;
  savedToggle.addEventListener("click", () => {
    savedOnly = !savedOnly;
    renderSavedTrips();
  });
}

function renderLikes() {
  for (const button of document.querySelectorAll("[data-like]")) {
    const selected = likes.has(button.dataset.like);
    button.setAttribute("aria-pressed", String(selected));
    button.firstElementChild.textContent = selected ? "♥" : "♡";
    button.lastElementChild.textContent = selected ? "Liked" : "Like";
  }
}

for (const button of document.querySelectorAll("[data-like]")) {
  button.addEventListener("click", () => {
    const id = button.dataset.like;
    if (likes.has(id)) likes.delete(id);
    else likes.add(id);
    try {
      localStorage.setItem("safarnama-likes", JSON.stringify([...likes]));
    } catch {
      // Stay usable in browsers that restrict storage.
    }
    renderLikes();
    renderSavedTrips();
    if (savedOnly && button.closest("[data-package-id]")?.hidden) savedToggle.focus();
  });
}
renderLikes();

const printTrip = document.querySelector("[data-print-trip]");
if (printTrip) {
  printTrip.hidden = false;
  printTrip.addEventListener("click", () => window.print());
}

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

const filterCountry = document.querySelector("#filters select[name=country]");
if (filterCountry) {
  filterCountry.addEventListener("change", () => filterCountry.form.requestSubmit());
}

const blogForm = document.querySelector("#blog-form");
if (blogForm) blogForm.addEventListener("submit", publishBlog);

async function resizedPhoto(file) {
  if (file.size < 990_000) return file;
  const image = await createImageBitmap(file);
  const ratio = Math.min(1, 1300 / Math.max(image.width, image.height));
  const canvas = document.createElement("canvas");
  canvas.width = Math.max(1, Math.round(image.width * ratio));
  canvas.height = Math.max(1, Math.round(image.height * ratio));
  const context = canvas.getContext("2d");
  context.fillStyle = "#fff";
  context.fillRect(0, 0, canvas.width, canvas.height);
  context.drawImage(image, 0, 0, canvas.width, canvas.height);
  image.close();
  const compressed = await new Promise(resolve => canvas.toBlob(resolve, "image/jpeg", .78));
  if (!compressed || compressed.size > 1_000_000) throw new Error("Choose smaller photos.");
  return new File([compressed], file.name.replace(/\.[^.]+$/, "") + ".jpg", {type: "image/jpeg"});
}

async function publishBlog(event) {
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
  if (files.every(file => file.size <= 1_000_000)) return;
  event.preventDefault();
  const submit = form.querySelector("button");
  submit.disabled = true;
  try {
    const smaller = await Promise.all(files.map(resizedPhoto));
    const list = new DataTransfer();
    for (const file of smaller) list.items.add(file);
    input.files = list.files;
    submit.disabled = false;
    form.requestSubmit();
  } catch {
    submit.disabled = false;
    error.textContent = "These photos could not be resized. Choose photos under 1 MB each.";
    error.hidden = false;
  }
}

const consultancy = document.querySelector("#consult-form");
if (consultancy && consultancy.getAttribute("action").startsWith("https://formspree.io/")) {
  consultancy.addEventListener("submit", async event => {
    event.preventDefault();
    const button = consultancy.querySelector("button");
    const status = consultancy.querySelector("[data-consult-status]");
    button.disabled = true;
    status.hidden = true;
    try {
      const result = await fetch(consultancy.action, {
        method: "POST", headers: {"Accept": "application/json"}, body: new FormData(consultancy),
      });
      if (!result.ok) throw new Error("The inquiry did not send.");
      consultancy.reset();
      status.className = "notice success";
      status.textContent = "Sent. We will email you soon.";
    } catch {
      status.className = "notice error";
      status.textContent = "Your message could not be sent. Please try again.";
    } finally {
      status.hidden = false;
      button.disabled = false;
    }
  });
}
