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

GAME_HTML = """
<!DOCTYPE html>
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
    font-size: 22px;
    line-height: 1;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 560px;
    aspect-ratio: 1 / 1;
    border-radius: 14px;
    overflow: hidden;
    border: 2px solid #334155;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
    touch-action: none;
    background: #0f172a;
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

  // Lista de frutas (muda a cada ponto)
  const FRUITS = ["🍎", "🍌", "🍇", "🍊", "🍓", "🍉", "🍍", "🍒", "🥝", "🍑"];

  const W = canvas.width;
  const H = canvas.height;
  const SEGMENT_RADIUS = 10;
  const FRUIT_RADIUS = 14;
  const SEGMENT_SPACING = 6; // distância entre centros dos segmentos
  const BASE_SPEED = 1.65;   // velocidade inicial baixa (px/frame)
  const SPEED_STEP = 0.16;   // aumento de velocidade a cada fruta

  let snake = [];
  let angle = 0;             // ângulo atual (radianos)
  let targetAngle = 0;       // ângulo desejado (mouse / touch)
  let speed = BASE_SPEED;
  let score = 0;
  let fruitIndex = 0;
  let fruit = { x: W * 0.72, y: H * 0.5, emoji: FRUITS[0] };
  let isGameOver = false;
  let pointerActive = false;
  let pointerX = W * 0.75;
  let pointerY = H * 0.5;
  let animId = null;

  function initGame() {
    if (animId) cancelAnimationFrame(animId);

    score = 0;
    speed = BASE_SPEED;
    fruitIndex = 0;
    isGameOver = false;
    angle = 0;
    targetAngle = 0;
    pointerActive = false;

    // Inicializa cobrinha no centro (tamanho inicial moderado)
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
    const margin = 42;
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
        if (Math.hypot(dx, dy) < 40) {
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

  // Controle via mouse
  canvas.addEventListener("mousemove", (e) => {
    const pos = getCanvasCoords(e.clientX, e.clientY);
    pointerX = pos.x;
    pointerY = pos.y;
    pointerActive = true;
  });

  // Controle via toque (mobile)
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

    const head = snake[0];

    // Atualiza ângulo suave em direção ao ponteiro/toque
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

    // Move a cabeça com wrap-around (tela aberta, sem obstáculos)
    let newX = head.x + Math.cos(angle) * speed;
    let newY = head.y + Math.sin(angle) * speed;

    let wrapped = false;
    if (newX < 0) { newX += W; wrapped = true; }
    if (newX > W) { newX -= W; wrapped = true; }
    if (newY < 0) { newY += H; wrapped = true; }
    if (newY > H) { newY -= H; wrapped = true; }

    const newHead = { x: newX, y: newY, wrapped };
    snake.unshift(newHead);

    // Ajusta os segmentos do corpo para manter espaçamento uniforme
    for (let i = 1; i < snake.length; i++) {
      const prev = snake[i - 1];
      const curr = snake[i];
      let dx = prev.x - curr.x;
      let dy = prev.y - curr.y;

      // Corrige distância caso tenha atravessado a borda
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

    // Verifica se comeu a fruta
    const distFruit = Math.hypot(newHead.x - fruit.x, newHead.y - fruit.y);
    if (distFruit < SEGMENT_RADIUS + FRUIT_RADIUS) {
      score += 1;
      speed += SPEED_STEP;

      // Aumenta o tamanho da cobrinha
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

    // Verifica colisão com o próprio corpo (ignora os primeiros segmentos próximos à cabeça)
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
    // Fundo limpo com grade sutil
    ctx.fillStyle = "#0f172a";
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(148, 163, 184, 0.06)";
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

    // Desenha a fruta com brilho suave
    ctx.save();
    ctx.beginPath();
    ctx.arc(fruit.x, fruit.y, FRUIT_RADIUS + 4, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(250, 204, 21, 0.14)";
    ctx.fill();
    ctx.font = "28px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(fruit.emoji, fruit.x, fruit.y + 1);
    ctx.restore();

    // Desenha o corpo da cobrinha (da cauda para a cabeça)
    for (let i = snake.length - 1; i >= 0; i--) {
      const seg = snake[i];
      const t = i / Math.max(snake.length - 1, 1);
      const r = i === 0 ? SEGMENT_RADIUS + 2 : SEGMENT_RADIUS * (1 - t * 0.25);

      ctx.beginPath();
      ctx.arc(seg.x, seg.y, r, 0, Math.PI * 2);
      if (i === 0) {
        ctx.fillStyle = "#4ade80";
      } else {
        ctx.fillStyle = i % 2 === 0 ? "#22c55e" : "#16a34a";
      }
      ctx.fill();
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

  // Inicia o jogo automaticamente ao abrir
  initGame();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=680, scrolling=False)
