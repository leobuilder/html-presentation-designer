/*
 * Optional enhancement layer for static decks. Include only after verifying that
 * the selected template does not already provide equivalent controls.
 */
(function () {
  "use strict";

  // The bundled templates use `.deck > .slide`; new decks may use the data
  // attributes. The two forms are intentionally both supported.
  const deck = document.querySelector("[data-presentation-deck], .deck");
  if (!deck) return;

  const dataDeck = deck.matches("[data-presentation-deck]");
  const slides = Array.from(deck.querySelectorAll(dataDeck ? ":scope > [data-slide]" : ":scope > .slide"));
  if (!slides.length) return;

  const mode = document.documentElement.dataset.playbackMode || "projection";
  let active = Math.max(0, Number(new URLSearchParams(location.search).get("slide")) - 1 || 0);

  function show(index, updateUrl = true) {
    active = Math.min(Math.max(index, 0), slides.length - 1);
    slides.forEach((slide, i) => {
      // Do not apply `hidden` to a bundled `.slide` deck: its CSS animation
      // system owns visibility. Use the data-attribute form for new decks.
      if (dataDeck) slide.hidden = i !== active;
      slide.classList.toggle("active", i === active);
      slide.classList.toggle("prev", i < active);
      slide.setAttribute("aria-hidden", String(i !== active));
    });
    if (updateUrl) {
      const url = new URL(location.href);
      url.searchParams.set("slide", String(active + 1));
      history.replaceState(null, "", url);
    }
    document.dispatchEvent(new CustomEvent("presentation:slidechange", { detail: { index: active, total: slides.length } }));
  }

  function move(delta) { show(active + delta); }

  document.addEventListener("keydown", (event) => {
    if (["ArrowRight", "PageDown", " "].includes(event.key)) { event.preventDefault(); move(1); }
    if (["ArrowLeft", "PageUp"].includes(event.key)) { event.preventDefault(); move(-1); }
    if (event.key === "Home") { event.preventDefault(); show(0); }
    if (event.key === "End") { event.preventDefault(); show(slides.length - 1); }
  });

  if (mode === "shared" || mode === "touch") {
    const nav = document.createElement("nav");
    nav.className = "presentation-dots";
    nav.setAttribute("aria-label", "Slide navigation");
    slides.forEach((slide, i) => {
      const button = document.createElement("button");
      button.type = "button";
      button.title = slide.dataset.title || `Slide ${i + 1}`;
      button.setAttribute("aria-label", button.title);
      button.addEventListener("click", () => show(i));
      nav.append(button);
    });
    document.body.append(nav);
    document.addEventListener("presentation:slidechange", (event) => {
      Array.from(nav.children).forEach((item, i) => item.toggleAttribute("aria-current", i === event.detail.index));
    });
  }

  if (mode === "touch") {
    let startX = 0;
    deck.addEventListener("touchstart", (event) => { if (event.touches.length === 1) startX = event.touches[0].clientX; }, { passive: true });
    deck.addEventListener("touchend", (event) => {
      if (!startX || event.changedTouches.length !== 1) return;
      const distance = event.changedTouches[0].clientX - startX;
      startX = 0;
      if (Math.abs(distance) >= 48) move(distance < 0 ? 1 : -1);
    }, { passive: true });
  }

  show(active, false);
})();
