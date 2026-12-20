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

// Trip helper: the logo button in the bottom-right corner opens and closes a small chat window.
// The chat styles are added here too, so this one file is all the pages need.
(() => {
  const chatStorageKey = "safarnama-chat";
  const starters = ["Best trips for food lovers", "Cheap trips under 7 days", "A relaxed trip for a group of friends"];
  const greeting = "Hi! Tell me where you'd like to go, for how long and your budget. I'll point you to the right trips.";

  const style = document.createElement("style");
  style.textContent = `
    .feedback { bottom: 90px; }
    .chat-launcher { position: fixed; right: 20px; bottom: 20px; z-index: 6000; width: 60px; height: 60px; padding: 0;
      border: 0; border-radius: 50%; background: none; box-shadow: 0 8px 24px rgba(20, 37, 68, .35); }
    .chat-launcher img { width: 100%; height: 100%; }
    .chat-launcher:focus-visible { outline: 3px solid var(--aqua); }
    .chat-panel { position: fixed; right: 20px; bottom: 92px; z-index: 6000; display: flex; flex-direction: column;
      width: 380px; max-width: calc(100vw - 40px); height: min(560px, calc(100vh - 120px)); overflow: hidden;
      border: 1px solid var(--line); border-radius: 22px; background: var(--white); box-shadow: 0 20px 50px rgba(20, 37, 68, .28); }
    .chat-head { padding: 14px 18px; background: var(--night); color: var(--white); }
    .chat-head h2 { font-family: Fraunces, Georgia, serif; font-size: 21px; font-weight: 600; }
    .chat-head p { margin-top: 2px; font-size: 14px; color: var(--matcha); }
    .chat-log { flex: 1; display: flex; flex-direction: column; gap: 10px; padding: 14px; overflow-y: auto; background: var(--stone); }
    .chat-msg { max-width: 88%; padding: 10px 14px; border-radius: 16px; font-size: 15px; line-height: 1.45; overflow-wrap: anywhere; }
    .chat-msg p + p { margin-top: 6px; }
    .chat-bot { align-self: flex-start; border: 1px solid var(--line); border-bottom-left-radius: 4px; background: var(--white); }
    .chat-user { align-self: flex-end; border-bottom-right-radius: 4px; background: var(--botanist); }
    .chat-msg a { color: var(--grape-deep); font-weight: 600; }
    .chat-starters { display: flex; flex-wrap: wrap; gap: 8px; }
    .chat-starters button { min-height: 40px; padding: 6px 14px; border: 1px solid var(--line); border-radius: 30px; background: var(--white); }
    .chat-starters button:hover { background: var(--ice); }
    .chat-form { display: flex; gap: 8px; padding: 12px; border-top: 1px solid var(--line); background: var(--white); }
    .chat-form input { flex: 1; min-width: 0; min-height: 44px; padding: 8px 16px; border: 1px solid var(--line); border-radius: 30px; background: var(--white); }
    @media (max-width: 849px) {
      .chat-launcher { right: 14px; bottom: 76px; z-index: 1900; }
      .chat-panel { right: 14px; bottom: 146px; height: min(560px, calc(100vh - 170px)); }
      .feedback { bottom: 146px; }
    }
    @media (max-width: 480px) {
      .chat-panel { left: 10px; right: 10px; width: auto; max-width: none; }
    }
    @media print { .chat-launcher, .chat-panel { display: none; } }
  `;
  document.head.append(style);

  const launcher = document.createElement("button");
  launcher.type = "button";
  launcher.className = "chat-launcher";
  launcher.setAttribute("aria-label", "Chat with the Safarnama trip helper");
  launcher.setAttribute("aria-expanded", "false");
  launcher.setAttribute("aria-controls", "chat-panel");
  launcher.innerHTML = '<img src="/assets/images/mark.svg" alt="">';

  const panel = document.createElement("section");
  panel.id = "chat-panel";
  panel.className = "chat-panel";
  panel.hidden = true;
  panel.setAttribute("aria-label", "Safarnama trip helper");
  panel.innerHTML = `
    <div class="chat-head"><h2>Trip helper</h2><p>Ask about any of our 60 trips</p></div>
    <div class="chat-log" role="log" aria-live="polite"></div>
    <form class="chat-form">
      <input name="message" type="text" maxlength="500" placeholder="Where do you want to go?" autocomplete="off" aria-label="Your message" required>
      <button type="submit" class="button primary">Send</button>
    </form>`;
  document.body.append(panel, launcher);

  const log = panel.querySelector(".chat-log");
  const form = panel.querySelector(".chat-form");
  const input = form.elements.message;
  const sendButton = form.querySelector("button");
  let history = [];

  function save() {
    try {
      sessionStorage.setItem(chatStorageKey, JSON.stringify({open: !panel.hidden, history}));
    } catch {
      // The chat still works without saved history.
    }
  }

  // Turn [label](/path) into a link and **text** into bold. Only links on this site are allowed.
  function showText(element, text) {
    const pattern = /\[([^\]]+)\]\((\/(?!\/)[^)\s]*)\)|\*\*([^*]+)\*\*/g;
    for (const rawLine of text.split("\n")) {
      const line = rawLine.trim().replace(/^[*-]\s+/, "• ");
      if (!line) continue;
      const paragraph = document.createElement("p");
      let last = 0;
      for (const match of line.matchAll(pattern)) {
        paragraph.append(line.slice(last, match.index));
        const node = document.createElement(match[1] ? "a" : "strong");
        if (match[1]) node.href = match[2];
        node.textContent = match[1] || match[3];
        paragraph.append(node);
        last = match.index + match[0].length;
      }
      paragraph.append(line.slice(last));
      element.append(paragraph);
    }
  }

  function addMessage(role, text) {
    const message = document.createElement("div");
    message.className = `chat-msg chat-${role}`;
    showText(message, text);
    log.append(message);
    log.scrollTop = log.scrollHeight;
    return message;
  }

  function showStarters() {
    const box = document.createElement("div");
    box.className = "chat-starters";
    for (const text of starters) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = text;
      button.addEventListener("click", () => send(text));
      box.append(button);
    }
    log.append(box);
  }

  async function send(text) {
    log.querySelector(".chat-starters")?.remove();
    addMessage("user", text);
    history.push({role: "user", text});
    sendButton.disabled = true;
    const waiting = addMessage("bot", "Looking through the trips…");
    let reply;
    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({messages: history.slice(-8)}),
      });
      const data = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(data.error || "");
      reply = data.reply;
      history.push({role: "bot", text: reply});
    } catch (error) {
      history.pop();
      reply = `${error.name === "Error" && error.message ? error.message : "The trip helper is not available right now."} You can still [browse all trips](/packages) or [plan with a consultant](/consultancy).`;
    }
    waiting.remove();
    addMessage("bot", reply);
    sendButton.disabled = false;
    input.focus();
    save();
  }

  function setOpen(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", String(open));
    if (open) input.focus();
    save();
  }

  form.addEventListener("submit", event => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text || sendButton.disabled) return;
    input.value = "";
    send(text);
  });
  launcher.addEventListener("click", () => setOpen(panel.hidden));
  panel.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      setOpen(false);
      launcher.focus();
    }
  });

  // Bring back the conversation after the visitor follows a link to another page.
  let wasOpen = false;
  try {
    const saved = JSON.parse(sessionStorage.getItem(chatStorageKey) || "{}");
    if (Array.isArray(saved.history)) history = saved.history.filter(item => typeof item.text === "string");
    wasOpen = saved.open === true;
  } catch {
    // Start with an empty chat when storage is unavailable.
  }
  addMessage("bot", greeting);
  for (const item of history) addMessage(item.role === "user" ? "user" : "bot", item.text);
  if (!history.length) showStarters();
  if (wasOpen) {
    panel.hidden = false;
    launcher.setAttribute("aria-expanded", "true");
    log.scrollTop = log.scrollHeight;
  }
})();
