// modules/team.js
import { fadeIn, fadeOut } from '../utils/dom.js';
import { showToast } from '../utils/toast.js';
import { showModal } from '../utils/modal.js';

export function setupTeam() {
  const filterInput = document.querySelector("#team-filter");
  const cards = document.querySelectorAll(".team-card");

  if (!cards.length) {
    showToast("No team members found", "error");
    return;
  }

  if (filterInput) {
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
  }

  cards.forEach(card => {
    card.addEventListener("mouseenter", () => {
      card.classList.add("shadow-lg", "border-info");
    });
    card.addEventListener("mouseleave", () => {
      card.classList.remove("shadow-lg", "border-info");
    });

    const bioBtn = card.querySelector(".view-bio");
    if (bioBtn) {
      bioBtn.addEventListener("click", () => {
        const name = card.querySelector(".card-title").textContent;
        const bio = card.querySelector(".team-bio").innerHTML;

        showModal({
          title: name,
          content: bio,
        });
      });
    }
  });
}