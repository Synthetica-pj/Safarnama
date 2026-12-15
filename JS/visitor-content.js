"use strict";

async function showVisitorContent() {
  const query = new URLSearchParams(window.location.search);
  query.set("page", window.location.pathname);
  try {
    const response = await fetch(`/api/visitor-content?${query}`);
    if (!response.ok) return;
    const {ratings, ...sections} = await response.json();
    // Python escapes visitor text before returning these HTML fragments.
    for (const slot of document.querySelectorAll("[data-visitor-content]")) {
      slot.innerHTML = sections[slot.dataset.visitorContent] || "";
    }
    for (const card of document.querySelectorAll("[data-package-id]")) {
      const rating = ratings?.[card.dataset.packageId];
      const profileRating = card.querySelector(".card-rating");
      if (rating && profileRating) profileRating.outerHTML = rating;
    }
  } catch {
    // The page still has its built-in content if the live sections are unavailable.
  }
}

showVisitorContent();
