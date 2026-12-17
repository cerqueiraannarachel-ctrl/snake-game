import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Duelo de Setinhas | Streamlit",
    page_icon="⭐",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 1rem;
            max-width: 780px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⭐ Duelo de Setinhas")
st.caption("Controle o personagem da **direita** usando **apenas as setinhas do teclado** (⬅ ⬇ ⬆ ➡). Acerto perfeito = **100 pontos**.")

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
    max-width: 660px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #18181b;
    border: 1px solid #3f3f46;
    border-radius: 12px;
    padding: 10px 16px;
    margin-bottom: 10px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.4);
    gap: 8px;
    flex-wrap: wrap;
  }

  .hud-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 14px;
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

  .info-badge {
    background: #09090b;
    color: #facc15;
    padding: 4px 10px;
    border-radius: 8px;
    border: 1px solid #facc1555;
    font-size: 13px;
    font-weight: 700;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 660px;
    height: 500px;
    border-radius: 14px;
    overflow: hidden;
    border: 3px solid #475569;
    box-shadow: 0 14px 34px rgba(0, 0, 0, 0.55);
    background: #090d16;
    outline: none;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
  }

  .menu-overlay, .end-overlay {
    position: absolute;
    inset: 0;
    background: rgba(9, 13, 22, 0.94);
    backdrop-filter: blur(5px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 20px;
    gap: 12px;
    z-index: 10;
  }

  .hidden {
    display: none !important;
  }

  .menu-overlay h2 {
    margin: 0;
    font-size: 26px;
    color: #facc15;
  }

  .menu-grid {
    width: 100%;
    max-width: 480px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    text-align: left;
  }

  .field-group {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  .field-group label {
    font-size: 13px;
    font-weight: 700;
    color: #cbd5e1;
  }

  select {
    background: #1e293b;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 8px;
    padding: 9px 12px;
    font-size: 15px;
    font-weight: 600;
    cursor: pointer;
  }

  .btn-start, .btn-restart {
    margin-top: 6px;
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: #052e16;
    border: none;
    border-radius: 10px;
    padding: 12px 30px;
    font-size: 17px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(34, 197, 94, 0.35);
    transition: transform 0.12s ease, filter 0.12s ease;
  }

  .btn-start:hover, .btn-restart:hover {
    transform: translateY(-2px);
    filter: brightness(1.08);
  }

  .end-overlay h2 {
    margin: 0;
    font-size: 30px;
    color: #facc15;
  }

  .final-score {
    font-size: 42px;
    font-weight: 900;
    color: #4ade80;
    margin: 4px 0;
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
      <span>Oponente:</span>
      <span id="hudOpponent" class="info-badge">-</span>
    </div>
    <div class="hud-item">
      <span>Velocidade:</span>
      <span id="hudSpeed" class="info-badge">-</span>
    </div>
    <div class="hud-item">
      <span>Progresso:</span>
      <span id="hudProgress" class="info-badge">0/0</span>
    </div>
  </div>

  <div id="stageBox" class="stage" tabindex="0">
    <canvas id="gameCanvas" width="660" height="500"></canvas>

    <!-- Menu antes do jogo iniciar -->
    <div id="startMenu" class="menu-overlay">
      <h2>Menu do Duelo</h2>
      <div class="menu-grid">
        <div class="field-group">
          <label for="opponentSelect">Escolha o oponente (apenas você joga à direita com as setinhas):</label>
          <select id="opponentSelect">
            <option value="zombie">Zumbi Raver (Oponente CPU)</option>
            <option value="robot">Robô Beat (Oponente CPU)</option>
            <option value="ghost">Fantasma DJ (Oponente CPU)</option>
          </select>
        </div>

        <div class="field-group">
          <label for="speedSelect">Velocidade:</label>
          <select id="speedSelect">
            <option value="easy">Fácil</option>
            <option value="medium">Médio</option>
            <option value="hard">Difícil</option>
          </select>
        </div>

        <div class="field-group">
          <label for="songSelect">Música jogável:</label>
          <select id="songSelect">
            <option value="twinkle">Brilha, Brilha Estrelinha</option>
          </select>
        </div>
      </div>

      <button id="startBtn" class="btn-start" type="button">Iniciar Jogo</button>
    </div>

    <!-- Tela final com pontuação total -->
    <div id="endOverlay" class="end-overlay hidden">
      <h2>Música Finalizada!</h2>
      <p>Pontuação final do jogador</p>
      <div id="finalScore" class="final-score">0 pts</div>
      <p id="endStats" style="color:#cbd5e1;font-size:15px;"></p>
      <button id="restartBtn" class="btn-restart" type="button">Voltar ao Menu / Jogar Novamente</button>
    </div>
  </div>

<script>
  const stageBox = document.getElementById("stageBox");
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const hudOpponentEl = document.getElementById("hudOpponent");
  const hudSpeedEl = document.getElementById("hudSpeed");
  const hudProgressEl = document.getElementById("hudProgress");

  const startMenu = document.getElementById("startMenu");
  const opponentSelect = document.getElementById("opponentSelect");
  const speedSelect = document.getElementById("speedSelect");
  const songSelect = document.getElementById("songSelect");
  const startBtn = document.getElementById("startBtn");

  const endOverlay = document.getElementById("endOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const endStatsEl = document.getElementById("endStats");
  const restartBtn = document.getElementById("restartBtn");

  const W = canvas.width;
  const H = canvas.height;

  // Pista das setinhas fica no centro; oponente na esquerda (CPU) e jogador na direita (setinhas)
  const TRACK_X = 210;
  const TRACK_W = 240;
  const LANES = ["left", "down", "up", "right"];
  const LANE_W = TRACK_W / 4;
  const ANGLES = { left: Math.PI, down: Math.PI / 2, up: -Math.PI / 2, right: 0 };
  const COLORS = { left: "#f472b6", down: "#38bdf8", up: "#4ade80", right: "#facc15" };
  const HIT_Y = H - 76;
  const HIT_TOLERANCE = 42;
  const PERFECT_TOLERANCE = 16;

  const SPEED_CONFIG = {
    easy: { label: "Fácil", speed: 2.3, intervalMs: 920 },
    medium: { label: "Médio", speed: 3.4, intervalMs: 680 },
    hard: { label: "Difícil", speed: 4.8, intervalMs: 470 }
  };

  const OPPONENT_LABELS = {
    zombie: "Zumbi Raver",
    robot: "Robô Beat",
    ghost: "Fantasma DJ"
  };

  // Melodia completa de "Brilha, Brilha Estrelinha" (frequências em Hz + direção da seta)
  const TWINKLE_CHART = [
    { lane: "left", freq: 261.63 },  // Dó
    { lane: "left", freq: 261.63 },  // Dó
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "up", freq: 440.00 },    // Lá
    { lane: "up", freq: 440.00 },    // Lá
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "down", freq: 293.66 },  // Ré
    { lane: "down", freq: 293.66 },  // Ré
    { lane: "left", freq: 261.63 },  // Dó
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "down", freq: 293.66 },  // Ré
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "right", freq: 392.00 }, // Sol
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "down", freq: 349.23 },  // Fá
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "up", freq: 329.63 },    // Mi
    { lane: "down", freq: 293.66 }   // Ré
  ];

  let gameState = "menu"; // "menu" | "playing" | "ended"
  let chosenOpponent = "zombie";
  let chosenSpeedKey = "easy";
  let notes = [];
  let effects = [];
  let spawnIndex = 0;
  let lastSpawnTime = 0;
  let lastFrameTime = 0;
  let score = 0;
  let perfectHits = 0;
  let goodHits = 0;
  let missedNotes = 0;
  let playerPose = { lane: "down", bounce: 0, flash: 0 };
  let opponentPose = { lane: "up", bounce: 0 };
  let animId = null;
  let audioCtx = null;

  function playTone(freq) {
    try {
      if (!audioCtx) {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (AudioContextClass) audioCtx = new AudioContextClass();
      }
      if (!audioCtx) return;
      if (audioCtx.state === "suspended") audioCtx.resume();

      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "triangle";
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.18);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.19);
    } catch (e) {}
  }

  function updateHUD() {
    scoreEl.textContent = score;
    hudOpponentEl.textContent = OPPONENT_LABELS[chosenOpponent] || "-";
    hudSpeedEl.textContent = SPEED_CONFIG[chosenSpeedKey]?.label || "-";
    const handled = perfectHits + goodHits + missedNotes;
    hudProgressEl.textContent = `${handled}/${TWINKLE_CHART.length}`;
  }

  function startGame() {
    if (animId) cancelAnimationFrame(animId);
    chosenOpponent = opponentSelect.value;
    chosenSpeedKey = speedSelect.value;
    notes = [];
    effects = [];
    spawnIndex = 0;
    score = 0;
    perfectHits = 0;
    goodHits = 0;
    missedNotes = 0;
    playerPose = { lane: "down", bounce: 0, flash: 0 };
    opponentPose = { lane: "up", bounce: 0 };

    gameState = "playing";
    startMenu.classList.add("hidden");
    endOverlay.classList.add("hidden");
    updateHUD();

    lastFrameTime = performance.now();
    lastSpawnTime = lastFrameTime - SPEED_CONFIG[chosenSpeedKey].intervalMs + 250;

    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function returnToMenu() {
    if (animId) cancelAnimationFrame(animId);
    gameState = "menu";
    endOverlay.classList.add("hidden");
    startMenu.classList.remove("hidden");
    draw();
  }

  function finishSong() {
    gameState = "ended";
    updateHUD();
    finalScoreEl.textContent = `${score} ${score === 1 ? "ponto" : "pontos"}`;
    endStatsEl.textContent = `Perfeitos: ${perfectHits} (+${perfectHits * 100}) | Bons: ${goodHits} | Perdidos: ${missedNotes}`;
    endOverlay.classList.remove("hidden");
  }

  function spawnNextNote() {
    if (spawnIndex >= TWINKLE_CHART.length) return;
    const item = TWINKLE_CHART[spawnIndex];
    const laneIdx = LANES.indexOf(item.lane);
    notes.push({
      lane: item.lane,
      freq: item.freq,
      x: TRACK_X + laneIdx * LANE_W + LANE_W / 2,
      y: -30,
      hit: false,
      missed: false
    });
    spawnIndex += 1;
  }

  // Jogador controla EXCLUSIVAMENTE o personagem da direita com as setinhas do teclado
  function handlePlayerArrow(lane) {
    if (gameState !== "playing") return;
    playerPose.lane = lane;
    playerPose.bounce = 1;
    playerPose.flash = 1;

    let bestNote = null;
    let bestDist = Infinity;
    for (const n of notes) {
      if (!n.hit && !n.missed && n.lane === lane) {
        const dist = Math.abs(n.y - HIT_Y);
        if (dist <= HIT_TOLERANCE && dist < bestDist) {
          bestDist = dist;
          bestNote = n;
        }
      }
    }

    if (bestNote) {
      bestNote.hit = true;
      playTone(bestNote.freq);
      if (bestDist <= PERFECT_TOLERANCE) {
        score += 100;
        perfectHits += 1;
        effects.push({ x: bestNote.x, y: HIT_Y - 18, text: "PERFEITO! +100", color: "#4ade80", alpha: 1 });
      } else {
        score += 50;
        goodHits += 1;
        effects.push({ x: bestNote.x, y: HIT_Y - 18, text: "BOA! +50", color: "#facc15", alpha: 1 });
      }
      updateHUD();
    } else {
      effects.push({
        x: TRACK_X + LANES.indexOf(lane) * LANE_W + LANE_W / 2,
        y: HIT_Y - 14,
        text: "CEDO/FORA",
        color: "#f87171",
        alpha: 0.9
      });
    }
  }

  window.addEventListener("keydown", (e) => {
    if (["ArrowLeft", "ArrowDown", "ArrowUp", "ArrowRight"].includes(e.key)) {
      e.preventDefault();
      if (e.repeat) return;
      if (e.key === "ArrowLeft") handlePlayerArrow("left");
      else if (e.key === "ArrowDown") handlePlayerArrow("down");
      else if (e.key === "ArrowUp") handlePlayerArrow("up");
      else if (e.key === "ArrowRight") handlePlayerArrow("right");
    }
  }, { passive: false });

  function update(now, dtFactor) {
    if (gameState !== "playing") return;
    const cfg = SPEED_CONFIG[chosenSpeedKey];

    if (spawnIndex < TWINKLE_CHART.length && now - lastSpawnTime >= cfg.intervalMs) {
      spawnNextNote();
      lastSpawnTime = now;
    }

    if (playerPose.bounce > 0) playerPose.bounce = Math.max(0, playerPose.bounce - 0.08 * dtFactor);
    if (playerPose.flash > 0) playerPose.flash = Math.max(0, playerPose.flash - 0.09 * dtFactor);
    if (opponentPose.bounce > 0) opponentPose.bounce = Math.max(0, opponentPose.bounce - 0.06 * dtFactor);

    for (const n of notes) {
      if (!n.hit && !n.missed) {
        n.y += cfg.speed * dtFactor;
        // Oponente CPU dança no ritmo quando a nota passa pela zona
        if (Math.abs(n.y - HIT_Y) < cfg.speed * 1.5) {
          opponentPose.lane = n.lane;
          opponentPose.bounce = 1;
        }
        if (n.y > HIT_Y + HIT_TOLERANCE + 10) {
          n.missed = true;
          missedNotes += 1;
          effects.push({ x: n.x, y: HIT_Y - 14, text: "PERDEU", color: "#f87171", alpha: 1 });
          updateHUD();
        }
      }
    }

    notes = notes.filter((n) => !n.hit && !(n.missed && n.y > H + 40));

    for (const fx of effects) {
      fx.y -= 1.0 * dtFactor;
      fx.alpha -= 0.024 * dtFactor;
    }
    effects = effects.filter((fx) => fx.alpha > 0);

    if (spawnIndex >= TWINKLE_CHART.length && notes.length === 0) {
      finishSong();
    }
  }

  function drawArrowShape(cx, cy, size, lane, fillStyle, strokeStyle) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(ANGLES[lane]);
    ctx.beginPath();
    ctx.moveTo(size, 0);
    ctx.lineTo(-size * 0.25, -size * 0.85);
    ctx.lineTo(-size * 0.25, -size * 0.36);
    ctx.lineTo(-size, -size * 0.36);
    ctx.lineTo(-size, size * 0.36);
    ctx.lineTo(-size * 0.25, size * 0.36);
    ctx.lineTo(-size * 0.25, size * 0.85);
    ctx.closePath();
    if (fillStyle) {
      ctx.fillStyle = fillStyle;
      ctx.fill();
    }
    if (strokeStyle) {
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = strokeStyle;
      ctx.stroke();
    }
    ctx.restore();
  }

  // Personagem da esquerda: Oponente CPU (não controlado pelo jogador)
  function drawOpponent(x, y) {
    const hop = Math.sin(opponentPose.bounce * Math.PI) * 10;
    ctx.save();
    ctx.translate(x, y - hop);

    ctx.fillStyle = "rgba(0,0,0,0.45)";
    ctx.beginPath();
    ctx.ellipse(0, 26 + hop, 20, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    if (chosenOpponent === "zombie") {
      ctx.fillStyle = "#4d7c0f";
      ctx.beginPath();
      ctx.roundRect(-14, -12, 28, 26, 6);
      ctx.fill();
      ctx.fillStyle = "#a3e635";
      ctx.beginPath();
      ctx.arc(0, -24, 13, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ef4444";
      ctx.beginPath();
      ctx.arc(-4, -25, 2.5, 0, Math.PI * 2);
      ctx.arc(5, -25, 2.5, 0, Math.PI * 2);
      ctx.fill();
    } else if (chosenOpponent === "robot") {
      ctx.fillStyle = "#475569";
      ctx.beginPath();
      ctx.roundRect(-15, -12, 30, 26, 5);
      ctx.fill();
      ctx.fillStyle = "#94a3b8";
      ctx.beginPath();
      ctx.roundRect(-13, -36, 26, 22, 5);
      ctx.fill();
      ctx.fillStyle = "#38bdf8";
      ctx.fillRect(-8, -28, 6, 5);
      ctx.fillRect(2, -28, 6, 5);
    } else {
      ctx.fillStyle = "rgba(192, 132, 252, 0.72)";
      ctx.beginPath();
      ctx.arc(0, -14, 20, Math.PI, 0);
      ctx.lineTo(20, 18);
      ctx.lineTo(8, 12);
      ctx.lineTo(0, 18);
      ctx.lineTo(-8, 12);
      ctx.lineTo(-20, 18);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = "#0f172a";
      ctx.beginPath();
      ctx.arc(-6, -15, 2.5, 0, Math.PI * 2);
      ctx.arc(6, -15, 2.5, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#cbd5e1";
    ctx.fillText("OPONENTE (CPU)", 0, 44 + hop);
    ctx.restore();
  }

  // Personagem da direita: Único personagem jogável (setinhas do teclado)
  function drawPlayer(x, y) {
    const hop = Math.sin(playerPose.bounce * Math.PI) * 12;
    ctx.save();
    ctx.translate(x, y - hop);

    ctx.fillStyle = "rgba(0,0,0,0.45)";
    ctx.beginPath();
    ctx.ellipse(0, 26 + hop, 20, 6, 0, 0, Math.PI * 2);
    ctx.fill();

    // Corpo do jogador
    ctx.fillStyle = "#2563eb";
    ctx.beginPath();
    ctx.roundRect(-14, -12, 28, 26, 6);
    ctx.fill();

    // Cabeça
    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(0, -24, 13, 0, Math.PI * 2);
    ctx.fill();

    // Fone de ritmo
    ctx.strokeStyle = "#facc15";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(0, -24, 15, Math.PI * 1.1, Math.PI * 1.9);
    ctx.stroke();

    // Olhos
    ctx.fillStyle = "#0f172a";
    ctx.beginPath();
    ctx.arc(-4.5, -25, 2.2, 0, Math.PI * 2);
    ctx.arc(4.5, -25, 2.2, 0, Math.PI * 2);
    ctx.fill();

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#4ade80";
    ctx.fillText("VOCÊ (SETINHAS)", 0, 44 + hop);
    ctx.restore();
  }

  function draw() {
    ctx.fillStyle = "#090d16";
    ctx.fillRect(0, 0, W, H);

    // Pista central das setinhas
    ctx.fillStyle = "#111827";
    ctx.fillRect(TRACK_X, 0, TRACK_W, H);

    LANES.forEach((lane, idx) => {
      const lx = TRACK_X + idx * LANE_W;
      const cx = lx + LANE_W / 2;

      ctx.strokeStyle = "rgba(148, 163, 184, 0.14)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(lx, 0);
      ctx.lineTo(lx, H);
      ctx.stroke();

      if (playerPose.lane === lane && playerPose.flash > 0) {
        ctx.fillStyle = `rgba(255, 255, 255, ${(playerPose.flash * 0.16).toFixed(3)})`;
        ctx.fillRect(lx, 0, LANE_W, H);
      }

      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, HIT_Y, 24, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(15, 23, 42, 0.85)";
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = COLORS[lane];
      ctx.stroke();
      ctx.restore();

      drawArrowShape(cx, HIT_Y, 13, lane, "rgba(15, 23, 42, 0.9)", COLORS[lane]);
    });

    // Linha de batida
    ctx.save();
    ctx.strokeStyle = "#e2e8f0";
    ctx.lineWidth = 2;
    ctx.setLineDash([7, 5]);
    ctx.beginPath();
    ctx.moveTo(TRACK_X, HIT_Y);
    ctx.lineTo(TRACK_X + TRACK_W, HIT_Y);
    ctx.stroke();
    ctx.restore();

    // Setas caindo
    for (const n of notes) {
      const col = COLORS[n.lane];
      ctx.save();
      ctx.beginPath();
      ctx.arc(n.x, n.y, 23, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(255, 255, 255, 0.96)";
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = col;
      ctx.stroke();
      ctx.restore();

      drawArrowShape(n.x, n.y, 13, n.lane, col, "#0f172a");
    }

    // Feedback de pontuação
    for (const fx of effects) {
      ctx.save();
      ctx.globalAlpha = Math.max(0, fx.alpha);
      ctx.font = "bold 14px Arial";
      ctx.textAlign = "center";
      ctx.fillStyle = fx.color;
      ctx.fillText(fx.text, fx.x, fx.y);
      ctx.restore();
    }

    // Personagens nas laterais
    drawOpponent(105, H - 115);
    drawPlayer(W - 105, H - 115);
  }

  function loop(now) {
    const dt = Math.min(32, now - lastFrameTime);
    lastFrameTime = now;
    const dtFactor = dt / 16.67;

    update(now, dtFactor);
    draw();

    if (gameState === "playing") {
      animId = requestAnimationFrame(loop);
    }
  }

  startBtn.addEventListener("click", startGame);
  restartBtn.addEventListener("click", returnToMenu);
  updateHUD();
  draw();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=620, scrolling=False)
