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

// Trip helper chatbot. Its styles are in Section 17 of style.css.
function setupChatbot() {
  const storageKey = "safarnama-chat";
  const greeting = "Hi! Tell me where you'd like to go, for how long and your budget. I'll point you to the right trips.";

  document.body.insertAdjacentHTML("beforeend", `
    <section id="chat-panel" class="chat-panel" aria-label="Safarnama trip helper" hidden>
      <div class="chat-head"><div><h2>Trip helper</h2><p>Ask about any of our 60 trips</p></div></div>
      <div class="chat-log" role="log" aria-live="polite"></div>
      <form class="chat-form">
        <input name="message" maxlength="500" placeholder="Where do you want to go?" autocomplete="off" aria-label="Your message" required>
        <button type="submit" class="button primary">Send</button>
      </form>
    </section>
    <button type="button" class="chat-launcher" aria-label="Chat with the Safarnama trip helper" aria-controls="chat-panel" aria-expanded="false">
      <img src="/assets/images/mark.svg" alt="">
    </button>`);

  const panel = document.querySelector("#chat-panel");
  const launcher = document.querySelector(".chat-launcher");
  const log = panel.querySelector(".chat-log");
  const form = panel.querySelector("form");
  const input = form.elements.message;
  const sendButton = form.querySelector("button");
  let history = [];

  // Keep the chat while the visitor moves between pages in this tab.
  function save() {
    try {
      sessionStorage.setItem(storageKey, JSON.stringify({open: !panel.hidden, history}));
    } catch {
      // The chat still works without browser storage.
    }
  }

  // Escape the text first, then turn **bold** and [label](/page) into HTML.
  function toHtml(text) {
    return text
      .replace(/[&<>"]/g, character => `&#${character.charCodeAt(0)};`)
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\[([^\]]+)\]\((\/(?!\/)[^)\s\\]*)\)/g, '<a href="$2">$1</a>')
      .replace(/^[*-]\s+/gm, "• ")
      .replace(/\n+/g, "<br>");
  }

  function addMessage(role, text) {
    log.insertAdjacentHTML("beforeend", `<div class="chat-msg chat-${role}">${toHtml(text)}</div>`);
    log.scrollTop = log.scrollHeight;
    return log.lastElementChild;
  }

  async function send(text) {
    addMessage("user", text);
    history.push({role: "user", text});
    sendButton.disabled = true;
    const waiting = addMessage("bot", "Looking through the trips…");

    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({messages: history.slice(-8)}),
    }).catch(() => null);
    const data = await response?.json().catch(() => null);

    waiting.remove();
    if (data?.reply) {
      history.push({role: "bot", text: data.reply});
      addMessage("bot", data.reply);
    } else {
      history.pop();
      const problem = data?.error || "The trip helper is not available right now.";
      addMessage("bot", `${problem} You can still [browse all trips](/packages) or [plan with a consultant](/consultancy).`);
    }
    sendButton.disabled = false;
    input.focus();
    save();
  }

  function setOpen(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", String(open));
    log.scrollTop = log.scrollHeight;
  }

  launcher.addEventListener("click", () => {
    setOpen(panel.hidden);
    if (!panel.hidden) input.focus();
    save();
  });

  form.addEventListener("submit", event => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text || sendButton.disabled) return;
    input.value = "";
    send(text);
  });

  let saved = {};
  try {
    saved = JSON.parse(sessionStorage.getItem(storageKey)) || {};
  } catch {
    // Start with an empty chat.
  }
  history = saved.history || [];
  addMessage("bot", greeting);
  for (const message of history) addMessage(message.role, message.text);
  setOpen(saved.open === true);
}

setupChatbot();
