const form = document.getElementById("chat-form");
const input = document.getElementById("user-input");
const messages = document.getElementById("messages");
const suggestions = document.getElementById("suggestions");
const clearBtn = document.getElementById("clear-btn");

const WELCOME_MSG =
  "Hi! Tap a topic above or ask your own question about AI, NLP, or the internship.";

function addMessage(text, sender, confidence = null) {
  const div = document.createElement("div");
  div.className = `msg ${sender}`;

  const p = document.createElement("p");
  p.textContent = text;
  div.appendChild(p);

  if (sender === "bot" && confidence !== null) {
    const meta = document.createElement("span");
    meta.className = "confidence";
    meta.textContent = `Similarity match: ${confidence}%`;
    div.appendChild(meta);
  }

  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
}

async function sendQuestion(text) {
  const trimmed = text.trim();
  if (!trimmed) return;

  addMessage(trimmed, "user");
  input.value = "";

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: trimmed }),
    });
    const data = await res.json();
    addMessage(data.reply || "No response.", "bot", data.confidence ?? null);
  } catch {
    addMessage("Could not reach the server.", "bot");
  }
}

async function loadSuggestions() {
  try {
    const res = await fetch("/faqs");
    const questions = await res.json();
    suggestions.innerHTML = "";
    questions.forEach((q) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip";
      btn.textContent = q;
      btn.addEventListener("click", () => sendQuestion(q));
      suggestions.appendChild(btn);
    });
  } catch {
    // Ignore if suggestions fail to load
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  sendQuestion(input.value);
});

clearBtn.addEventListener("click", () => {
  messages.innerHTML = "";
  addMessage(WELCOME_MSG, "bot");
});

loadSuggestions();