// utils/modal.js

export function showModal({ title = "", content = "", onClose = null }) {
  // Create overlay
  const overlay = document.createElement("div");
  overlay.className = "modal-overlay";
  Object.assign(overlay.style, {
    position: "fixed",
    top: 0, left: 0, right: 0, bottom: 0,
    backgroundColor: "rgba(0,0,0,0.5)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    zIndex: 9999,
  });

  // Create modal box
  const modal = document.createElement("div");
  modal.className = "modal-box";
  Object.assign(modal.style, {
    backgroundColor: "#fff",
    padding: "20px",
    borderRadius: "8px",
    maxWidth: "500px",
    width: "90%",
    boxShadow: "0 4px 12px rgba(0,0,0,0.3)",
    position: "relative",
    fontFamily: "sans-serif",
  });

  // Title
  const header = document.createElement("h3");
  header.textContent = title;
  header.style.marginTop = "0";

  // Content
  const body = document.createElement("div");
  body.innerHTML = content;

  // Close button
  const closeBtn = document.createElement("button");
  closeBtn.textContent = "×";
  Object.assign(closeBtn.style, {
    position: "absolute",
    top: "10px",
    right: "15px",
    fontSize: "20px",
    background: "none",
    border: "none",
    cursor: "pointer",
  });

  closeBtn.addEventListener("click", () => {
    overlay.remove();
    if (typeof onClose === "function") onClose();
  });

  modal.appendChild(closeBtn);
  modal.appendChild(header);
  modal.appendChild(body);
  overlay.appendChild(modal);
  document.body.appendChild(overlay);
}