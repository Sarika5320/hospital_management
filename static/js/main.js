import { initSPA } from './core/spa.js';
import { setupAppointments } from './modules/appointments.js';
import { setupDepartments } from './modules/departments.js';
import { setupServices } from './modules/services.js';
import { setupTeam } from './modules/team.js';
import { setupDashboard } from './modules/dashboard.js';
import { initRegistrationForm } from './modules/registration.js';

document.addEventListener("DOMContentLoaded", () => {
  initSPA();               // Handles section routing and transitions
  setupAppointments();     // Appointment form logic
  setupDepartments();      // Department card filtering and animation
  setupServices();         // Service card interactivity
  setupTeam();             // Team member bios and hover effects
  setupDashboard();        // Admin dashboard tab logic
  initRegistrationForm();  // Registration form validation and UX
});