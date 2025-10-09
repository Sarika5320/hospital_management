// modules/services.js
import { fadeIn, fadeOut } from '../utils/dom.js';
import { showToast } from '../utils/toast.js';

export function setupServices() {
  const filterInput = document.querySelector("#service-filter");
  const cards = document.querySelectorAll(".service-card");

  if (!cards.length) {
    showToast("No service cards found", "error");
    return;
  }

  if (filterInput) {
    filterInput.addEventListener("input", function () {
      const query = this.value.toLowerCase();

      cards.forEach(card => {
        const title = card.querySelector(".card-title").textContent.toLowerCase();
        const match = title.includes(query);

        if (match) {
          fadeIn(card);
        } else {
          fadeOut(card);
        }
      });
    });
  }

  cards.forEach(card => {
    card.addEventListener("mouseenter", () => {
      card.classList.add("shadow-lg", "border-success");
    });
    card.addEventListener("mouseleave", () => {
      card.classList.remove("shadow-lg", "border-success");
    });
  });
}