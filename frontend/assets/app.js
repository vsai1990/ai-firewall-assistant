const ruleBox = document.getElementById("ruleBox");
const meta = document.getElementById("meta");

function renderMeta(data) {
  const warnings = (data.warnings || []).map((item) => `<div class="note">⚠️ ${item}</div>`).join("");
  const validationClass = data.validated ? "good" : "bad";
  meta.innerHTML = `
    <div class="note"><strong class="${validationClass}">Validation:</strong> ${data.validation_message || "n/a"}</div>
    <div class="note"><strong>Explanation:</strong> ${data.explanation || "n/a"}</div>
    ${warnings}
  `;
}

async function postJson(path, body) {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || `Request failed with ${response.status}`);
  }
  return response.json();
}

document.getElementById("generateBtn").addEventListener("click", async () => {
  meta.innerHTML = `<div class="note">Generating...</div>`;
  try {
    const data = await postJson("/api/generate", {
      instruction: document.getElementById("instruction").value,
      family: document.getElementById("family").value,
      table: document.getElementById("table").value,
      chain: document.getElementById("chain").value,
    });
    ruleBox.textContent = data.rule;
    renderMeta(data);
  } catch (error) {
    ruleBox.textContent = "Request failed.";
    meta.innerHTML = `<div class="note bad">${error.message}</div>`;
  }
});

document.getElementById("explainBtn").addEventListener("click", async () => {
  meta.innerHTML = `<div class="note">Explaining...</div>`;
  try {
    const data = await postJson("/api/explain", { rule: ruleBox.textContent });
    renderMeta(data);
  } catch (error) {
    meta.innerHTML = `<div class="note bad">${error.message}</div>`;
  }
});
