// static/js/dashboard.js
document.addEventListener("DOMContentLoaded", function () {
  const runBtn = document.getElementById("run-test");
  const resultBox = document.getElementById("result");
  const screenshotContainer = document.getElementById("screenshot-container");

  runBtn.addEventListener("click", async () => {
    runBtn.disabled = true;
    runBtn.textContent = "Running...";
    resultBox.classList.add("hidden");
    screenshotContainer.innerHTML = "";

    try {
      const res = await fetch("/run-test", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ headless: true })
      });
      const json = await res.json();
      resultBox.classList.remove("hidden");
      if (json.status === "pass") {
        resultBox.innerHTML = `<div class="text-green-700">✅ Test passed: ${json.message || ""}</div>`;
      } else {
        resultBox.innerHTML = `<div class="text-red-700">❌ Test failed: ${json.error || "unknown error"}</div>`;
        if (json.screenshot) {
          const img = new Image();
          img.src = "data:image/png;base64," + json.screenshot;
          img.className = "mt-3 border rounded max-w-full";
          screenshotContainer.appendChild(img);
          // also show filename if provided
          if (json.file) {
            const p = document.createElement("p");
            p.textContent = "Saved to: " + json.file;
            p.className = "text-sm text-gray-600 mt-2";
            screenshotContainer.appendChild(p);
          }
        } else if (json.file) {
          const p = document.createElement("p");
          p.textContent = "Saved to: " + json.file;
          p.className = "text-sm text-gray-600 mt-2";
          screenshotContainer.appendChild(p);
        }
      }
    } catch (err) {
      resultBox.classList.remove("hidden");
      resultBox.innerHTML = `<div class="text-red-700">❌ Request error: ${err.message}</div>`;
    } finally {
      runBtn.disabled = false;
      runBtn.textContent = "Run E2E Test (headless)";
    }
  });
});
