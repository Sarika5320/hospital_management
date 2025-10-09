// modules/appointments.js
import { ajaxFetch } from '../utils/ajax.js';
import { showToast } from '../utils/toast.js';
import { showLoader, hideLoader } from '../utils/loader.js';

export function setupAppointments() {
  const form = document.querySelector("#appointment-form");
  if (!form) return;

  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(form);
    showLoader("Booking appointment...");

    const result = await ajaxFetch("/appointments/book/", "POST", formData);

    hideLoader();

    if (result.success) {
      showToast("Appointment booked successfully!", "success");
      form.reset();
    } else {
      const message = result.error || result.message || "Something went wrong.";
      showToast(message, "error");
    }
  });
}