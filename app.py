import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Pac-Man | Streamlit",
    page_icon="🟡",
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

st.title("🟡 Pac-Man")
st.caption("Guie com o **mouse**, **toque na tela** ou **teclado** (Setas ou **W, A, S, D**).")

col1, col2, col3 = st.columns(3)
with col1:
    cor_personagem = st.selectbox(
        "Cor do personagem",
        options=["Amarelo Clássico", "Azul Neon", "Verde Limão", "Rosa Choque", "Roxo Galaxy", "Laranja Fogo"],
        index=0,
    )
with col2:
    formato_personagem = st.selectbox(
        "Estilo do personagem",
        options=["Pac-Man Clássico", "Pac-Man Neon", "Pac-Man Robô", "Pac-Man Rei"],
        index=0,
    )
with col3:
    fundo_tema = st.selectbox(
        "Fundo do jogo",
        options=[
            "Arcade Noturno",
            "Espaço Sideral",
            "Oceano Profundo",
            "Floresta Noturna",
            "Tabuleiro Retrô",
            "Circuito Neon",
        ],
        index=0,
    )

CORES_MAP = {
    "Amarelo Clássico": {"main": "#facc15", "glow": "rgba(250, 204, 21, 0.35)", "tail": "#eab308"},
    "Azul Neon": {"main": "#38bdf8", "glow": "rgba(56, 189, 248, 0.35)", "tail": "#0284c7"},
    "Verde Limão": {"main": "#4ade80", "glow": "rgba(74, 222, 128, 0.35)", "tail": "#16a34a"},
    "Rosa Choque": {"main": "#f472b6", "glow": "rgba(244, 114, 182, 0.35)", "tail": "#db2777"},
    "Roxo Galaxy": {"main": "#c084fc", "glow": "rgba(192, 132, 252, 0.35)", "tail": "#9333ea"},
    "Laranja Fogo": {"main": "#fb923c", "glow": "rgba(251, 146, 60, 0.35)", "tail": "#ea580c"},
}

FORMATO_MAP = {
    "Pac-Man Clássico": "classic",
    "Pac-Man Neon": "neon",
    "Pac-Man Robô": "robot",
    "Pac-Man Rei": "king",
}

FUNDOS_MAP = {
    "Arcade Noturno": {
        "style": "arcade",
        "bg": "#090d16",
        "accent": "rgba(99, 102, 241, 0.14)",
        "border": "#312e81",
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

c = CORES_MAP[cor_personagem]
style_key = FORMATO_MAP[formato_personagem]
f = FUNDOS_MAP[fundo_tema]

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
    max-width: 560px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 10px 18px;
    margin-bottom: 12px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.25);
  }

  .hud-item {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 16px;
    font-weight: 600;
  }

  .score-badge {
    background: #0f172a;
    color: #facc15;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #facc1555;
    font-size: 18px;
    font-weight: 700;
    min-width: 44px;
    text-align: center;
  }

  .speed-badge {
    background: #0f172a;
    color: #38bdf8;
    padding: 4px 10px;
    border-radius: 8px;
    border: 1px solid #38bdf855;
    font-size: 14px;
    font-weight: 600;
  }

  .item-badge {
    font-size: 25px;
    line-height: 1;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 560px;
    aspect-ratio: 1 / 1;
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
    cursor: crosshair;
    touch-action: none;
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
    gap: 14px;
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
    font-size: 18px;
    color: #e2e8f0;
  }

  .final-score {
    font-size: 44px;
    font-weight: 800;
    color: #facc15;
    margin: 4px 0;
  }

  .btn-restart {
    margin-top: 8px;
    background: linear-gradient(135deg, #facc15, #eab308);
    color: #1e293b;
    border: none;
    border-radius: 10px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 6px 16px rgba(250, 204, 21, 0.35);
    transition: transform 0.12s ease, filter 0.12s ease;
  }

  .btn-restart:hover {
    transform: translateY(-2px);
    filter: brightness(1.08);
  }

  .btn-restart:active {
    transform: translateY(0);
  }

  .hint {
    margin-top: 10px;
    font-size: 13px;
    color: #94a3b8;
    text-align: center;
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
      <span>Alvo:</span>
      <span id="itemIcon" class="item-badge">🐺</span>
    </div>
    <div class="hud-item">
      <span>Vel:</span>
      <span id="speedLabel" class="speed-badge">1.0x</span>
    </div>
  </div>

  <div class="stage">
    <canvas id="gameCanvas" width="560" height="560"></canvas>

    <div id="gameOverOverlay" class="overlay hidden">
      <h2>Fim de Jogo</h2>
      <p>Placar final</p>
      <div id="finalScore" class="final-score">0</div>
      <button id="restartBtn" class="btn-restart">Reiniciar</button>
    </div>
  </div>

  <div class="hint">
    Sem obstáculos — as bordas conectam ao lado oposto. Evite colidir com o próprio rastro!
  </div>

<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const itemIconEl = document.getElementById("itemIcon");
  const speedLabelEl = document.getElementById("speedLabel");
  const gameOverOverlay = document.getElementById("gameOverOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const restartBtn = document.getElementById("restartBtn");

  const PAC_COLOR = "__PAC_COLOR__";
  const PAC_GLOW = "__PAC_GLOW__";
  const PAC_TAIL = "__PAC_TAIL__";
  const PAC_STYLE = "__PAC_STYLE__";
  const BG_STYLE = "__BG_STYLE__";
  const BG_COLOR = "__BG_COLOR__";
  const ACCENT_COLOR = "__ACCENT_COLOR__";

  const GOODIES = [
    "🐺", // lobo
    "🐰", // coelho
    "🐷", // porco
    "🦦", // furão / lontra
    "🐿️", // esquilo
    "🐥", // pintinho
    "🐶", // cachorro
    "🦊", // raposa
    "🍎", "🍩", "🍓", "🧁", "🍉",
    "🍪", "🍍", "🍭", "🍒", "🍫",
    "🍌", "🍬", "🥝", "🍦", "🍑", "🍨"
  ];

  const STARS = Array.from({ length: 42 }, (_, idx) => ({
    x: ((idx * 97 + 31) % 520) + 20,
    y: ((idx * 151 + 57) % 520) + 20,
    r: (idx % 3) + 1.2,
    phase: idx * 0.7
  }));

  const W = canvas.width;
  const H = canvas.height;
  const BASE_RADIUS = 16;
  const ITEM_RADIUS = 20;
  const BASE_SPEED = 1.75;
  const SPEED_STEP = 0.16;
  const SEGMENT_SPACING = 9;

  let trail = [];
  let angle = 0;
  let targetAngle = 0;
  let speed = BASE_SPEED;
  let score = 0;
  let itemIndex = 0;
  let item = { x: W * 0.72, y: H * 0.5, emoji: GOODIES[0] };
  let isGameOver = false;
  let pointerActive = false;
  let pointerX = W * 0.75;
  let pointerY = H * 0.5;
  let animId = null;
  let pulseTime = 0;

  const keysPressed = {
    up: false,
    down: false,
    left: false,
    right: false
  };

  function hasKeyboardInput() {
    return keysPressed.up || keysPressed.down || keysPressed.left || keysPressed.right;
  }

  function updateTargetFromKeys() {
    let kx = 0;
    let ky = 0;
    if (keysPressed.left) kx -= 1;
    if (keysPressed.right) kx += 1;
    if (keysPressed.up) ky -= 1;
    if (keysPressed.down) ky += 1;

    if (kx !== 0 || ky !== 0) {
      targetAngle = Math.atan2(ky, kx);
      pointerActive = false;
    }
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

    if (key === "arrowup" || key === "w") keysPressed.up = true;
    if (key === "arrowdown" || key === "s") keysPressed.down = true;
    if (key === "arrowleft" || key === "a") keysPressed.left = true;
    if (key === "arrowright" || key === "d") keysPressed.right = true;

    updateTargetFromKeys();
  }, { passive: false });

  window.addEventListener("keyup", (e) => {
    const key = e.key.toLowerCase();
    if (key === "arrowup" || key === "w") keysPressed.up = false;
    if (key === "arrowdown" || key === "s") keysPressed.down = false;
    if (key === "arrowleft" || key === "a") keysPressed.left = false;
    if (key === "arrowright" || key === "d") keysPressed.right = false;

    updateTargetFromKeys();
  });

  function initGame() {
    if (animId) cancelAnimationFrame(animId);

    score = 0;
    speed = BASE_SPEED;
    itemIndex = 0;
    isGameOver = false;
    angle = 0;
    targetAngle = 0;
    pointerActive = false;
    keysPressed.up = false;
    keysPressed.down = false;
    keysPressed.left = false;
    keysPressed.right = false;

    trail = [];
    const startX = W / 2;
    const startY = H / 2;
    const initialSegments = 8;
    for (let i = 0; i < initialSegments; i++) {
      trail.push({ x: startX - i * SEGMENT_SPACING, y: startY });
    }

    spawnItem(true);
    updateHUD();
    gameOverOverlay.classList.add("hidden");

    animId = requestAnimationFrame(loop);
  }

  function updateHUD() {
    scoreEl.textContent = score;
    itemIconEl.textContent = item.emoji;
    const factor = (speed / BASE_SPEED).toFixed(1);
    speedLabelEl.textContent = `${factor}x`;
  }

  function spawnItem(isFirst = false) {
    const margin = 52;
    let x, y, valid = false;
    let attempts = 0;

    if (!isFirst) {
      itemIndex = (itemIndex + 1) % GOODIES.length;
    }

    while (!valid && attempts < 100) {
      x = margin + Math.random() * (W - margin * 2);
      y = margin + Math.random() * (H - margin * 2);
      valid = true;
      for (const seg of trail) {
        if (Math.hypot(seg.x - x, seg.y - y) < 52) {
          valid = false;
          break;
        }
      }
      attempts++;
    }

    item = { x, y, emoji: GOODIES[itemIndex] };
  }

  function getCanvasCoords(clientX, clientY) {
    const rect = canvas.getBoundingClientRect();
    const scaleX = W / rect.width;
    const scaleY = H / rect.height;
    return {
      x: (clientX - rect.left) * scaleX,
      y: (clientY - rect.top) * scaleY
    };
  }

  canvas.addEventListener("mousemove", (e) => {
    const pos = getCanvasCoords(e.clientX, e.clientY);
    pointerX = pos.x;
    pointerY = pos.y;
    pointerActive = true;
  });

  function handleTouch(e) {
    if (e.touches && e.touches.length > 0) {
      e.preventDefault();
      const touch = e.touches[0];
      const pos = getCanvasCoords(touch.clientX, touch.clientY);
      pointerX = pos.x;
      pointerY = pos.y;
      pointerActive = true;
    }
  }
  canvas.addEventListener("touchstart", handleTouch, { passive: false });
  canvas.addEventListener("touchmove", handleTouch, { passive: false });

  function shortestAngleDiff(current, target) {
    let diff = (target - current + Math.PI) % (Math.PI * 2) - Math.PI;
    return diff < -Math.PI ? diff + Math.PI * 2 : diff;
  }

  function update() {
    if (isGameOver) return;
    pulseTime += 0.12;

    const head = trail[0];

    if (hasKeyboardInput()) {
      updateTargetFromKeys();
    } else if (pointerActive) {
      const dx = pointerX - head.x;
      const dy = pointerY - head.y;
      if (Math.hypot(dx, dy) > 8) {
        targetAngle = Math.atan2(dy, dx);
      }
    }

    const diff = shortestAngleDiff(angle, targetAngle);
    const maxTurn = 0.15 + Math.min(speed * 0.015, 0.12);
    if (Math.abs(diff) <= maxTurn) {
      angle = targetAngle;
    } else {
      angle += Math.sign(diff) * maxTurn;
    }

    let newX = head.x + Math.cos(angle) * speed;
    let newY = head.y + Math.sin(angle) * speed;

    if (newX < 0) newX += W;
    if (newX > W) newX -= W;
    if (newY < 0) newY += H;
    if (newY > H) newY -= H;

    const newHead = { x: newX, y: newY };
    trail.unshift(newHead);

    for (let i = 1; i < trail.length; i++) {
      const prev = trail[i - 1];
      const curr = trail[i];
      let dx = prev.x - curr.x;
      let dy = prev.y - curr.y;

      if (dx > W / 2) dx -= W;
      if (dx < -W / 2) dx += W;
      if (dy > H / 2) dy -= H;
      if (dy < -H / 2) dy += H;

      const dist = Math.hypot(dx, dy);
      if (dist > SEGMENT_SPACING) {
        const ratio = SEGMENT_SPACING / dist;
        curr.x = prev.x - dx * ratio;
        curr.y = prev.y - dy * ratio;
        if (curr.x < 0) curr.x += W;
        if (curr.x > W) curr.x -= W;
        if (curr.y < 0) curr.y += H;
        if (curr.y > H) curr.y -= H;
      }
    }

    const headRadius = BASE_RADIUS + Math.min(score * 0.45, 10);
    const distItem = Math.hypot(newHead.x - item.x, newHead.y - item.y);

    if (distItem < headRadius + ITEM_RADIUS) {
      score += 1;
      speed += SPEED_STEP;

      const growCount = 4;
      for (let g = 0; g < growCount; g++) {
        const last = trail[trail.length - 1];
        trail.push({ x: last.x, y: last.y });
      }

      spawnItem(false);
      updateHUD();
    } else {
      trail.pop();
    }

    const ignoreSegments = 10;
    for (let i = ignoreSegments; i < trail.length; i++) {
      const seg = trail[i];
      let dx = newHead.x - seg.x;
      let dy = newHead.y - seg.y;
      if (dx > W / 2) dx -= W;
      if (dx < -W / 2) dx += W;
      if (dy > H / 2) dy -= H;
      if (dy < -H / 2) dy += H;

      if (Math.hypot(dx, dy) < headRadius * 0.85) {
        triggerGameOver();
        return;
      }
    }
  }

  function triggerGameOver() {
    isGameOver = true;
    finalScoreEl.textContent = score;
    gameOverOverlay.classList.remove("hidden");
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
      for (let y = 45; y < H; y += 52) {
        ctx.beginPath();
        for (let x = 0; x <= W; x += 20) {
          const wy = y + Math.sin(x * 0.03 + pulseTime * 0.4 + y * 0.05) * 6;
          if (x === 0) ctx.moveTo(x, wy);
          else ctx.lineTo(x, wy);
        }
        ctx.stroke();
      }
    } else if (BG_STYLE === "space") {
      for (const s of STARS) {
        const twinkle = 0.45 + 0.55 * Math.sin(pulseTime * 0.6 + s.phase);
        ctx.fillStyle = `rgba(248, 250, 252, ${twinkle.toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        ctx.fill();
      }
    } else if (BG_STYLE === "circuit") {
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 1.5;
      const step = 56;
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
      ctx.fillStyle = ACCENT_COLOR;
      for (let x = step; x < W; x += step) {
        for (let y = step; y < H; y += step) {
          ctx.beginPath();
          ctx.arc(x, y, 3.2, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    } else {
      ctx.strokeStyle = ACCENT_COLOR;
      ctx.lineWidth = 1;
      const grid = 40;
      for (let x = grid; x < W; x += grid) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, H);
        ctx.stroke();
      }
      for (let y = grid; y < H; y += grid) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(W, y);
        ctx.stroke();
      }
    }
  }

  function drawPacManHead(x, y, r) {
    const mouthOpen = 0.22 + Math.abs(Math.sin(pulseTime * 1.4)) * 0.42;

    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);

    if (PAC_STYLE === "neon") {
      ctx.shadowColor = PAC_COLOR;
      ctx.shadowBlur = 18;
    }

    ctx.fillStyle = PAC_COLOR;
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.arc(0, 0, r, mouthOpen, Math.PI * 2 - mouthOpen);
    ctx.closePath();
    ctx.fill();

    if (PAC_STYLE === "neon") {
      ctx.shadowBlur = 0;
      ctx.strokeStyle = "#ffffff";
      ctx.lineWidth = 2;
      ctx.stroke();
    }

    if (PAC_STYLE === "robot") {
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(r * 0.12, -r * 0.52, r * 0.34, r * 0.24);
      ctx.fillStyle = "#38bdf8";
      ctx.fillRect(r * 0.18, -r * 0.46, r * 0.22, r * 0.12);
    } else {
      ctx.fillStyle = "#0f172a";
      ctx.beginPath();
      ctx.arc(r * 0.15, -r * 0.48, Math.max(2.6, r * 0.15), 0, Math.PI * 2);
      ctx.fill();
    }

    if (PAC_STYLE === "king") {
      ctx.fillStyle = "#facc15";
      ctx.strokeStyle = "#92400e";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(-r * 0.35, -r * 0.78);
      ctx.lineTo(-r * 0.22, -r * 1.25);
      ctx.lineTo(0, -r * 0.96);
      ctx.lineTo(r * 0.22, -r * 1.25);
      ctx.lineTo(r * 0.35, -r * 0.78);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }

    ctx.restore();
  }

  function draw() {
    drawBackground();

    const pulse = Math.sin(pulseTime) * 4;
    ctx.save();
    ctx.beginPath();
    ctx.arc(item.x, item.y, ITEM_RADIUS + 8 + pulse, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.22)";
    ctx.fill();

    ctx.beginPath();
    ctx.arc(item.x, item.y, ITEM_RADIUS + 2, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.95)";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#facc15";
    ctx.stroke();

    ctx.font = "34px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(item.emoji, item.x, item.y + 2);
    ctx.restore();

    for (let i = trail.length - 1; i >= 1; i--) {
      const seg = trail[i];
      const t = i / Math.max(trail.length - 1, 1);
      const r = Math.max(5, (BASE_RADIUS * 0.58) * (1 - t * 0.45));
      ctx.fillStyle = i % 2 === 0 ? PAC_TAIL : PAC_GLOW;
      ctx.beginPath();
      ctx.arc(seg.x, seg.y, r, 0, Math.PI * 2);
      ctx.fill();
    }

    const head = trail[0];
    const headRadius = BASE_RADIUS + Math.min(score * 0.45, 10);
    drawPacManHead(head.x, head.y, headRadius);
  }

  function loop() {
    update();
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
    .replace("__PAC_COLOR__", c["main"])
    .replace("__PAC_GLOW__", c["glow"])
    .replace("__PAC_TAIL__", c["tail"])
    .replace("__PAC_STYLE__", style_key)
    .replace("__BG_STYLE__", f["style"])
    .replace("__BG_COLOR__", f["bg"])
    .replace("__ACCENT_COLOR__", f["accent"])
    .replace("__BORDER_COLOR__", f["border"])
)

components.html(rendered_html, height=700, scrolling=False)
