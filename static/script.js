async function checkSpam() {
  const text = document.getElementById("msg").value;

  const res = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });

  const data = await res.json();
  document.getElementById("result").innerText = data.spam
    ? "🚫 Spam Message"
    : "✅ Not Spam";
}
