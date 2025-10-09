// modules/dashboard.js
import { ajaxFetch } from '../utils/ajax.js';
import { showToast } from '../utils/toast.js';
import { showLoader, hideLoader } from '../utils/loader.js';
import { showModal } from '../utils/modal.js'; // Optional: for confirmations

export function setupDashboard() {
  const tabs = document.querySelectorAll(".dashboard-tab");
  const panels = document.querySelectorAll(".dashboard-panel");

  if (tabs.length === 0 || panels.length === 0) return;

  // Tab switching
  tabs.forEach(tab => {
    tab.addEventListener("click", () => {
      const targetId = tab.dataset.target;

      tabs.forEach(t => t.classList.remove("active"));
      tab.classList.add("active");

      panels.forEach(panel => {
        panel.style.display = panel.id === targetId ? "block" : "none";
      });
    });
  });

  // Panel refresh via AJAX
  panels.forEach(panel => {
    const refreshBtn = panel.querySelector(".refresh-panel");
    if (!refreshBtn) return;

    refreshBtn.addEventListener("click", async () => {
      showLoader("Refreshing panel...");

      const result = await ajaxFetch(`/dashboard/panel/${panel.id}/`, "GET");

      hideLoader();

      if (result.success && result.html) {
        panel.innerHTML = result.html;
        showToast("Panel refreshed", "success");
      } else {
        showToast("Failed to refresh panel", "error");
      }
    });
  });

  // Optional: admin action confirmation
  const deleteBtns = document.querySelectorAll(".admin-delete");
  deleteBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      const itemName = btn.dataset.name || "this item";
      showModal({
        title: "Confirm Deletion",
        content: `<p>Are you sure you want to delete <strong>${itemName}</strong>?</p>`,
        onClose: () => console.log("Deletion modal closed"),
      });
    });
  });
}