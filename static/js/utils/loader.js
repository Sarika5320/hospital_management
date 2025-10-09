// utils/loader.js

export function showLoader(message = "Loading...") {
  const loader = document.createElement("div");
  loader.id = "global-loader";
  Object.assign(loader.style, {
    position: "fixed",
    top: 0, left: 0, right: 0, bottom: 0,
    backgroundColor: "rgba(255,255,255,0.7)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    zIndex: 9999,
    fontSize: "18px",
    fontFamily: "sans-serif",
    color: "#333",
  });

  const spinner = document.createElement("div");
  spinner.className = "loader-spinner";
  Object.assign(spinner.style, {
    width: "40px",
    height: "40px",
    border: "4px solid #ccc",
    borderTop: "4px solid #007bff",
    borderRadius: "50%",
    animation: "spin 1s linear infinite",
    marginRight: "12px",
  });

  const text = document.createElement("span");
  text.textContent = message;

  loader.appendChild(spinner);
  loader.appendChild(text);
  document.body.appendChild(loader);
}

export function hideLoader() {
  const loader = document.getElementById("global-loader");
  if (loader) loader.remove();
}

// Optional: inject spinner animation globally
const style = document.createElement("style");
style.textContent = `
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
`;
document.head.appendChild(style);