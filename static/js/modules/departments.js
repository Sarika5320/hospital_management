// modules/departments.js
import { fadeIn, fadeOut } from '../utils/dom.js';
import { showToast } from '../utils/toast.js';

export function setupDepartments() {
  const filterInput = document.querySelector("#department-filter");
  const cards = document.querySelectorAll(".department-card");

  if (!filterInput || cards.length === 0) {
    showToast("Department section not found", "error");
    return;
  }

  filterInput.addEventListener("input", function () {
    const query = this.value.toLowerCase();

    cards.forEach(card => {
      const name = card.querySelector(".card-title").textContent.toLowerCase();
      const match = name.includes(query);

      if (match) {
        fadeIn(card);
      } else {
        fadeOut(card);
      }
    });
  });

  cards.forEach(card => {
    card.addEventListener("mouseenter", () => {
      card.classList.add("shadow-lg", "border-primary");
    });
    card.addEventListener("mouseleave", () => {
      card.classList.remove("shadow-lg", "border-primary");
    });
  });
}