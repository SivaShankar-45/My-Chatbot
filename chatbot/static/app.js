const messagesEl = document.getElementById("messages");
const inputEl = document.getElementById("messageInput");
const formEl = document.getElementById("chatForm");
const sendBtn = document.getElementById("sendBtn");
const statusEl = document.getElementById("status");
const typingEl = document.getElementById("typingIndicator");

function addMessage(text, sender) {
  const wrapper = document.createElement("div");
  wrapper.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;

  const ts = document.createElement("span");
  ts.className = "timestamp";
  ts.textContent = new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });

  wrapper.appendChild(bubble);
  wrapper.appendChild(ts);

  messagesEl.appendChild(wrapper);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function setTyping(visible) {
  if (visible) {
    typingEl.classList.remove("hidden");
  } else {
    typingEl.classList.add("hidden");
  }
}

async function handleSubmit(event) {
  event.preventDefault();
  const text = (inputEl.value || "").trim();
  if (!text) return;

  addMessage(text, "user");
  inputEl.value = "";
  inputEl.focus();

  sendBtn.disabled = true;
  statusEl.textContent = "Thinking...";
  setTyping(true);

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message: text }),
    });

    if (!res.ok) {
      throw new Error("Server error: " + res.status);
    }

    const data = await res.json();
    const reply = data.reply || "(no reply)";

    // Little delay to make typing animation visible
    await new Promise((r) => setTimeout(r, 250));

    addMessage(reply, "bot");
    statusEl.textContent = "";
  } catch (err) {
    console.error(err);
    statusEl.textContent =
      "Couldn't reach the server. Make sure app.py is running.";
  } finally {
    sendBtn.disabled = false;
    setTyping(false);
  }
}

formEl.addEventListener("submit", handleSubmit);

inputEl.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    // form submit already handles it
  }
});


