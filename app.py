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
            max-width: 740px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.caption("Mova o **mouse** (ou **toque na tela** no celular) para guiar a cobrinha até os alvos.")

col1, col2, col3 = st.columns(3)
with col1:
    cor_cobra = st.selectbox(
        "Cor da cobrinha",
        options=["Verde Clássico", "Azul Neon", "Roxo Galaxy", "Laranja Fogo", "Rosa Choque", "Dourado"],
        index=0,
    )
with col2:
    formato_cobra = st.selectbox(
        "Formato da cobrinha",
        options=["Orgânico (Círculos)", "Geométrico (Blocos)", "Diamante", "Estrela", "Dragão"],
        index=0,
    )
with col3:
    fundo_tema = st.selectbox(
        "Fundo do jogo",
        options=[
            "Floresta Noturna",
            "Oceano Profundo",
            "Espaço Sideral",
            "Areia Clara",
            "Tabuleiro Retrô",
            "Circuito Neon",
        ],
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

FORMATO_MAP = {
    "Orgânico (Círculos)": "circle",
    "Geométrico (Blocos)": "square",
    "Diamante": "diamond",
    "Estrela": "star",
    "Dragão": "dragon",
}

FUNDOS_MAP = {
    "Floresta Noturna": {
        "style": "forest",
        "bg": "#0c2218",
        "accent": "rgba(134, 239, 172, 0.10)",
        "border": "#1f4d36",
    },
    "Oceano Profundo": {
        "style": "ocean",
        "bg": "#091e36",
        "accent": "rgba(56, 189, 248, 0.12)",
        "border": "#1d4ed8",
    },
    "Espaço Sideral": {
        "style": "space",
        "bg": "#0e0820",
        "accent": "rgba(216, 180, 254, 0.16)",
        "border": "#4c1d95",
    },
    "Areia Clara": {
        "style": "sand",
        "bg": "#e8dec8",
        "accent": "rgba(120, 92, 54, 0.13)",
        "border": "#b5a07d",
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

c = CORES_MAP[cor_cobra]
shape_key = FORMATO_MAP[formato_cobra]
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
    Sem obstáculos — as bordas conectam ao lado oposto. Evite colidir com o próprio corpo!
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

  const SNAKE_HEAD = "__SNAKE_HEAD__";
  const SNAKE_BODY1 = "__SNAKE_BODY1__";
  const SNAKE_BODY2 = "__SNAKE_BODY2__";
  const SNAKE_SHAPE = "__SNAKE_SHAPE__";
  const BG_STYLE = "__BG_STYLE__";
  const BG_COLOR = "__BG_COLOR__";
  const ACCENT_COLOR = "__ACCENT_COLOR__";

  // 8 bichinhos solicitados + frutas e guloseimas (troca a cada ponto)
  const GOODIES = [
    "🐺", // lobo
    "🐰", // coelho
    "🐷", // porco
    "🦦", // furão (aproximação em emoji)
    "🐿️", // esquilo
    "🐥", // pintinho
    "🐶", // cachorro
    "🦊", // raposa
    "🍎", "🍩", "🍓", "🧁", "🍉",
    "🍪", "🍍", "🍭", "🍒", "🍫",
    "🍌", "🍬", "🥝", "🍦", "🍑", "🍨"
  ];

  // Pontos decorativos fixos para fundos criativos
  const STARS = Array.from({ length: 42 }, (_, idx) => ({
    x: ((idx * 97 + 31) % 520) + 20,
    y: ((idx * 151 + 57) % 520) + 20,
    r: (idx % 3) + 1.2,
    phase: idx * 0.7
  }));

  const W = canvas.width;
  const H = canvas.height;
  const SEGMENT_RADIUS = 10;
  const ITEM_RADIUS = 20;
  const SEGMENT_SPACING = 6;
  const BASE_SPEED = 1.65;
  const SPEED_STEP = 0.16;

  let snake = [];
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

  function initGame() {
    if (animId) cancelAnimationFrame(animId);

    score = 0;
    speed = BASE_SPEED;
    itemIndex = 0;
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
    const margin = 48;
    let x, y, valid = false;
    let attempts = 0;

    if (!isFirst) {
      itemIndex = (itemIndex + 1) % GOODIES.length;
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

    const distItem = Math.hypot(newHead.x - item.x, newHead.y - item.y);
    if (distItem < SEGMENT_RADIUS + ITEM_RADIUS) {
      score += 1;
      speed += SPEED_STEP;

      const growCount = 5;
      for (let g = 0; g < growCount; g++) {
        const tail = snake[snake.length - 1];
        snake.push({ x: tail.x, y: tail.y });
      }

      spawnItem(false);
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
          const wy = y + Math.sin(x * 0.03 + pulseTime * 0.6 + y * 0.05) * 6;
          if (x === 0) ctx.moveTo(x, wy);
          else ctx.lineTo(x, wy);
        }
        ctx.stroke();
      }
    } else if (BG_STYLE === "space") {
      for (const s of STARS) {
        const twinkle = 0.45 + 0.55 * Math.sin(pulseTime * 0.8 + s.phase);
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

  function drawSegmentShape(x, y, r, rotAngle, fillStyle, isHead) {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(rotAngle);
    ctx.fillStyle = fillStyle;

    if (SNAKE_SHAPE === "square") {
      const size = r * 1.85;
      ctx.beginPath();
      ctx.roundRect(-size / 2, -size / 2, size, size, isHead ? 6 : 4);
      ctx.fill();
    } else if (SNAKE_SHAPE === "diamond") {
      const d = r * 1.28;
      ctx.beginPath();
      ctx.moveTo(d * 1.15, 0);
      ctx.lineTo(0, d);
      ctx.lineTo(-d * 1.15, 0);
      ctx.lineTo(0, -d);
      ctx.closePath();
      ctx.fill();
    } else if (SNAKE_SHAPE === "star") {
      const spikes = 5;
      const outerR = r * 1.25;
      const innerR = r * 0.62;
      ctx.beginPath();
      for (let p = 0; p < spikes * 2; p++) {
        const rad = p % 2 === 0 ? outerR : innerR;
        const a = (p * Math.PI) / spikes;
        const px = Math.cos(a) * rad;
        const py = Math.sin(a) * rad;
        if (p === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.closePath();
      ctx.fill();
    } else if (SNAKE_SHAPE === "dragon") {
      ctx.beginPath();
      ctx.arc(0, 0, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(-r * 0.3, -r * 0.8);
      ctx.lineTo(0, -r * 1.45);
      ctx.lineTo(r * 0.3, -r * 0.8);
      ctx.moveTo(-r * 0.3, r * 0.8);
      ctx.lineTo(0, r * 1.45);
      ctx.lineTo(r * 0.3, r * 0.8);
      ctx.fill();
    } else {
      ctx.beginPath();
      ctx.arc(0, 0, r, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.restore();
  }

  function draw() {
    drawBackground();

    // Alvo com destaque visual pulsante
    const pulse = Math.sin(pulseTime) * 4;
    ctx.save();
    ctx.beginPath();
    ctx.arc(item.x, item.y, ITEM_RADIUS + 8 + pulse, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.22)";
    ctx.fill();

    ctx.beginPath();
    ctx.arc(item.x, item.y, ITEM_RADIUS + 2, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
    ctx.fill();
    ctx.lineWidth = 3;
    ctx.strokeStyle = "#facc15";
    ctx.stroke();

    ctx.font = "34px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(item.emoji, item.x, item.y + 2);
    ctx.restore();

    // Corpo da cobrinha (da cauda para a cabeça)
    for (let i = snake.length - 1; i >= 0; i--) {
      const seg = snake[i];
      const prev = snake[Math.max(i - 1, 0)];
      const segAngle = i === 0 ? angle : Math.atan2(prev.y - seg.y, prev.x - seg.x);
      const t = i / Math.max(snake.length - 1, 1);
      const r = i === 0 ? SEGMENT_RADIUS + 2 : SEGMENT_RADIUS * (1 - t * 0.22);
      const color = i === 0 ? SNAKE_HEAD : (i % 2 === 0 ? SNAKE_BODY1 : SNAKE_BODY2);
      drawSegmentShape(seg.x, seg.y, r, segAngle, color, i === 0);
    }

    // Olhos na cabeça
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
    .replace("__SNAKE_SHAPE__", shape_key)
    .replace("__BG_STYLE__", f["style"])
    .replace("__BG_COLOR__", f["bg"])
    .replace("__ACCENT_COLOR__", f["accent"])
)

components.html(rendered_html, height=700, scrolling=False)
