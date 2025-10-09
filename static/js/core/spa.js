import { fadeIn, fadeOut } from '../utils/dom.js';

export function initSPA() {
  const links = document.querySelectorAll("[data-spa-link]");
  const sections = document.querySelectorAll("[data-spa-section]");

  if (!links.length || !sections.length) return;

  // Helper: show target section and hide others
  function showSection(targetId) {
    sections.forEach(section => {
      if (section.id === targetId) {
        fadeIn(section);
      } else {
        fadeOut(section);
      }
    });

    const target = document.getElementById(targetId);
    if (target) target.scrollIntoView({ behavior: "smooth" });
  }

  // SPA link navigation
  links.forEach(link => {
    link.addEventListener("click", e => {
      e.preventDefault();
      const targetId = link.dataset.spaLink;
      showSection(targetId);
      history.pushState(null, "", `#${targetId}`);
    });
  });

  // Back/forward navigation
  window.addEventListener("popstate", () => {
    const hash = location.hash.replace("#", "");
    if (hash) showSection(hash);
  });

  // Initial load: show hash section or default
  const initial = location.hash.replace("#", "");
  if (initial && document.getElementById(initial)) {
    showSection(initial);
  } else {
    // Show first section by default
    const first = sections[0];
    if (first) showSection(first.id);
  }
}