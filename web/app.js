(() => {
  const form = document.getElementById("form");
  const phone = document.getElementById("phone");
  const count = document.getElementById("count");
  const startBtn = document.getElementById("start");
  const stopBtn = document.getElementById("stop");
  const notice = document.getElementById("notice");
  const log = document.getElementById("log");
  const dot = document.getElementById("dot");
  const phase = document.getElementById("phase");
  const cooldown = document.getElementById("cooldown");

  let cursor = 0;
  let timer = null;

  const LABELS = {
    idle: ["Idle", "idle"],
    running: ["Mengirim OTP…", "live"],
    cooldown: ["Cooldown", "live"],
    stopping: ["Menghentikan…", "live"],
    done: ["Selesai", "ok"],
    stopped: ["Dihentikan", "bad"],
    error: ["Kesalahan", "bad"],
  };

  const clock = () => new Date().toLocaleTimeString("id-ID", { hour12: false });

  function setBusy(running) {
    startBtn.disabled = running;
    stopBtn.disabled = !running;
    phone.disabled = running;
    count.disabled = running;
  }

  function addEntry(entry) {
    const li = document.createElement("li");
    const time = document.createElement("time");
    time.textContent = clock();
    const text = document.createElement("span");

    if (entry.kind === "result") {
      text.textContent = entry.text;
      const badge = document.createElement("span");
      badge.className = "badge " + (entry.ok ? "ok" : "bad");
      badge.textContent = entry.ok ? "OK" : "Gagal";
      li.append(time, text, badge);
    } else {
      if (entry.kind === "cycle") li.className = "cycle";
      else li.className = "note";
      text.textContent = entry.text;
      li.append(time, text);
    }
    log.append(li);
    li.scrollIntoView({ block: "nearest" });
  }

  function apply(state) {
    const [label, dotClass] = LABELS[state.phase] || LABELS.idle;
    phase.textContent = state.running && state.cycle
      ? `${label} ${state.cycle}/${state.total}`
      : label;
    dot.className = "dot " + dotClass;
    cooldown.textContent = state.cooldown_left > 0 ? `${state.cooldown_left} dtk` : "";
    state.entries.forEach(addEntry);
    cursor = state.cursor;
    setBusy(state.running);
  }

  async function refresh() {
    clearTimeout(timer);
    try {
      const res = await fetch(`/api/status?since=${cursor}`, { cache: "no-store" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const state = await res.json();
      apply(state);
      if (state.running) timer = setTimeout(refresh, 1200);
    } catch (err) {
      notice.textContent = "Koneksi ke server gagal: " + err.message;
      timer = setTimeout(refresh, 3000);
    }
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    notice.textContent = "";
    startBtn.disabled = true;
    try {
      const res = await fetch("/api/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ phone: phone.value, count: Number(count.value) }),
      });
      const data = await res.json();
      if (!res.ok) {
        notice.textContent = data.error || "Gagal memulai.";
        setBusy(false);
        return;
      }
      cursor = 0;
      log.replaceChildren();
      refresh();
    } catch (err) {
      notice.textContent = "Koneksi ke server gagal: " + err.message;
      setBusy(false);
    }
  });

  stopBtn.addEventListener("click", async () => {
    stopBtn.disabled = true;
    try {
      const res = await fetch("/api/stop", { method: "POST" });
      if (!res.ok) {
        const data = await res.json().catch(() => ({}));
        notice.textContent = data.error || "Gagal menghentikan.";
      }
      refresh();
    } catch (err) {
      notice.textContent = "Koneksi ke server gagal: " + err.message;
    }
  });

  refresh();
})();
