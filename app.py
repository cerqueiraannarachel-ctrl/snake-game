import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ritmo das Setinhas | Streamlit",
    page_icon="🎶",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
            max-width: 740px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎶 Ritmo das Setinhas")
st.caption("Acerte na linha de batida com **Setas**, **W, A, S, D**, **mouse** ou **toque na tela**.")

col1, col2, col3 = st.columns(3)
with col1:
    dificuldade = st.selectbox(
        "Ritmo inicial",
        options=["Calmo", "Normal", "Acelerado"],
        index=0,
    )
with col2:
    estilo_setas = st.selectbox(
        "Estilo das setas",
        options=["Neon Vibrante", "Arco-Íris Clássico", "Dourado Luxo", "Ciano Elétrico"],
        index=0,
    )
with col3:
    fundo_tema = st.selectbox(
        "Fundo do palco",
        options=[
            "Palco Noturno",
            "Espaço Sideral",
            "Oceano Profundo",
            "Floresta Noturna",
            "Tabuleiro Retrô",
            "Circuito Neon",
        ],
        index=0,
    )

RITMO_MAP = {
    "Calmo": {"base_speed": 2.1, "spawn_ms": 980, "speed_step": 0.06},
    "Normal": {"base_speed": 2.8, "spawn_ms": 760, "speed_step": 0.08},
    "Acelerado": {"base_speed": 3.6, "spawn_ms": 580, "speed_step": 0.10},
}

ESTILOS_MAP = {
    "Neon Vibrante": {
        "left": "#f472b6",
        "down": "#38bdf8",
        "up": "#4ade80",
        "right": "#facc15",
        "line": "#e879f9",
    },
    "Arco-Íris Clássico": {
        "left": "#ef4444",
        "down": "#3b82f6",
        "up": "#22c55e",
        "right": "#eab308",
        "line": "#ffffff",
    },
    "Dourado Luxo": {
        "left": "#fbbf24",
        "down": "#f59e0b",
        "up": "#fde047",
        "right": "#fb923c",
        "line": "#fef08a",
    },
    "Ciano Elétrico": {
        "left": "#22d3ee",
        "down": "#60a5fa",
        "up": "#2dd4bf",
        "right": "#818cf8",
        "line": "#67e8f9",
    },
}

FUNDOS_MAP = {
    "Palco Noturno": {
        "style": "stage",
        "bg": "#090d16",
        "accent": "rgba(148, 163, 184, 0.09)",
        "border": "#334155",
    },
    "Espaço Sideral": {
        "style": "space",
        "bg": "#0e0820",
        "accent": "rgba(216, 180, 254, 0.16)",
        "border": "#4c1d95",
    },
    "Oceano Profundo": {
        "style": "ocean",
        "bg": "#091e36",
        "accent": "rgba(56, 189, 248, 0.12)",
        "border": "#1d4ed8",
    },
    "Floresta Noturna": {
        "style": "forest",
        "bg": "#0c2218",
        "accent": "rgba(134, 239, 172, 0.10)",
        "border": "#1f4d36",
    },
    "Tabuleiro Retrô": {
        "style": "checker",
        "bg": "#182032",
        "accent": "rgba(255, 255, 255, 0.04)",
        "border": "#334155",
    },
    "Circuito Neon": {
        "style": "circuit",
        "bg": "#07131a",
        "accent": "rgba(34, 211, 238, 0.13)",
        "border": "#0891b2",
    },
}

r_cfg = RITMO_MAP[dificuldade]
e_cfg = ESTILOS_MAP[estilo_setas]
f_cfg = FUNDOS_MAP[fundo_tema]

GAME_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }

  body {
    margin: 0;
    padding: 0;
    background: transparent;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #f8fafc;
  }

  .hud {
    width: 100%;
    max-width: 520px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 10px 16px;
    margin-bottom: 10px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
    gap: 8px;
    flex-wrap: wrap;
  }

  .hud-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 15px;
    font-weight: 600;
  }

  .score-badge {
    background: #0f172a;
    color: #4ade80;
    padding: 3px 11px;
    border-radius: 8px;
    border: 1px solid #22c55e55;
    font-size: 17px;
    font-weight: 700;
    min-width: 40px;
    text-align: center;
  }

  .combo-badge {
    background: #0f172a;
    color: #facc15;
    padding: 3px 10px;
    border-radius: 8px;
    border: 1px solid #facc1555;
    font-size: 15px;
    font-weight: 700;
  }

  .lives-badge {
    background: #0f172a;
    color: #f87171;
    padding: 3px 10px;
    border-radius: 8px;
    border: 1px solid #f8717155;
    font-size: 15px;
    font-weight: 700;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 520px;
    height: 500px;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid __BORDER_COLOR__;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
    touch-action: none;
    background: __BG_COLOR__;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
    touch-action: none;
  }

  .pad-bar {
    width: 100%;
    max-width: 520px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-top: 10px;
    touch-action: manipulation;
  }

  .pad-btn {
    background: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 10px;
    padding: 12px 6px;
    font-size: 20px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.25);
    transition: transform 0.08s ease, background 0.1s ease;
    touch-action: manipulation;
  }

  .pad-btn:active, .pad-btn.active {
    transform: scale(0.95);
    background: #334155;
  }

  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(15, 23, 42, 0.88);
    backdrop-filter: blur(4px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
    gap: 12px;
    z-index: 10;
  }

  .overlay.hidden {
    display: none;
  }

  .overlay h2 {
    margin: 0;
    font-size: 32px;
    color: #f87171;
    letter-spacing: 0.5px;
  }

  .overlay p {
    margin: 0;
    font-size: 17px;
    color: #e2e8f0;
  }

  .final-score {
    font-size: 44px;
    font-weight: 800;
    color: #4ade80;
    margin: 2px 0;
  }

  .btn-restart {
    margin-top: 6px;
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: #052e16;
    border: none;
    border-radius: 10px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 6px 16px rgba(34, 197, 94, 0.35);
    transition: transform 0.12s ease, filter 0.12s ease;
  }

  .btn-restart:hover {
    transform: translateY(-2px);
    filter: brightness(1.08);
  }
</style>
</head>
<body>

  <div class="hud">
    <div class="hud-item">
      <span>Placar:</span>
      <span id="score" class="score-badge">0</span>
    </div>
    <div class="hud-item">
      <span>Combo:</span>
      <span id="combo" class="combo-badge">0x</span>
    </div>
    <div class="hud-item">
      <span>Vidas:</span>
      <span id="lives" class="lives-badge">❤️❤️❤️</span>
    </div>
  </div>

  <div class="stage">
    <canvas id="gameCanvas" width="520" height="500"></canvas>

    <div id="gameOverOverlay" class="overlay hidden">
      <h2>Fim de Jogo</h2>
      <p>Placar final</p>
      <div id="finalScore" class="final-score">0</div>
      <button id="restartBtn" class="btn-restart">Reiniciar</button>
    </div>
  </div>

  <div class="pad-bar">
    <button id="btn-left" class="pad-btn" aria-label="Esquerda">⬅️</button>
    <button id="btn-down" class="pad-btn" aria-label="Baixo">⬇️</button>
    <button id="btn-up" class="pad-btn" aria-label="Cima">⬆️</button>
    <button id="btn-right" class="pad-btn" aria-label="Direita">➡️</button>
  </div>

<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const comboEl = document.getElementById("combo");
  const livesEl = document.getElementById("lives");
  const gameOverOverlay = document.getElementById("gameOverOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const restartBtn = document.getElementById("restartBtn");

  const COLORS = {
    left: "__COLOR_LEFT__",
    down: "__COLOR_DOWN__",
    up: "__COLOR_UP__",
    right: "__COLOR_RIGHT__",
    line: "__COLOR_LINE__"
  };

  const BG_STYLE = "__BG_STYLE__";
  const BG_COLOR = "__BG_COLOR__";
  const ACCENT_COLOR = "__ACCENT_COLOR__";

  const BASE_SPEED = __BASE_SPEED__;
  const SPAWN_MS_INIT = __SPAWN_MS__;
  const SPEED_STEP = __SPEED_STEP__;

  const LANES = ["left", "down", "up", "right"];
  const SYMBOLS = { left: "⬅", down: "⬇", up: "⬆", right: "➡" };
  const W = canvas.width;
  const H = canvas.height;
  const LANE_W = W / 4;
  const HIT_Y = H - 72;
  const HIT_TOLERANCE = 38;

  const STARS = Array.from({ length: 36 }, (_, idx) => ({
    x: ((idx * 89 + 27) % (W - 30)) + 15,
    y: ((idx * 137 + 49) % (H - 30)) + 15,
    r: (idx % 3) + 1.2,
    phase: idx * 0.65
  }));

  let notes = [];
  let effects = [];
  let flashLane = { left: 0, down: 0, up: 0, right: 0 };
  let score = 0;
  let combo = 0;
  let lives = 3;
  let speed = BASE_SPEED;
  let spawnIntervalMs = SPAWN_MS_INIT;
  let lastSpawnTime = 0;
  let lastFrameTime = 0;
  let pulseTime = 0;
  let isGameOver = false;
  let animId = null;

  function initGame() {
    if (animId) cancelAnimationFrame(animId);
    notes = [];
    effects = [];
    flashLane = { left: 0, down: 0, up: 0, right: 0 };
    score = 0;
    combo = 0;
    lives = 3;
    speed = BASE_SPEED;
    spawnIntervalMs = SPAWN_MS_INIT;
    isGameOver = false;
    lastFrameTime = performance.now();
    lastSpawnTime = lastFrameTime - spawnIntervalMs + 350;
    updateHUD();
    gameOverOverlay.classList.add("hidden");
    animId = requestAnimationFrame(loop);
  }

  function updateHUD() {
    scoreEl.textContent = score;
    comboEl.textContent = `${combo}x`;
    livesEl.textContent = lives > 0 ? "❤️".repeat(lives) : "💔";
  }

  function spawnNote() {
    const lane = LANES[Math.floor(Math.random() * LANES.length)];
    const laneIdx = LANES.indexOf(lane);
    const x = laneIdx * LANE_W + LANE_W / 2;
    notes.push({
      lane,
      laneIdx,
      x,
      y: -32,
      hit: false,
      missed: false
    });
  }

  function registerMiss(msgText, laneIdx) {
    combo = 0;
    lives -= 1;
    if (lives < 0) lives = 0;
    updateHUD();
    const x = (laneIdx !== undefined ? laneIdx : 1.5) * LANE_W + LANE_W / 2;
    effects.push({ x, y: HIT_Y - 12, text: msgText, color: "#f87171", alpha: 1 });
    if (lives <= 0) {
      triggerGameOver();
    }
  }

  function handleAction(lane) {
    if (isGameOver) return;
    const laneIdx = LANES.indexOf(lane);
    flashLane[lane] = 1;

    const btnEl = document.getElementById(`btn-${lane}`);
    if (btnEl) {
      btnEl.classList.add("active");
      setTimeout(() => btnEl.classList.remove("active"), 110);
    }

    let candidate = null;
    let bestDist = Infinity;
    for (const n of notes) {
      if (!n.hit && !n.missed && n.lane === lane) {
        const dist = Math.abs(n.y - HIT_Y);
        if (dist <= HIT_TOLERANCE && dist < bestDist) {
          bestDist = dist;
          candidate = n;
        }
      }
    }

    if (candidate) {
      candidate.hit = true;
      combo += 1;
      score += 1;
      speed += SPEED_STEP;
      spawnIntervalMs = Math.max(360, spawnIntervalMs - 8);
      updateHUD();
      const label = bestDist < 14 ? "PERFEITO! +1" : "BOA! +1";
      effects.push({
        x: candidate.x,
        y: HIT_Y - 16,
        text: label,
        color: "#4ade80",
        alpha: 1
      });
    } else {
      registerMiss("ERRO!", laneIdx);
    }
  }

  function triggerGameOver() {
    isGameOver = true;
    finalScoreEl.textContent = score;
    gameOverOverlay.classList.remove("hidden");
  }

  window.addEventListener("keydown", (e) => {
    const key = e.key.toLowerCase();
    if (["arrowup", "arrowdown", "arrowleft", "arrowright", " ", "w", "a", "s", "d"].includes(key)) {
      e.preventDefault();
    }
    if (isGameOver && (key === " " || key === "enter")) {
      initGame();
      return;
    }
    if (key === "arrowleft" || key === "a") handleAction("left");
    else if (key === "arrowdown" || key === "s") handleAction("down");
    else if (key === "arrowup" || key === "w") handleAction("up");
    else if (key === "arrowright" || key === "d") handleAction("right");
  }, { passive: false });

  LANES.forEach((lane) => {
    const btn = document.getElementById(`btn-${lane}`);
    btn.addEventListener("pointerdown", (e) => {
      e.preventDefault();
      handleAction(lane);
    });
  });

  canvas.addEventListener("pointerdown", (e) => {
    if (isGameOver) return;
    const rect = canvas.getBoundingClientRect();
    const clickX = ((e.clientX - rect.left) / rect.width) * W;
    const idx = Math.min(3, Math.max(0, Math.floor(clickX / LANE_W)));
    handleAction(LANES[idx]);
  });

  function update(now, dtFactor) {
    if (isGameOver) return;
    pulseTime += 0.08 * dtFactor;

    if (now - lastSpawnTime >= spawnIntervalMs) {
      spawnNote();
      lastSpawnTime = now;
    }

    for (const lane of LANES) {
      if (flashLane[lane] > 0) {
        flashLane[lane] = Math.max(0, flashLane[lane] - 0.09 * dtFactor);
      }
    }

    for (const n of notes) {
      if (!n.hit && !n.missed) {
        n.y += speed * dtFactor;
        if (n.y > HIT_Y + HIT_TOLERANCE + 10) {
          n.missed = true;
          registerMiss("PERDEU!", n.laneIdx);
          if (isGameOver) return;
        }
      }
    }

    notes = notes.filter((n) => !n.hit && !(n.missed && n.y > H + 40));

    for (const fx of effects) {
      fx.y -= 1.1 * dtFactor;
      fx.alpha -= 0.025 * dtFactor;
    }
    effects = effects.filter((fx) => fx.alpha > 0);
  }

  function drawBackground() {
    ctx.fillStyle = BG_COLOR;
    ctx.fillRect(0, 0, W, H);

    if (BG_STYLE === "checker") {
      const tile = 40;
      ctx.fillStyle = ACCENT_COLOR;
      for (let gx = 0; gx < W; gx += tile) {
        for (let gy = 0; gy < H; gy += tile) {
          if (((gx / tile) + (gy / tile)) % 2 === 0) {
            ctx.fillRect(gx, gy, tile, tile);
          }
        }
      }
    } else if (BG_STYLE === "ocean") {
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 2;
      for (let y = 40; y < H; y += 54) {
        ctx.beginPath();
        for (let x = 0; x <= W; x += 20) {
          const wy = y + Math.sin(x * 0.03 + pulseTime * 0.5 + y * 0.05) * 6;
          if (x === 0) ctx.moveTo(x, wy);
          else ctx.lineTo(x, wy);
        }
        ctx.stroke();
      }
    } else if (BG_STYLE === "space") {
      for (const s of STARS) {
        const twinkle = 0.45 + 0.55 * Math.sin(pulseTime * 0.7 + s.phase);
        ctx.fillStyle = `rgba(248, 250, 252, ${twinkle.toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        ctx.fill();
      }
    } else if (BG_STYLE === "circuit") {
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 1.5;
      const step = 52;
      for (let x = step; x < W; x += step) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, H);
        ctx.stroke();
      }
      for (let y = step; y < H; y += step) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
      }
    } else {
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 1;
      for (let i = 1; i < 4; i++) {
        ctx.beginPath();
        ctx.moveTo(i * LANE_W, 0);
        ctx.lineTo(i * LANE_W, H);
        ctx.stroke();
      }
    }
  }

  function draw() {
    drawBackground();

    LANES.forEach((lane, idx) => {
      const lx = idx * LANE_W;
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx, H);
      ctx.stroke();

      if (flashLane[lane] > 0) {
        ctx.fillStyle = `rgba(255, 255, 255, ${(flashLane[lane] * 0.14).toFixed(3)})`;
        ctx.fillRect(lx, 0, LANE_W, H);
      }

      const cx = lx + LANE_W / 2;
      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, HIT_Y, 26, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(15, 23, 42, 0.72)";
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = COLORS[lane];
      ctx.stroke();

      ctx.font = "bold 24px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = COLORS[lane];
      ctx.fillText(SYMBOLS[lane], cx, HIT_Y + 1);
      ctx.restore();
    });

    ctx.save();
    ctx.strokeStyle = COLORS.line;
    ctx.lineWidth = 2;
    ctx.setLineDash([8, 6]);
    ctx.beginPath();
    ctx.moveTo(0, HIT_Y);
    ctx.lineTo(W, HIT_Y);
    ctx.stroke();
    ctx.restore();

    for (const n of notes) {
      const col = COLORS[n.lane];
      ctx.save();
      ctx.beginPath();
      ctx.arc(n.x, n.y, 25, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
      ctx.fill();
      ctx.lineWidth = 3.5;
      ctx.strokeStyle = col;
      ctx.stroke();

      ctx.font = "bold 25px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = "#0f172a";
      ctx.fillText(SYMBOLS[n.lane], n.x, n.y + 1);
      ctx.restore();
    }

    for (const fx of effects) {
      ctx.save();
      ctx.globalAlpha = Math.max(0, fx.alpha);
      ctx.font = "bold 16px Arial";
      ctx.textAlign = "center";
      ctx.fillStyle = fx.color;
      ctx.fillText(fx.text, fx.x, fx.y);
      ctx.restore();
    }
  }

  function loop(now) {
    const dt = Math.min(32, now - lastFrameTime);
    lastFrameTime = now;
    const dtFactor = dt / 16.67;

    update(now, dtFactor);
    draw();
    if (!isGameOver) {
      animId = requestAnimationFrame(loop);
    }
  }

  restartBtn.addEventListener("click", initGame);
  initGame();
</script>
</body>
</html>
"""

rendered_html = (
    GAME_HTML
    .replace("__COLOR_LEFT__", e_cfg["left"])
    .replace("__COLOR_DOWN__", e_cfg["down"])
    .replace("__COLOR_UP__", e_cfg["up"])
    .replace("__COLOR_RIGHT__", e_cfg["right"])
    .replace("__COLOR_LINE__", e_cfg["line"])
    .replace("__BG_STYLE__", f_cfg["style"])
    .replace("__BG_COLOR__", f_cfg["bg"])
    .replace("__ACCENT_COLOR__", f_cfg["accent"])
    .replace("__BORDER_COLOR__", f_cfg["border"])
    .replace("__BASE_SPEED__", str(r_cfg["base_speed"]))
    .replace("__SPAWN_MS__", str(r_cfg["spawn_ms"]))
    .replace("__SPEED_STEP__", str(r_cfg["speed_step"]))
)

components.html(rendered_html, height=660, scrolling=False)
