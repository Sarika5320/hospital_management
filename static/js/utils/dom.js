// utils/dom.js

export function fadeIn(el, duration = 300) {
  el.style.opacity = 0;
  el.style.display = "block";
  el.style.transition = `opacity ${duration}ms ease`;
  setTimeout(() => {
    el.style.opacity = 1;
  }, 10);
}

export function fadeOut(el, duration = 300) {
  el.style.opacity = 1;
  el.style.transition = `opacity ${duration}ms ease`;
  el.style.opacity = 0;
  setTimeout(() => {
    el.style.display = "none";
  }, duration);
}

export function toggleVisibility(el, show) {
  el.style.display = show ? "block" : "none";
}