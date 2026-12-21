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

// Trip helper chatbot: adds the floating button and pop-up chat window.
// Its visual styles live in Section 17 of CSS/style.css.
function setupChatbot() {
  const chatStorageKey = "safarnama-chat";
  const starters = [
    "Best trips for food lovers",
    "Cheap trips under 7 days",
    "A relaxed trip for a group of friends",
  ];
  const greeting = "Hi! Tell me where you'd like to go, for how long and your budget. I'll point you to the right trips.";

  // Create the floating logo button in the bottom-right corner.
  const launcher = document.createElement("button");
  launcher.type = "button";
  launcher.className = "chat-launcher";
  launcher.setAttribute("aria-label", "Chat with the Safarnama trip helper");
  launcher.setAttribute("aria-expanded", "false");
  launcher.setAttribute("aria-controls", "chat-panel");
  launcher.innerHTML = '<img src="/assets/images/mark.svg" alt="">';

  // Create the pop-up chat window (starts hidden until clicked).
  const panel = document.createElement("section");
  panel.id = "chat-panel";
  panel.className = "chat-panel";
  panel.hidden = true;
  panel.setAttribute("aria-label", "Safarnama trip helper");
  panel.innerHTML = `
    <div class="chat-head">
      <div>
        <h2>Trip helper</h2>
        <p>Ask about any of our 60 trips</p>
      </div>
      <button type="button" class="chat-close" aria-label="Close chat">&times;</button>
    </div>
    <div class="chat-log" role="log" aria-live="polite"></div>
    <form class="chat-form">
      <input name="message" type="text" maxlength="500" placeholder="Where do you want to go?" autocomplete="off" aria-label="Your message" required>
      <button type="submit" class="button primary">Send</button>
    </form>`;

  document.body.append(panel, launcher);

  const closeButton = panel.querySelector(".chat-close");
  const log = panel.querySelector(".chat-log");
  const form = panel.querySelector(".chat-form");
  const input = form.elements.message;
  const sendButton = form.querySelector('button[type="submit"]');
  let history = [];

  // Save whether the chat is open and its messages in this browser tab.
  function save() {
    try {
      const state = {open: !panel.hidden, history: history};
      sessionStorage.setItem(chatStorageKey, JSON.stringify(state));
    } catch {
      // The chat still works when browser storage is unavailable.
    }
  }

  // Turn simple markdown into safe HTML elements (never using innerHTML on replies).
  // The pattern below looks for two things in each line:
  //   1. [Label](/site-path) -> clickable link on this site only (blocks "//" external links)
  //      match[1] = link label, match[2] = relative URL starting with a single "/"
  //   2. **text**            -> bold text
  //      match[3] = words inside the stars
  function showText(element, text) {
    const pattern = /\[([^\]]+)\]\((\/(?!\/)[^)\s]*)\)|\*\*([^*]+)\*\*/g;
    const lines = text.split("\n");

    for (const rawLine of lines) {
      let line = rawLine.trim();
      line = line.replace(/^[*-]\s+/, "• ");
      if (!line) continue;

      const paragraph = document.createElement("p");
      let lastIndex = 0;

      for (const match of line.matchAll(pattern)) {
        // Add any plain text before the link or bold words.
        paragraph.append(line.slice(lastIndex, match.index));

        if (match[1]) {
          const link = document.createElement("a");
          link.href = match[2];
          link.textContent = match[1];
          paragraph.append(link);
        } else {
          const bold = document.createElement("strong");
          bold.textContent = match[3];
          paragraph.append(bold);
        }

        lastIndex = match.index + match[0].length;
      }

      // Add any remaining plain text after the last match.
      paragraph.append(line.slice(lastIndex));
      element.append(paragraph);
    }
  }

  // Create one chat bubble and scroll to the bottom.
  function addMessage(role, text) {
    const message = document.createElement("div");
    message.className = `chat-msg chat-${role}`;
    showText(message, text);
    log.append(message);
    log.scrollTop = log.scrollHeight;
    return message;
  }

  // Show clickable example questions before the visitor sends anything.
  function showStarters() {
    const box = document.createElement("div");
    box.className = "chat-starters";

    for (const text of starters) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = text;
      button.addEventListener("click", () => {
        send(text);
      });
      box.append(button);
    }

    log.append(box);
  }

  // Send the visitor's question to /api/chat and display the reply.
  async function send(text) {
    const starterBox = log.querySelector(".chat-starters");
    if (starterBox) {
      starterBox.remove();
    }

    addMessage("user", text);
    history.push({role: "user", text: text});
    sendButton.disabled = true;

    const waiting = addMessage("bot", "Looking through the trips…");
    let reply = "";

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({messages: history.slice(-8)}),
      });

      let data = {};
      try {
        data = await response.json();
      } catch {
        data = {};
      }

      if (!response.ok) {
        throw new Error(data.error || "");
      }

      reply = data.reply;
      history.push({role: "bot", text: reply});
    } catch (error) {
      history.pop();
      let errorMessage = "The trip helper is not available right now.";
      if (error.name === "Error" && error.message) {
        errorMessage = error.message;
      }
      reply = `${errorMessage} You can still [browse all trips](/packages) or [plan with a consultant](/consultancy).`;
    }

    waiting.remove();
    addMessage("bot", reply);
    sendButton.disabled = false;
    input.focus();
    save();
  }

  // Open or close the chat panel and remember that choice.
  function setOpen(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", String(open));
    if (open) {
      input.focus();
    }
    save();
  }

  // Button, form, and keyboard controls.
  form.addEventListener("submit", event => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text || sendButton.disabled) return;
    input.value = "";
    send(text);
  });

  launcher.addEventListener("click", () => {
    setOpen(panel.hidden);
  });

  closeButton.addEventListener("click", () => {
    setOpen(false);
    launcher.focus();
  });

  panel.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      setOpen(false);
      launcher.focus();
    }
  });

  // Restore the conversation when the visitor follows a link to another page.
  let wasOpen = false;
  try {
    const rawSaved = sessionStorage.getItem(chatStorageKey) || "{}";
    const saved = JSON.parse(rawSaved);
    if (Array.isArray(saved.history)) {
      history = saved.history.filter(item => typeof item.text === "string");
    }
    if (saved.open === true) {
      wasOpen = true;
    }
  } catch {
    // Start with an empty chat when storage is unavailable.
  }

  addMessage("bot", greeting);

  for (const item of history) {
    let role = "bot";
    if (item.role === "user") {
      role = "user";
    }
    addMessage(role, item.text);
  }

  if (history.length === 0) {
    showStarters();
  }

  if (wasOpen) {
    panel.hidden = false;
    launcher.setAttribute("aria-expanded", "true");
    log.scrollTop = log.scrollHeight;
  }
}

setupChatbot();
