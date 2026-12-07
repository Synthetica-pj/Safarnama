"use strict";

const container = document.querySelector("#route-map");
if (container && window.L) startRouteMap(container);

function startRouteMap(container) {
  const stops = JSON.parse(container.dataset.points).filter(stop => stop.position);
  if (stops.length < 2) return;
  const controls = document.querySelector(".map-buttons");
  const status = document.querySelector("#map-status");
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const positions = stops.map(stop => stop.position);
  const last = positions.length - 1;
  container.replaceChildren();
  const map = L.map(container, {scrollWheelZoom: false}).fitBounds(positions, {padding: [24, 24], maxZoom: 12});
  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    maxZoom: 19,
  }).addTo(map);
  L.polyline(positions, {color: "#4A43B8", weight: 4, dashArray: "6 9"}).addTo(map);
  const completed = L.polyline([], {color: "#2B7A3B", weight: 4}).addTo(map);
  const traveler = L.marker(positions[0], {
    icon: L.divIcon({className: "map-traveler", html: "✈", iconSize: [30, 30], iconAnchor: [15, 15]}),
    interactive: false, keyboard: false, zIndexOffset: 500,
  }).addTo(map);

  stops.slice(0, -1).forEach((stop, index) => {
    const label = index === 0 ? "✈" : String(index);
    const className = index === 0 ? "map-stop airport" : "map-stop";
    const icon = L.divIcon({className, html: label, iconSize: [25, 25], iconAnchor: [12, 12]});
    const callout = document.createElement("div");
    callout.textContent = stop.name + " · Visit time " + stop.time + " · Stop cost " + stop.cost;
    L.marker(stop.position, {icon, title: stop.name, alt: stop.name}).addTo(map).bindPopup(callout);
  });

  let elapsed = 0;
  let lastFrame = null;
  let frame = null;
  let previousStop = -1;
  const segmentLength = 14_000 / last;
  const travelLength = Math.max(350, segmentLength - 900);

  function draw(now) {
    if (lastFrame !== null) elapsed += now - lastFrame;
    lastFrame = now;
    const part = elapsed % (segmentLength * last);
    const index = Math.floor(part / segmentLength);
    const ratio = Math.min(1, (part % segmentLength) / travelLength);
    const from = positions[index];
    const to = positions[index + 1];
    const marker = [from[0] + (to[0] - from[0]) * ratio, from[1] + (to[1] - from[1]) * ratio];
    traveler.setLatLng(marker);
    completed.setLatLngs([...positions.slice(0, index + 1), marker]);
    const visibleStop = ratio === 1 ? index + 1 : index;
    if (visibleStop !== previousStop) {
      const stop = stops[visibleStop];
      status.textContent = stop.name + " · Visit time " + stop.time + " · Stop cost " + stop.cost;
      previousStop = visibleStop;
    }
    frame = requestAnimationFrame(draw);
  }

  function pause() {
    if (frame !== null) cancelAnimationFrame(frame);
    frame = null;
    lastFrame = null;
  }

  function play() {
    if (frame === null) frame = requestAnimationFrame(draw);
  }

  controls.hidden = false;
  controls.querySelector("[data-map=play]").addEventListener("click", play);
  controls.querySelector("[data-map=pause]").addEventListener("click", pause);
  controls.querySelector("[data-map=replay]").addEventListener("click", () => {
    pause();
    elapsed = 0;
    play();
  });
  reduceMotion.addEventListener("change", event => { if (event.matches) pause(); });
  if (!reduceMotion.matches) play();
}
