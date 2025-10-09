// utils/ajax.js
import { getCSRFToken } from './csrf.js';

export async function ajaxFetch(url, method = "GET", data = null, headers = {}) {
  const options = {
    method: method,
    headers: {
      ...headers,
    },
  };

  if (method === "POST" || method === "PUT") {
    options.headers["X-CSRFToken"] = getCSRFToken();

    if (data instanceof FormData) {
      options.body = data;
    } else {
      options.headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(data);
    }
  }

  try {
    const response = await fetch(url, options);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return await response.json();
  } catch (error) {
    console.error("AJAX fetch failed:", error);
    return { success: false, error: error.message };
  }
}