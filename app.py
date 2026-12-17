import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Jogo da Cobrinha",
    page_icon="🐍",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
            max-width: 720px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.caption("Mova o **mouse** (ou **toque na tela** no celular) para guiar a cobrinha até as frutas.")

col1, col2 = st.columns(2)
with col1:
    cor_cobra = st.selectbox(
        "Cor da cobrinha",
        options=["Verde Clássico", "Azul Neon", "Roxo Galaxy", "Laranja Fogo", "Rosa Choque", "Dourado"],
        index=0,
    )
with col2:
    fundo_tema = st.selectbox(
        "Fundo do jogo",
        options=["Floresta Noturna", "Oceano Profundo", "Espaço Sideral", "Areia Clara"],
        index=0,
    )

CORES_MAP = {
    "Verde Clássico": {"head": "#4ade80", "body1": "#22c55e", "body2": "#16a34a"},
    "Azul Neon": {"head": "#60a5fa", "body1": "#3b82f6", "body2": "#2563eb"},
    "Roxo Galaxy": {"head": "#c084fc", "body1": "#a855f7", "body2": "#7e22ce"},
    "Laranja Fogo": {"head": "#fb923c", "body1": "#f97316", "body2": "#ea580c"},
    "Rosa Choque": {"head": "#f472b6", "body1": "#ec4899", "body2": "#db2777"},
    "Dourado": {"head": "#fde047", "body1": "#eab308", "body2": "#ca8a04"},
}

FUNDOS_MAP = {
    "Floresta Noturna": {"bg": "#0c2218", "grid": "rgba(134, 239, 172, 0.08)", "border": "#1f4d36"},
    "Oceano Profundo": {"bg": "#0b1f33", "grid": "rgba(125, 211, 252, 0.09)", "border": "#1e4b6e"},
    "Espaço Sideral": {"bg": "#110b24", "grid": "rgba(196, 181, 253, 0.09)", "border": "#3b2c63"},
    "Areia Clara": {"bg": "#e6dcc8", "grid": "rgba(92, 74, 48, 0.12)", "border": "#b5a486"},
}

c = CORES_MAP[cor_cobra]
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
    color: #4ade80;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #22c55e55;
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

  .fruit-badge {
    font-size: 24px;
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
    background: rgba(15, 23, 42, 0.86);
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
    color: #4ade80;
    margin: 4px 0;
  }

  .btn-restart {
    margin-top: 8px;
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
      <span>Fruta:</span>
      <span id="fruitIcon" class="fruit-badge">🍎</span>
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
    Sem obstáculos — as bordas conectam ao lado oposto. Evite colidir com o próprio corpo!
  </div>

<script>
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const fruitIconEl = document.getElementById("fruitIcon");
  const speedLabelEl = document.getElementById("speedLabel");
  const gameOverOverlay = document.getElementById("gameOverOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const restartBtn = document.getElementById("restartBtn");

  const SNAKE_HEAD = "__SNAKE_HEAD__";
  const SNAKE_BODY1 = "__SNAKE_BODY1__";
  const SNAKE_BODY2 = "__SNAKE_BODY2__";
  const BG_COLOR = "__BG_COLOR__";
  const GRID_COLOR = "__GRID_COLOR__";

  const FRUITS = ["🍎", "🍌", "🍇", "🍊", "🍓", "🍉", "🍍", "🍒", "🥝", "🍑"];

  const W = canvas.width;
  const H = canvas.height;
  const SEGMENT_RADIUS = 10;
  const FRUIT_RADIUS = 20;
  const SEGMENT_SPACING = 6;
  const BASE_SPEED = 1.65;
  const SPEED_STEP = 0.16;

  let snake = [];
  let angle = 0;
  let targetAngle = 0;
  let speed = BASE_SPEED;
  let score = 0;
  let fruitIndex = 0;
  let fruit = { x: W * 0.72, y: H * 0.5, emoji: FRUITS[0] };
  let isGameOver = false;
  let pointerActive = false;
  let pointerX = W * 0.75;
  let pointerY = H * 0.5;
  let animId = null;
  let pulseTime = 0;

  function initGame() {
    if (animId) cancelAnimationFrame(animId);

    score = 0;
    speed = BASE_SPEED;
    fruitIndex = 0;
    isGameOver = false;
    angle = 0;
    targetAngle = 0;
    pointerActive = false;

    snake = [];
    const startX = W / 2;
    const startY = H / 2;
    const initialSegments = 14;
    for (let i = 0; i < initialSegments; i++) {
      snake.push({ x: startX - i * SEGMENT_SPACING, y: startY });
    }

    spawnFruit(true);
    updateHUD();
    gameOverOverlay.classList.add("hidden");

    animId = requestAnimationFrame(loop);
  }

  function updateHUD() {
    scoreEl.textContent = score;
    fruitIconEl.textContent = fruit.emoji;
    const factor = (speed / BASE_SPEED).toFixed(1);
    speedLabelEl.textContent = `${factor}x`;
  }

  function spawnFruit(isFirst = false) {
    const margin = 48;
    let x, y, valid = false;
    let attempts = 0;

    if (!isFirst) {
      fruitIndex = (fruitIndex + 1) % FRUITS.length;
    }

    while (!valid && attempts < 100) {
      x = margin + Math.random() * (W - margin * 2);
      y = margin + Math.random() * (H - margin * 2);
      valid = true;
      for (const seg of snake) {
        const dx = seg.x - x;
        const dy = seg.y - y;
        if (Math.hypot(dx, dy) < 46) {
          valid = false;
          break;
        }
      }
      attempts++;
    }

    fruit = { x, y, emoji: FRUITS[fruitIndex] };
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
    pulseTime += 0.09;

    const head = snake[0];

    if (pointerActive) {
      let dx = pointerX - head.x;
      let dy = pointerY - head.y;
      if (Math.hypot(dx, dy) > 8) {
        targetAngle = Math.atan2(dy, dx);
      }
    }

    const diff = shortestAngleDiff(angle, targetAngle);
    const maxTurn = 0.14 + Math.min(speed * 0.015, 0.12);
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
    snake.unshift(newHead);

    for (let i = 1; i < snake.length; i++) {
      const prev = snake[i - 1];
      const curr = snake[i];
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

    const distFruit = Math.hypot(newHead.x - fruit.x, newHead.y - fruit.y);
    if (distFruit < SEGMENT_RADIUS + FRUIT_RADIUS) {
      score += 1;
      speed += SPEED_STEP;

      const growCount = 5;
      for (let g = 0; g < growCount; g++) {
        const tail = snake[snake.length - 1];
        snake.push({ x: tail.x, y: tail.y });
      }

      spawnFruit(false);
      updateHUD();
    } else {
      snake.pop();
    }

    const ignoreSegments = 12;
    for (let i = ignoreSegments; i < snake.length; i++) {
      const seg = snake[i];
      let dx = newHead.x - seg.x;
      let dy = newHead.y - seg.y;
      if (dx > W / 2) dx -= W;
      if (dx < -W / 2) dx += W;
      if (dy > H / 2) dy -= H;
      if (dy < -H / 2) dy += H;

      if (Math.hypot(dx, dy) < SEGMENT_RADIUS * 1.35) {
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

  function draw() {
    ctx.fillStyle = BG_COLOR;
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = GRID_COLOR;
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

    const pulse = Math.sin(pulseTime) * 4;
    ctx.save();
    ctx.beginPath();
    ctx.arc(fruit.x, fruit.y, FRUIT_RADIUS + 8 + pulse, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.20)";
    ctx.fill();

    ctx.beginPath();
    ctx.arc(fruit.x, fruit.y, FRUIT_RADIUS + 2, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#facc15";
    ctx.stroke();

    ctx.font = "34px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(fruit.emoji, fruit.x, fruit.y + 2);
    ctx.restore();

    for (let i = snake.length - 1; i >= 0; i--) {
      const seg = snake[i];
      const t = i / Math.max(snake.length - 1, 1);
      const r = i === 0 ? SEGMENT_RADIUS + 2 : SEGMENT_RADIUS * (1 - t * 0.25);

      ctx.beginPath();
      ctx.arc(seg.x, seg.y, r, 0, Math.PI * 2);
      if (i === 0) {
        ctx.fillStyle = SNAKE_HEAD;
      } else {
        ctx.fillStyle = i % 2 === 0 ? SNAKE_BODY1 : SNAKE_BODY2;
      }
      ctx.fill();
    }

    const head = snake[0];
    const eyeOffset = 5;
    const eyeAngle = 0.55;
    const leftEyeX = head.x + Math.cos(angle - eyeAngle) * eyeOffset;
    const leftEyeY = head.y + Math.sin(angle - eyeAngle) * eyeOffset;
    const rightEyeX = head.x + Math.cos(angle + eyeAngle) * eyeOffset;
    const rightEyeY = head.y + Math.sin(angle + eyeAngle) * eyeOffset;

    ctx.fillStyle = "#0f172a";
    ctx.beginPath();
    ctx.arc(leftEyeX, leftEyeY, 2.3, 0, Math.PI * 2);
    ctx.arc(rightEyeX, rightEyeY, 2.3, 0, Math.PI * 2);
    ctx.fill();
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
    .replace("__SNAKE_HEAD__", c["head"])
    .replace("__SNAKE_BODY1__", c["body1"])
    .replace("__SNAKE_BODY2__", c["body2"])
    .replace("__BG_COLOR__", f["bg"])
    .replace("__GRID_COLOR__", f["grid"])
    .replace("__BORDER_COLOR__", f["border"])
)

components.html(rendered_html, height=680, scrolling=False)
