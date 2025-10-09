export function initRegistrationForm() {
  const form = document.querySelector('#registrationForm');
  if (!form) return;

  const fields = form.querySelectorAll('input, select');

  fields.forEach(field => {
    field.addEventListener('blur', () => {
      field.classList.toggle('is-invalid', !field.checkValidity());
    });
  });

  form.addEventListener('submit', function (e) {
    let firstInvalid = null;
    let hasErrors = false;

    fields.forEach(field => {
      const valid = field.checkValidity();
      field.classList.toggle('is-invalid', !valid);
      if (!valid && !firstInvalid) firstInvalid = field;
      if (!valid) hasErrors = true;
    });

    if (hasErrors) {
      e.preventDefault();
      firstInvalid.scrollIntoView({ behavior: 'smooth', block: 'center' });
      firstInvalid.focus();
    }
  });
}