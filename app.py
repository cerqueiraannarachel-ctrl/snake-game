import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Corrida Zumbi Infinita | Streamlit",
    page_icon="🏃‍♂️",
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

st.title("🏃‍♂️ Corrida Zumbi Infinita")
st.caption("Corra pelas 3 trilhas com **Setas** ou **A / D** (e **W / Espaço** para pular), ou use **toque / mouse** nos botões abaixo.")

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
    background: #18181b;
    border: 1px solid #3f3f46;
    border-radius: 12px;
    padding: 10px 18px;
    margin-bottom: 10px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.45);
    gap: 8px;
    flex-wrap: wrap;
  }

  .hud-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 15px;
    font-weight: 700;
  }

  .score-badge {
    background: #09090b;
    color: #facc15;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #facc1566;
    font-size: 17px;
    font-weight: 800;
  }

  .chest-badge {
    background: #09090b;
    color: #fb923c;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #fb923c66;
    font-size: 15px;
    font-weight: 800;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 560px;
    height: 470px;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid #7f1d1d;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.75);
    background: #090d0c;
    outline: none;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
    cursor: pointer;
    touch-action: manipulation;
  }

  .controls-bar {
    width: 100%;
    max-width: 560px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-top: 10px;
    touch-action: manipulation;
  }

  .ctrl-btn {
    background: #18181b;
    color: #f4f4f5;
    border: 2px solid #52525b;
    border-radius: 10px;
    padding: 11px 8px;
    font-size: 16px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.35);
    transition: transform 0.08s ease, background 0.1s ease;
    touch-action: manipulation;
  }

  .ctrl-btn:active {
    transform: scale(0.95);
    background: #27272a;
  }

  .overlay {
    position: absolute;
    inset: 0;
    background: rgba(9, 9, 11, 0.92);
    backdrop-filter: blur(4px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 24px;
    gap: 10px;
    z-index: 10;
  }

  .overlay.hidden {
    display: none;
  }

  .jumpscare-emoji {
    font-size: 72px;
    line-height: 1.05;
    animation: shake 0.25s infinite;
  }

  @keyframes shake {
    0% { transform: translate(0, 0) rotate(-3deg); }
    50% { transform: translate(3px, -2px) rotate(3deg); }
    100% { transform: translate(-3px, 2px) rotate(-2deg); }
  }

  .overlay h2 {
    margin: 0;
    font-size: 34px;
    color: #ef4444;
    letter-spacing: 1px;
  }

  .overlay p {
    margin: 0;
    font-size: 17px;
    color: #e4e4e7;
  }

  .points-box {
    font-size: 38px;
    font-weight: 900;
    color: #facc15;
    margin: 4px 0;
  }

  .btn-restart {
    margin-top: 8px;
    background: linear-gradient(135deg, #dc2626, #991b1b);
    color: #ffffff;
    border: 1px solid #fca5a5;
    border-radius: 10px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(220, 38, 38, 0.45);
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
      <span>Pontos:</span>
      <span id="score" class="score-badge">0</span>
    </div>
    <div class="hud-item">
      <span>Baús:</span>
      <span id="chests" class="chest-badge">0</span>
    </div>
    <div class="hud-item">
      <span>Vel:</span>
      <span id="speedLabel" style="color:#4ade80;">1.0x</span>
    </div>
  </div>

  <div id="stageBox" class="stage" tabindex="0">
    <canvas id="gameCanvas" width="560" height="470"></canvas>

    <div id="gameOverOverlay" class="overlay hidden">
      <div class="jumpscare-emoji">🧟‍♂️</div>
      <h2>Game Over</h2>
      <p>Um zumbi te alcançou na pista!</p>
      <div id="finalPoints" class="points-box">0 pontos</div>
      <button id="restartBtn" class="btn-restart" type="button">Reiniciar</button>
    </div>
  </div>

  <div class="controls-bar">
    <button id="btnLeft" class="ctrl-btn" type="button">◀ Esquerda</button>
    <button id="btnJump" class="ctrl-btn" type="button">▲ Pular</button>
    <button id="btnRight" class="ctrl-btn" type="button">Direita ▶</button>
  </div>

<script>
  const stageBox = document.getElementById("stageBox");
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const chestsEl = document.getElementById("chests");
  const speedLabelEl = document.getElementById("speedLabel");
  const gameOverOverlay = document.getElementById("gameOverOverlay");
  const finalPointsEl = document.getElementById("finalPoints");
  const restartBtn = document.getElementById("restartBtn");

  const W = canvas.width;
  const H = canvas.height;
  const LANES_X = [W * 0.24, W * 0.5, W * 0.76];
  const BASE_SPEED = 4.2;
  const GROUND_Y = H - 78;

  let lane = 1;
  let heroX = LANES_X[1];
  let heroY = GROUND_Y;
  let heroVy = 0;
  let isJumping = false;
  let runCycle = 0;
  let roadOffset = 0;

  let entities = [];
  let popups = [];
  let score = 0;
  let chestsOpened = 0;
  let speed = BASE_SPEED;
  let spawnTimer = 0;
  let isGameOver = false;
  let animId = null;

  function focusGame() {
    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
  }

  function initGame() {
    if (animId) cancelAnimationFrame(animId);
    lane = 1;
    heroX = LANES_X[1];
    heroY = GROUND_Y;
    heroVy = 0;
    isJumping = false;
    runCycle = 0;
    roadOffset = 0;
    entities = [];
    popups = [];
    score = 0;
    chestsOpened = 0;
    speed = BASE_SPEED;
    spawnTimer = 28;
    isGameOver = false;
    updateHUD();
    gameOverOverlay.classList.add("hidden");
    focusGame();
    animId = requestAnimationFrame(loop);
  }

  function updateHUD() {
    scoreEl.textContent = score;
    chestsEl.textContent = chestsOpened;
    speedLabelEl.textContent = `${(speed / BASE_SPEED).toFixed(1)}x`;
  }

  function moveLane(delta) {
    if (isGameOver) return;
    focusGame();
    lane = Math.min(2, Math.max(0, lane + delta));
  }

  function jumpHero() {
    if (isGameOver) return;
    focusGame();
    if (!isJumping) {
      isJumping = true;
      heroVy = -11.5;
    }
  }

  function spawnRow() {
    const chosenLane = Math.floor(Math.random() * 3);
    const roll = Math.random();

    if (roll < 0.44) {
      entities.push({
        type: "zombie",
        lane: chosenLane,
        x: LANES_X[chosenLane],
        y: -36,
        bob: Math.random() * Math.PI * 2
      });
    } else if (roll < 0.82) {
      entities.push({
        type: "coin",
        lane: chosenLane,
        x: LANES_X[chosenLane],
        y: -30,
        spin: 0
      });
    } else {
      entities.push({
        type: "chest",
        lane: chosenLane,
        x: LANES_X[chosenLane],
        y: -34,
        glow: 0
      });
    }

    // Chance de moeda extra em outra trilha livre
    if (Math.random() < 0.45) {
      const otherLane = (chosenLane + 1 + Math.floor(Math.random() * 2)) % 3;
      entities.push({
        type: "coin",
        lane: otherLane,
        x: LANES_X[otherLane],
        y: -85,
        spin: 1.2
      });
    }
  }

  function triggerGameOver() {
    isGameOver = true;
    finalPointsEl.textContent = `${score} ${score === 1 ? "ponto" : "pontos"}`;
    gameOverOverlay.classList.remove("hidden");
  }

  window.addEventListener("keydown", (e) => {
    const key = (e.key || "").toLowerCase();
    if (["arrowleft", "arrowright", "arrowup", " ", "a", "d", "w", "enter"].includes(key)) {
      e.preventDefault();
    }
    if (e.repeat) return;
    if (isGameOver && (key === " " || key === "enter")) {
      initGame();
      return;
    }
    if (key === "arrowleft" || key === "a") moveLane(-1);
    else if (key === "arrowright" || key === "d") moveLane(1);
    else if (key === "arrowup" || key === "w" || key === " ") jumpHero();
  }, { passive: false });

  document.getElementById("btnLeft").addEventListener("pointerdown", (e) => {
    e.preventDefault();
    moveLane(-1);
  });
  document.getElementById("btnRight").addEventListener("pointerdown", (e) => {
    e.preventDefault();
    moveLane(1);
  });
  document.getElementById("btnJump").addEventListener("pointerdown", (e) => {
    e.preventDefault();
    jumpHero();
  });

  canvas.addEventListener("pointerdown", (e) => {
    if (isGameOver) return;
    focusGame();
    const rect = canvas.getBoundingClientRect();
    const px = ((e.clientX - rect.left) / rect.width) * W;
    if (px < W * 0.36) moveLane(-1);
    else if (px > W * 0.64) moveLane(1);
    else jumpHero();
  });

  function update() {
    if (isGameOver) return;

    runCycle += 0.22;
    roadOffset = (roadOffset + speed) % 64;
    speed = Math.min(10.5, speed + 0.0022);
    updateHUD();

    const targetX = LANES_X[lane];
    heroX += (targetX - heroX) * 0.24;

    if (isJumping) {
      heroY += heroVy;
      heroVy += 0.65;
      if (heroY >= GROUND_Y) {
        heroY = GROUND_Y;
        heroVy = 0;
        isJumping = false;
      }
    }

    spawnTimer -= 1;
    if (spawnTimer <= 0) {
      spawnRow();
      spawnTimer = Math.max(26, Math.round(54 - (speed - BASE_SPEED) * 4));
    }

    const remaining = [];
    for (const ent of entities) {
      ent.y += speed;
      if (ent.type === "zombie") ent.bob += 0.14;
      if (ent.type === "coin") ent.spin += 0.12;
      if (ent.type === "chest") ent.glow += 0.1;

      const dx = Math.abs(ent.x - heroX);
      const dy = Math.abs(ent.y - heroY);

      if (dx < 34 && dy < 34) {
        if (ent.type === "coin") {
          score += 1;
          popups.push({ x: ent.x, y: ent.y - 16, text: "+1", color: "#facc15", alpha: 1 });
          updateHUD();
          continue;
        } else if (ent.type === "chest") {
          score += 5;
          chestsOpened += 1;
          popups.push({ x: ent.x, y: ent.y - 20, text: "BAÚ! +5", color: "#fb923c", alpha: 1 });
          updateHUD();
          continue;
        } else if (ent.type === "zombie" && !isJumping) {
          triggerGameOver();
          return;
        }
      }

      if (ent.y < H + 60) {
        remaining.push(ent);
      }
    }
    entities = remaining;

    const nextPopups = [];
    for (const p of popups) {
      p.y -= 1.2;
      p.alpha -= 0.025;
      if (p.alpha > 0) nextPopups.push(p);
    }
    popups = nextPopups;
  }

  function drawTrack() {
    ctx.fillStyle = "#090d0c";
    ctx.fillRect(0, 0, W, H);

    // Pista central de corrida
    ctx.fillStyle = "#18181b";
    ctx.fillRect(W * 0.1, 0, W * 0.8, H);

    // Faixas divisórias animadas
    ctx.strokeStyle = "rgba(250, 204, 21, 0.25)";
    ctx.lineWidth = 3;
    ctx.setLineDash([28, 36]);
    ctx.lineDashOffset = -roadOffset;

    [W * 0.37, W * 0.63].forEach((divX) => {
      ctx.beginPath();
      ctx.moveTo(divX, 0);
      ctx.lineTo(divX, H);
      ctx.stroke();
    });
    ctx.setLineDash([]);
  }

  function drawZombie(z) {
    const bobY = Math.sin(z.bob) * 3;
    ctx.save();
    ctx.translate(z.x, z.y + bobY);

    ctx.fillStyle = "rgba(0, 0, 0, 0.45)";
    ctx.beginPath();
    ctx.ellipse(0, 22, 17, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.strokeStyle = "#3f6212";
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-5, 6);
    ctx.lineTo(-8, 20);
    ctx.moveTo(5, 6);
    ctx.lineTo(8, 20);
    ctx.stroke();

    ctx.fillStyle = "#4d7c0f";
    ctx.beginPath();
    ctx.roundRect(-11, -12, 22, 20, 5);
    ctx.fill();

    ctx.strokeStyle = "#84cc16";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(-11, -5);
    ctx.lineTo(-19, 2);
    ctx.moveTo(11, -5);
    ctx.lineTo(19, 2);
    ctx.stroke();

    ctx.fillStyle = "#a3e635";
    ctx.beginPath();
    ctx.arc(0, -21, 11, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.arc(-4, -22, 2.3, 0, Math.PI * 2);
    ctx.arc(4, -22, 2.3, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function drawCoin(c) {
    const scaleX = Math.max(0.25, Math.abs(Math.cos(c.spin)));
    ctx.save();
    ctx.translate(c.x, c.y);
    ctx.scale(scaleX, 1);

    ctx.fillStyle = "#facc15";
    ctx.strokeStyle = "#fef08a";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(0, 0, 14, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#854d0e";
    ctx.font = "bold 14px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("$", 0, 1);
    ctx.restore();
  }

  function drawChest(ch) {
    const pulse = Math.sin(ch.glow) * 2;
    ctx.save();
    ctx.translate(ch.x, ch.y);

    ctx.fillStyle = "rgba(251, 146, 60, 0.22)";
    ctx.beginPath();
    ctx.arc(0, 0, 24 + pulse, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#78350f";
    ctx.strokeStyle = "#fbbf24";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.roundRect(-17, -13, 34, 26, 5);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#f59e0b";
    ctx.fillRect(-17, -2, 34, 5);

    ctx.fillStyle = "#fef08a";
    ctx.fillRect(-4, -5, 8, 10);
    ctx.restore();
  }

  function drawHero() {
    const stride = isJumping ? 0 : Math.sin(runCycle) * 7;
    const lift = isJumping ? -8 : Math.abs(Math.cos(runCycle)) * 3;

    ctx.save();
    ctx.translate(heroX, heroY - lift);

    ctx.fillStyle = "rgba(0, 0, 0, 0.45)";
    ctx.beginPath();
    ctx.ellipse(0, 24 + lift, 17, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    // Botas em movimento de corrida
    ctx.fillStyle = "#1e293b";
    ctx.fillRect(-10, 11 + stride * 0.4, 7, 10);
    ctx.fillRect(3, 11 - stride * 0.4, 7, 10);

    // Jaqueta vermelha de sobrevivente
    ctx.fillStyle = "#dc2626";
    ctx.beginPath();
    ctx.roundRect(-11, -11, 22, 24, 6);
    ctx.fill();

    ctx.fillStyle = "#fca5a5";
    ctx.fillRect(-3, -10, 6, 22);

    // Cabeça com capuz escuro
    ctx.fillStyle = "#334155";
    ctx.beginPath();
    ctx.arc(0, -22, 11.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(0, -21, 8.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#09090b";
    ctx.beginPath();
    ctx.arc(-3, -22, 2, 0, Math.PI * 2);
    ctx.arc(3, -22, 2, 0, Math.PI * 2);
    ctx.fill();

    // Lanterna
    ctx.fillStyle = "#94a3b8";
    ctx.fillRect(11, -5, 8, 5);
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(20, -2.5, 2.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function draw() {
    drawTrack();

    for (const ent of entities) {
      if (ent.type === "zombie") drawZombie(ent);
      else if (ent.type === "coin") drawCoin(ent);
      else if (ent.type === "chest") drawChest(ent);
    }

    drawHero();

    for (const p of popups) {
      ctx.save();
      ctx.globalAlpha = Math.max(0, p.alpha);
      ctx.font = "bold 17px Arial";
      ctx.textAlign = "center";
      ctx.fillStyle = p.color;
      ctx.fillText(p.text, p.x, p.y);
      ctx.restore();
    }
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

components.html(GAME_HTML, height=620, scrolling=False)
