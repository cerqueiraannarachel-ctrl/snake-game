import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Esconde-Esconde Zumbi | Streamlit",
    page_icon="🧟",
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

st.title("🧟 Esconde-Esconde Zumbi")
st.caption("Escolha um dos **4 quartos** (por **clique/toque** ou teclas **1, 2, 3, 4**) antes que os zumbis te alcancem. Faça **5 pontos** para vencer!")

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
    max-width: 580px;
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
    color: #4ade80;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #22c55e66;
    font-size: 17px;
    font-weight: 800;
  }

  .round-badge {
    background: #09090b;
    color: #facc15;
    padding: 4px 12px;
    border-radius: 8px;
    border: 1px solid #facc1566;
    font-size: 15px;
    font-weight: 700;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 580px;
    height: 490px;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid #7f1d1d;
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.75);
    background: #090d0c;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
    cursor: pointer;
    touch-action: manipulation;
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
    font-size: 74px;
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
    letter-spacing: 1px;
  }

  .overlay.gameover h2 {
    color: #ef4444;
  }

  .overlay.victory h2 {
    color: #4ade80;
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

  .overlay.victory .btn-restart {
    background: linear-gradient(135deg, #22c55e, #15803d);
    color: #052e16;
    border-color: #86efac;
    box-shadow: 0 6px 18px rgba(34, 197, 94, 0.4);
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
      <span id="score" class="score-badge">0 / 5</span>
    </div>
    <div class="hud-item">
      <span>Rodada:</span>
      <span id="round" class="round-badge">1</span>
    </div>
    <div class="hud-item">
      <span>Status:</span>
      <span id="statusText" style="color:#fca5a5;">Escolha um quarto!</span>
    </div>
  </div>

  <div id="stageBox" class="stage" tabindex="0">
    <canvas id="gameCanvas" width="580" height="490"></canvas>

    <div id="endOverlay" class="overlay hidden">
      <div id="endEmoji" class="jumpscare-emoji">🧟‍♂️</div>
      <h2 id="endTitle">Game Over</h2>
      <p id="endSubtitle">Um zumbi te encontrou escondido!</p>
      <div id="finalPoints" class="points-box">0 pts</div>
      <button id="restartBtn" class="btn-restart" type="button">Reiniciar</button>
    </div>
  </div>

<script>
  const stageBox = document.getElementById("stageBox");
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const roundEl = document.getElementById("round");
  const statusEl = document.getElementById("statusText");
  const endOverlay = document.getElementById("endOverlay");
  const endEmoji = document.getElementById("endEmoji");
  const endTitle = document.getElementById("endTitle");
  const endSubtitle = document.getElementById("endSubtitle");
  const finalPoints = document.getElementById("finalPoints");
  const restartBtn = document.getElementById("restartBtn");

  const W = canvas.width;
  const H = canvas.height;
  const GOAL_SCORE = 5;

  // Quartos sorteados aleatoriamente pelo sistema
  const ROOM_POOL = [
    { name: "Porão Escuro", icon: "🕯️", doorColor: "#3f2e21" },
    { name: "Enfermaria", icon: "🩺", doorColor: "#1e3a3a" },
    { name: "Refeitório", icon: "🍽️", doorColor: "#3b2838" },
    { name: "Garagem", icon: "🚗", doorColor: "#27272a" },
    { name: "Lavanderia", icon: "🧺", doorColor: "#1e293b" },
    { name: "Despensa", icon: "📦", doorColor: "#362f1e" },
    { name: "Arquivo", icon: "📁", doorColor: "#262335" },
    { name: "Caldeira", icon: "🔥", doorColor: "#3b1d1d" }
  ];

  // Personagem principal: sobrevivente de jaqueta vermelha, capuz, lanterna e botas
  const HERO = {
    x: W / 2,
    y: H - 72,
    targetX: W / 2,
    targetY: H - 72,
    hidingInRoom: -1
  };

  let rooms = [];
  let safeRoomIndex = 0;
  let zombies = [];
  let score = 0;
  let round = 1;
  let isEnded = false;
  let roundMessage = "Escolha um quarto para se esconder!";
  let roundMessageColor = "#e2e8f0";
  let pulse = 0;
  let animId = null;

  function shuffleArray(arr) {
    const copy = [...arr];
    for (let i = copy.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [copy[i], copy[j]] = [copy[j], copy[i]];
    }
    return copy;
  }

  function setupRound(isFirst = false) {
    const picked = shuffleArray(ROOM_POOL).slice(0, 4);
    const cols = 2;
    const rows = 2;
    const cardW = 215;
    const cardH = 112;
    const gapX = 36;
    const gapY = 24;
    const startX = (W - (cols * cardW + gapX)) / 2;
    const startY = 82;

    rooms = picked.map((r, idx) => {
      const c = idx % cols;
      const row = Math.floor(idx / cols);
      return {
        ...r,
        index: idx,
        x: startX + c * (cardW + gapX),
        y: startY + row * (cardH + gapY),
        w: cardW,
        h: cardH
      };
    });

    safeRoomIndex = Math.floor(Math.random() * rooms.length);
    HERO.hidingInRoom = -1;
    HERO.targetX = W / 2;
    HERO.targetY = H - 72;

    if (!isFirst) {
      zombies.push({
        x: Math.random() < 0.5 ? 60 : W - 60,
        y: H - 72,
        vx: (Math.random() < 0.5 ? 1 : -1) * (1.2 + score * 0.2),
        bob: Math.random() * Math.PI * 2
      });
    } else {
      zombies = [
        { x: 75, y: H - 72, vx: 1.15, bob: 0 },
        { x: W - 75, y: H - 72, vx: -1.15, bob: 1.8 }
      ];
    }

    updateHUD();
  }

  function initGame() {
    if (animId) cancelAnimationFrame(animId);
    score = 0;
    round = 1;
    isEnded = false;
    roundMessage = "Escolha um quarto para se esconder!";
    roundMessageColor = "#e2e8f0";
    HERO.x = W / 2;
    HERO.y = H - 72;
    endOverlay.classList.add("hidden");
    endOverlay.classList.remove("gameover", "victory");
    setupRound(true);
    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function updateHUD() {
    scoreEl.textContent = `${score} / ${GOAL_SCORE}`;
    roundEl.textContent = round;
    statusEl.textContent = isEnded ? "Encerrado" : "Escolha um quarto!";
  }

  function showEndScreen(won) {
    isEnded = true;
    updateHUD();
    endOverlay.classList.remove("hidden");
    if (won) {
      endOverlay.classList.add("victory");
      endOverlay.classList.remove("gameover");
      endEmoji.textContent = "🏃‍♂️💨";
      endTitle.textContent = "Você Venceu!";
      endSubtitle.textContent = "Você sobreviveu e alcançou os 5 pontos!";
      finalPoints.textContent = `${score} pontos`;
    } else {
      endOverlay.classList.add("gameover");
      endOverlay.classList.remove("victory");
      endEmoji.textContent = "🧟‍♂️";
      endTitle.textContent = "Game Over";
      endSubtitle.textContent = "Quarto errado! Um zumbi te pegou!";
      finalPoints.textContent = `${score} ${score === 1 ? "ponto" : "pontos"}`;
    }
  }

  function chooseRoom(idx) {
    if (isEnded || idx < 0 || idx >= rooms.length) return;
    const chosen = rooms[idx];
    HERO.hidingInRoom = idx;
    HERO.targetX = chosen.x + chosen.w / 2;
    HERO.targetY = chosen.y + chosen.h + 22;

    if (idx === safeRoomIndex) {
      score += 1;
      round += 1;
      if (score >= GOAL_SCORE) {
        draw();
        showEndScreen(true);
        return;
      }
      roundMessage = `Ufa! O ${chosen.name} estava seguro (+1 ponto)`;
      roundMessageColor = "#4ade80";
      setupRound(false);
    } else {
      HERO.x = HERO.targetX;
      HERO.y = HERO.targetY;
      draw();
      showEndScreen(false);
    }
  }

  function handleCanvasClick(clientX, clientY) {
    if (isEnded) return;
    const rect = canvas.getBoundingClientRect();
    const px = ((clientX - rect.left) / rect.width) * W;
    const py = ((clientY - rect.top) / rect.height) * H;

    for (const r of rooms) {
      if (px >= r.x && px <= r.x + r.w && py >= r.y && py <= r.y + r.h) {
        chooseRoom(r.index);
        return;
      }
    }
  }

  canvas.addEventListener("pointerdown", (e) => {
    e.preventDefault();
    handleCanvasClick(e.clientX, e.clientY);
  });

  window.addEventListener("keydown", (e) => {
    if (["1", "2", "3", "4", " ", "Enter"].includes(e.key)) {
      e.preventDefault();
    }
    if (isEnded && (e.key === " " || e.key === "Enter")) {
      initGame();
      return;
    }
    if (e.key === "1") chooseRoom(0);
    else if (e.key === "2") chooseRoom(1);
    else if (e.key === "3") chooseRoom(2);
    else if (e.key === "4") chooseRoom(3);
  }, { passive: false });

  function update() {
    if (isEnded) return;
    pulse += 0.06;

    HERO.x += (HERO.targetX - HERO.x) * 0.18;
    HERO.y += (HERO.targetY - HERO.y) * 0.18;

    for (const z of zombies) {
      z.x += z.vx;
      z.bob += 0.11;
      if (z.x < 34) {
        z.x = 34;
        z.vx = Math.abs(z.vx);
      } else if (z.x > W - 34) {
        z.x = W - 34;
        z.vx = -Math.abs(z.vx);
      }
    }
  }

  function drawZombie(z) {
    const bobY = Math.sin(z.bob) * 3;
    const facing = z.vx >= 0 ? 1 : -1;

    ctx.save();
    ctx.translate(z.x, z.y + bobY);
    ctx.scale(facing, 1);

    // Sombra no chão
    ctx.fillStyle = "rgba(0, 0, 0, 0.5)";
    ctx.beginPath();
    ctx.ellipse(0, 24, 18, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    // Pernas rasgadas
    ctx.strokeStyle = "#3f6212";
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-5, 6);
    ctx.lineTo(-8, 22);
    ctx.moveTo(5, 6);
    ctx.lineTo(9, 22);
    ctx.stroke();

    // Tronco gasto
    ctx.fillStyle = "#4d7c0f";
    ctx.beginPath();
    ctx.roundRect(-11, -12, 22, 20, 5);
    ctx.fill();

    // Braço estendido
    ctx.strokeStyle = "#84cc16";
    ctx.lineWidth = 4.5;
    ctx.beginPath();
    ctx.moveTo(7, -6);
    ctx.lineTo(20, -2);
    ctx.stroke();

    // Cabeça zumbi
    ctx.fillStyle = "#a3e635";
    ctx.beginPath();
    ctx.arc(0, -22, 11, 0, Math.PI * 2);
    ctx.fill();

    // Olho brilhante vermelho
    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.arc(4, -23, 2.6, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function drawHero() {
    ctx.save();
    ctx.translate(HERO.x, HERO.y);

    // Sombra
    ctx.fillStyle = "rgba(0, 0, 0, 0.5)";
    ctx.beginPath();
    ctx.ellipse(0, 24, 17, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    // Botas
    ctx.fillStyle = "#1e293b";
    ctx.fillRect(-9, 12, 7, 10);
    ctx.fillRect(2, 12, 7, 10);

    // Jaqueta vermelha de sobrevivente
    ctx.fillStyle = "#dc2626";
    ctx.beginPath();
    ctx.roundRect(-11, -11, 22, 24, 6);
    ctx.fill();

    // Faixa clara na jaqueta
    ctx.fillStyle = "#fca5a5";
    ctx.fillRect(-3, -10, 6, 22);

    // Cabeça com capuz escuro
    ctx.fillStyle = "#334155";
    ctx.beginPath();
    ctx.arc(0, -22, 11.5, 0, Math.PI * 2);
    ctx.fill();

    // Rosto e olhos atentos
    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(2, -21, 8.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#09090b";
    ctx.beginPath();
    ctx.arc(4, -22, 2, 0, Math.PI * 2);
    ctx.fill();

    // Lanterna na mão
    ctx.fillStyle = "#94a3b8";
    ctx.fillRect(10, -4, 9, 5);
    ctx.fillStyle = "#fef08a";
    ctx.beginPath();
    ctx.arc(19, -1.5, 2.5, 0, Math.PI * 2);
    ctx.fill();

    ctx.restore();
  }

  function draw() {
    // Fundo sombrio de apocalipse
    ctx.fillStyle = "#090d0c";
    ctx.fillRect(0, 0, W, H);

    // Névoa / grade sutil no chão
    ctx.strokeStyle = "rgba(148, 163, 184, 0.06)";
    ctx.lineWidth = 1;
    for (let y = 60; y < H; y += 55) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(W, y);
      ctx.stroke();
    }

    // Faixa superior de aviso
    ctx.font = "bold 15px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = roundMessageColor;
    ctx.fillText(roundMessage, W / 2, 34);

    ctx.font = "13px Arial";
    ctx.fillStyle = "#a1a1aa";
    ctx.fillText("Clique em um quarto ou aperte 1, 2, 3 ou 4 para se esconder", W / 2, 56);

    // 4 quartos sorteados aleatoriamente
    for (const r of rooms) {
      const glow = Math.sin(pulse + r.index) * 2;
      ctx.save();
      ctx.fillStyle = r.doorColor;
      ctx.beginPath();
      ctx.roundRect(r.x, r.y, r.w, r.h, 12);
      ctx.fill();

      ctx.lineWidth = 2.5;
      ctx.strokeStyle = "#71717a";
      ctx.stroke();

      // Porta interna do quarto
      ctx.fillStyle = "rgba(9, 9, 11, 0.55)";
      ctx.beginPath();
      ctx.roundRect(r.x + 12, r.y + 12, 46, r.h - 24, 6);
      ctx.fill();

      ctx.font = "28px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(r.icon, r.x + 35, r.y + r.h / 2 + glow * 0.4);

      ctx.font = "bold 16px Arial";
      ctx.textAlign = "left";
      ctx.fillStyle = "#f4f4f5";
      ctx.fillText(`[${r.index + 1}] ${r.name}`, r.x + 70, r.y + r.h / 2 - 8);

      ctx.font = "13px Arial";
      ctx.fillStyle = "#cbd5e1";
      ctx.fillText("Esconder aqui", r.x + 70, r.y + r.h / 2 + 14);
      ctx.restore();
    }

    // Zumbis patrulhando embaixo
    for (const z of zombies) {
      drawZombie(z);
    }

    // Personagem principal
    drawHero();
  }

  function loop() {
    update();
    draw();
    if (!isEnded) {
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
