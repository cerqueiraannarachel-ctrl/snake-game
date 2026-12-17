import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Duelo de Setinhas — Dueto Cartoon | Streamlit",
    page_icon="⭐",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.3rem;
            padding-bottom: 1rem;
            max-width: 820px;
        }
        #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⭐ Duelo de Setinhas — Dueto Cartoon")
st.caption("Cante em dueto por **1:50** contra personagens inspirados em **Bob Esponja**, **Tom e Jerry** e **O Incrível Mundo de Gumball**! Controle o personagem da **direita** com as **setinhas do teclado** (⬅ ⬇ ⬆ ➡). Acerto perfeito = **100 pontos**.")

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
    font-family: 'Trebuchet MS', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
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
    max-width: 720px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #141824;
    border: 2px solid #2e374d;
    border-radius: 14px;
    padding: 10px 16px;
    margin-bottom: 10px;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.45);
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
    background: #090d16;
    color: #4ade80;
    padding: 4px 12px;
    border-radius: 9px;
    border: 1px solid #22c55e66;
    font-size: 17px;
    font-weight: 900;
  }

  .info-badge {
    background: #090d16;
    color: #facc15;
    padding: 4px 10px;
    border-radius: 9px;
    border: 1px solid #facc1555;
    font-size: 13px;
    font-weight: 800;
  }

  .stage {
    position: relative;
    width: 100%;
    max-width: 720px;
    height: 530px;
    border-radius: 18px;
    overflow: hidden;
    border: 3px solid #475569;
    box-shadow: 0 16px 38px rgba(0, 0, 0, 0.65);
    background: #090d16;
    outline: none;
  }

  canvas {
    width: 100%;
    height: 100%;
    display: block;
  }

  .btn-pause-corner {
    position: absolute;
    top: 14px;
    right: 14px;
    z-index: 8;
    background: rgba(15, 23, 42, 0.9);
    color: #f8fafc;
    border: 2px solid #64748b;
    border-radius: 10px;
    padding: 8px 14px;
    font-size: 14px;
    font-weight: 800;
    cursor: pointer;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45);
    transition: transform 0.1s ease, background 0.12s ease;
  }

  .btn-pause-corner:hover {
    background: #1e293b;
    transform: translateY(-1px);
  }

  .menu-overlay, .pause-overlay, .end-overlay {
    position: absolute;
    inset: 0;
    background: rgba(9, 13, 22, 0.94);
    backdrop-filter: blur(6px);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 22px;
    gap: 12px;
    z-index: 10;
  }

  .hidden {
    display: none !important;
  }

  .menu-overlay h2, .pause-overlay h2, .end-overlay h2 {
    margin: 0;
    font-size: 28px;
    color: #facc15;
    text-shadow: 0 2px 10px rgba(250, 204, 21, 0.25);
  }

  .menu-grid {
    width: 100%;
    max-width: 490px;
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
    border: 2px solid #475569;
    border-radius: 10px;
    padding: 9px 12px;
    font-size: 15px;
    font-weight: 700;
    cursor: pointer;
  }

  .pause-actions {
    display: flex;
    flex-direction: column;
    gap: 10px;
    width: 100%;
    max-width: 280px;
    margin-top: 6px;
  }

  .pause-option-btn {
    background: #1e293b;
    color: #f8fafc;
    border: 2px solid #475569;
    border-radius: 11px;
    padding: 11px 18px;
    font-size: 16px;
    font-weight: 800;
    cursor: pointer;
    transition: transform 0.1s ease, background 0.12s ease;
  }

  .pause-option-btn:hover {
    background: #334155;
    transform: translateY(-1px);
  }

  .btn-start, .btn-restart {
    margin-top: 6px;
    background: linear-gradient(135deg, #4ade80, #16a34a);
    color: #052e16;
    border: none;
    border-radius: 12px;
    padding: 12px 32px;
    font-size: 17px;
    font-weight: 900;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(34, 197, 94, 0.38);
    transition: transform 0.12s ease, filter 0.12s ease;
  }

  .btn-start:hover, .btn-restart:hover {
    transform: translateY(-2px);
    filter: brightness(1.08);
  }

  .final-score {
    font-size: 44px;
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
      <span>Tempo:</span>
      <span id="hudTime" class="info-badge">0:00 / 1:50</span>
    </div>
    <div class="hud-item">
      <span>Vez:</span>
      <span id="hudTurn" class="info-badge">Dueto</span>
    </div>
    <div class="hud-item">
      <span>Vel:</span>
      <span id="hudSpeed" class="info-badge">-</span>
    </div>
  </div>

  <div id="stageBox" class="stage" tabindex="0">
    <canvas id="gameCanvas" width="720" height="530"></canvas>

    <button id="pauseBtn" class="btn-pause-corner hidden" type="button">⏸ Pausar</button>

    <div id="startMenu" class="menu-overlay">
      <h2>🎤 Dueto Cartoon — 1:50</h2>
      <div class="menu-grid">
        <div class="field-group">
          <label for="opponentSelect">Escolha o oponente e o cenário (você joga à direita com as setinhas):</label>
          <select id="opponentSelect">
            <option value="spongebob">Bob Esponja (Cenário Fenda do Biquíni)</option>
            <option value="tomjerry">Tom e Jerry (Cenário Sala da Casa)</option>
            <option value="gumball">Gumball (Cenário Ruas de Elmore)</option>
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
            <option value="twinkle">Brilha, Brilha Estrelinha (Dueto 1:50)</option>
          </select>
        </div>
      </div>

      <button id="startBtn" class="btn-start" type="button">Iniciar Dueto</button>
    </div>

    <div id="pauseOverlay" class="pause-overlay hidden">
      <h2>Jogo Pausado</h2>
      <div class="pause-actions">
        <button id="resumeBtn" class="pause-option-btn" type="button">Continuar</button>
        <button id="chooseOpponentBtn" class="pause-option-btn" type="button">Escolher oponentes</button>
        <button id="pauseRestartBtn" class="pause-option-btn" type="button">Reiniciar</button>
      </div>
    </div>

    <div id="endOverlay" class="end-overlay hidden">
      <h2>Dueto Concluído! (1:50)</h2>
      <p>Pontuação final do jogador</p>
      <div id="finalScore" class="final-score">0 pts</div>
      <p id="endStats" style="color:#cbd5e1;font-size:15px;"></p>
      <button id="restartBtn" class="btn-restart" type="button">Voltar ao Menu</button>
    </div>
  </div>

<script>
  const stageBox = document.getElementById("stageBox");
  const canvas = document.getElementById("gameCanvas");
  const ctx = canvas.getContext("2d");

  const scoreEl = document.getElementById("score");
  const hudTimeEl = document.getElementById("hudTime");
  const hudTurnEl = document.getElementById("hudTurn");
  const hudSpeedEl = document.getElementById("hudSpeed");

  const pauseBtn = document.getElementById("pauseBtn");
  const pauseOverlay = document.getElementById("pauseOverlay");
  const resumeBtn = document.getElementById("resumeBtn");
  const chooseOpponentBtn = document.getElementById("chooseOpponentBtn");
  const pauseRestartBtn = document.getElementById("pauseRestartBtn");

  const startMenu = document.getElementById("startMenu");
  const opponentSelect = document.getElementById("opponentSelect");
  const speedSelect = document.getElementById("speedSelect");
  const startBtn = document.getElementById("startBtn");

  const endOverlay = document.getElementById("endOverlay");
  const finalScoreEl = document.getElementById("finalScore");
  const endStatsEl = document.getElementById("endStats");
  const restartBtn = document.getElementById("restartBtn");

  const W = canvas.width;
  const H = canvas.height;

  const TRACK_X = 230;
  const TRACK_W = 260;
  const LANES = ["left", "down", "up", "right"];
  const LANE_W = TRACK_W / 4;
  const ANGLES = { left: Math.PI, down: Math.PI / 2, up: -Math.PI / 2, right: 0 };
  const COLORS = { left: "#ff5ca8", down: "#38bdf8", up: "#4ade80", right: "#facc15" };

  const TARGET_Y = 82;
  const HIT_TOLERANCE = 42;
  const PERFECT_TOLERANCE = 18;
  const SONG_DURATION_MS = 110000;

  const SPEED_CONFIG = {
    easy: { label: "Fácil", speedPxPerSec: 165, stepMs: 1100 },
    medium: { label: "Médio", speedPxPerSec: 235, stepMs: 820 },
    hard: { label: "Difícil", speedPxPerSec: 320, stepMs: 580 }
  };

  const OPPONENT_NAMES = {
    spongebob: "BOB ESPONJA",
    tomjerry: "TOM & JERRY",
    gumball: "GUMBALL"
  };

  const PHRASES = [
    { lane: "left", freq: 261.63 },
    { lane: "left", freq: 261.63 },
    { lane: "right", freq: 392.00 },
    { lane: "right", freq: 392.00 },
    { lane: "up", freq: 440.00 },
    { lane: "up", freq: 440.00 },
    { lane: "right", freq: 392.00 },
    { lane: "down", freq: 349.23 },
    { lane: "down", freq: 349.23 },
    { lane: "up", freq: 329.63 },
    { lane: "up", freq: 329.63 },
    { lane: "down", freq: 293.66 },
    { lane: "down", freq: 293.66 },
    { lane: "left", freq: 261.63 }
  ];

  function buildDuetSchedule(stepMs) {
    const schedule = [];
    const activeEndMs = SONG_DURATION_MS - 3000;
    let t = 900;
    let phraseIdx = 0;
    let turn = "opponent";
    let turnCounter = 0;

    while (t < activeEndMs) {
      const notesInTurn = 4;
      for (let i = 0; i < notesInTurn && t < activeEndMs; i++) {
        const base = PHRASES[phraseIdx % PHRASES.length];
        schedule.push({
          timeMs: t,
          singer: turn,
          isTurnStart: i === 0,
          lane: base.lane,
          freq: base.freq,
          y: H + 36,
          hit: false,
          missed: false,
          cpuSang: false,
          _spawned: false,
          _announced: false
        });
        phraseIdx += 1;
        t += stepMs;
      }
      turnCounter += 1;
      if (turnCounter % 4 === 0) {
        turn = "player";
      } else {
        turn = turn === "opponent" ? "player" : "opponent";
      }
      t += Math.round(stepMs * 0.45);
    }
    return schedule;
  }

  let gameState = "menu";
  let chosenOpponent = "spongebob";
  let chosenSpeedKey = "easy";
  let schedule = [];
  let activeNotes = [];
  let effects = [];
  let songStartTime = 0;
  let pauseStartedAt = 0;
  let elapsedMs = 0;
  let lastFrameTime = 0;
  let grooveTime = 0;

  let score = 0;
  let perfectHits = 0;
  let goodHits = 0;
  let missedNotes = 0;

  let yourTurnBanner = 0; // timer em segundos para mostrar "SUA VEZ!"
  let playerPose = { lane: "down", anim: 0, flash: 0, sing: 0 };
  let opponentPose = { lane: "up", anim: 0, sing: 0 };
  let currentTurnLabel = "Dueto";
  let animId = null;
  let audioCtx = null;

  function getLaneMotion(lane, strength) {
    if (lane === "left") {
      return { dx: -17 * strength, dy: 2 * strength, tilt: -0.22 * strength, squashY: 1 };
    }
    if (lane === "down") {
      return { dx: 0, dy: 13 * strength, tilt: 0.04 * strength, squashY: 1 - 0.17 * strength };
    }
    if (lane === "up") {
      return { dx: 0, dy: -23 * strength, tilt: 0, squashY: 1 + 0.08 * strength };
    }
    return { dx: 17 * strength, dy: 2 * strength, tilt: 0.22 * strength, squashY: 1 };
  }

  function formatClock(ms) {
    const totalSec = Math.max(0, Math.min(110, Math.floor(ms / 1000)));
    const mins = Math.floor(totalSec / 60);
    const secs = totalSec % 60;
    return `${mins}:${secs < 10 ? "0" : ""}${secs}`;
  }

  function playTone(freq, isPlayer) {
    try {
      if (!audioCtx) {
        const AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (AudioContextClass) audioCtx = new AudioContextClass();
      }
      if (!audioCtx) return;
      if (audioCtx.state === "suspended") audioCtx.resume();

      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = isPlayer ? "triangle" : "sine";
      osc.frequency.value = freq;
      gain.gain.setValueAtTime(isPlayer ? 0.085 : 0.055, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.18);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + 0.19);
    } catch (e) {}
  }

  function updateHUD() {
    scoreEl.textContent = score;
    hudTimeEl.textContent = `${formatClock(elapsedMs)} / 1:50`;
    hudTurnEl.textContent = currentTurnLabel;
    hudSpeedEl.textContent = SPEED_CONFIG[chosenSpeedKey]?.label || "-";
  }

  function startGame() {
    if (animId) cancelAnimationFrame(animId);
    chosenOpponent = opponentSelect.value;
    chosenSpeedKey = speedSelect.value;
    const cfg = SPEED_CONFIG[chosenSpeedKey];

    schedule = buildDuetSchedule(cfg.stepMs);
    activeNotes = [];
    effects = [];
    score = 0;
    perfectHits = 0;
    goodHits = 0;
    missedNotes = 0;
    elapsedMs = 0;
    pauseStartedAt = 0;
    grooveTime = 0;
    yourTurnBanner = 0;
    currentTurnLabel = "Vez do Oponente";
    playerPose = { lane: "down", anim: 0, flash: 0, sing: 0 };
    opponentPose = { lane: "up", anim: 0, sing: 0 };

    gameState = "playing";
    startMenu.classList.add("hidden");
    pauseOverlay.classList.add("hidden");
    endOverlay.classList.add("hidden");
    pauseBtn.classList.remove("hidden");
    updateHUD();

    const now = performance.now();
    songStartTime = now;
    lastFrameTime = now;

    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function pauseGame() {
    if (gameState !== "playing") return;
    gameState = "paused";
    pauseStartedAt = performance.now();
    if (animId) cancelAnimationFrame(animId);
    pauseOverlay.classList.remove("hidden");
    draw();
  }

  function resumeGame() {
    if (gameState !== "paused") return;
    const now = performance.now();
    songStartTime += now - pauseStartedAt;
    lastFrameTime = now;
    gameState = "playing";
    pauseOverlay.classList.add("hidden");
    try { stageBox.focus({ preventScroll: true }); } catch (e) { stageBox.focus(); }
    animId = requestAnimationFrame(loop);
  }

  function returnToMenu() {
    if (animId) cancelAnimationFrame(animId);
    gameState = "menu";
    pauseOverlay.classList.add("hidden");
    endOverlay.classList.add("hidden");
    pauseBtn.classList.add("hidden");
    startMenu.classList.remove("hidden");
    draw();
  }

  function finishSong() {
    gameState = "ended";
    elapsedMs = SONG_DURATION_MS;
    currentTurnLabel = "Fim (1:50)";
    pauseBtn.classList.add("hidden");
    updateHUD();
    finalScoreEl.textContent = `${score} ${score === 1 ? "ponto" : "pontos"}`;
    endStatsEl.textContent = `Perfeitos: ${perfectHits} (+${perfectHits * 100}) | Bons: ${goodHits} | Perdidos: ${missedNotes}`;
    endOverlay.classList.remove("hidden");
  }

  function handlePlayerArrow(lane) {
    if (gameState !== "playing") return;
    playerPose.lane = lane;
    playerPose.anim = 1;
    playerPose.flash = 1;
    playerPose.sing = 1;

    let bestNote = null;
    let bestDist = Infinity;
    for (const n of activeNotes) {
      if (!n.hit && !n.missed && n.singer === "player" && n.lane === lane) {
        const dist = Math.abs(n.y - TARGET_Y);
        if (dist <= HIT_TOLERANCE && dist < bestDist) {
          bestDist = dist;
          bestNote = n;
        }
      }
    }

    if (bestNote) {
      bestNote.hit = true;
      playTone(bestNote.freq, true);
      if (bestDist <= PERFECT_TOLERANCE) {
        score += 100;
        perfectHits += 1;
        effects.push({ x: bestNote.x, y: TARGET_Y + 28, text: "PERFEITO! +100", color: "#4ade80", alpha: 1 });
      } else {
        score += 50;
        goodHits += 1;
        effects.push({ x: bestNote.x, y: TARGET_Y + 28, text: "BOA! +50", color: "#facc15", alpha: 1 });
      }
      updateHUD();
    } else {
      effects.push({
        x: TRACK_X + LANES.indexOf(lane) * LANE_W + LANE_W / 2,
        y: TARGET_Y + 24,
        text: "FORA DO TEMPO",
        color: "#f87171",
        alpha: 0.9
      });
    }
  }

  window.addEventListener("keydown", (e) => {
    if (["ArrowLeft", "ArrowDown", "ArrowUp", "ArrowRight"].includes(e.key)) {
      e.preventDefault();
      if (e.repeat || gameState !== "playing") return;
      if (e.key === "ArrowLeft") handlePlayerArrow("left");
      else if (e.key === "ArrowDown") handlePlayerArrow("down");
      else if (e.key === "ArrowUp") handlePlayerArrow("up");
      else if (e.key === "ArrowRight") handlePlayerArrow("right");
    }
  }, { passive: false });

  function update(now, dtSec) {
    if (gameState !== "playing") return;
    grooveTime += dtSec * 6.5;
    elapsedMs = now - songStartTime;
    const cfg = SPEED_CONFIG[chosenSpeedKey];
    const travelTimeMs = ((H - TARGET_Y) / cfg.speedPxPerSec) * 1000;

    for (const item of schedule) {
      // Dispara o aviso "SUA VEZ!" ~1.25s antes da primeira nota do jogador chegar no alvo
      if (item.singer === "player" && item.isTurnStart && !item._announced && elapsedMs >= item.timeMs - 1250) {
        item._announced = true;
        yourTurnBanner = 1.2;
      }

      if (!item._spawned && elapsedMs >= item.timeMs - travelTimeMs) {
        item._spawned = true;
        const laneIdx = LANES.indexOf(item.lane);
        activeNotes.push({
          ...item,
          x: TRACK_X + laneIdx * LANE_W + LANE_W / 2,
          y: H + 32
        });
      }
    }

    if (yourTurnBanner > 0) yourTurnBanner = Math.max(0, yourTurnBanner - dtSec);
    if (playerPose.anim > 0) playerPose.anim = Math.max(0, playerPose.anim - 4.2 * dtSec);
    if (playerPose.flash > 0) playerPose.flash = Math.max(0, playerPose.flash - 5.2 * dtSec);
    if (playerPose.sing > 0) playerPose.sing = Math.max(0, playerPose.sing - 2.6 * dtSec);
    if (opponentPose.anim > 0) opponentPose.anim = Math.max(0, opponentPose.anim - 3.8 * dtSec);
    if (opponentPose.sing > 0) opponentPose.sing = Math.max(0, opponentPose.sing - 2.6 * dtSec);

    for (const n of activeNotes) {
      if (!n.hit && !n.missed) {
        n.y -= cfg.speedPxPerSec * dtSec;

        if (n.singer === "opponent") {
          currentTurnLabel = "Vez do Oponente";
          if (!n.cpuSang && n.y <= TARGET_Y + 6) {
            n.cpuSang = true;
            n.hit = true;
            opponentPose.lane = n.lane;
            opponentPose.anim = 1;
            opponentPose.sing = 1;
            playTone(n.freq, false);
            effects.push({ x: n.x, y: TARGET_Y + 26, text: "♪", color: "#c084fc", alpha: 1 });
          }
        } else {
          currentTurnLabel = "SUA VEZ!";
          if (n.y < TARGET_Y - HIT_TOLERANCE - 10) {
            n.missed = true;
            missedNotes += 1;
            effects.push({ x: n.x, y: TARGET_Y + 26, text: "PERDEU", color: "#f87171", alpha: 1 });
          }
        }
      }
    }

    activeNotes = activeNotes.filter((n) => !n.hit && !(n.missed && n.y < -45));

    for (const fx of effects) {
      fx.y -= 42 * dtSec;
      fx.alpha -= 1.45 * dtSec;
    }
    effects = effects.filter((fx) => fx.alpha > 0);

    updateHUD();

    if (elapsedMs >= SONG_DURATION_MS) {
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

  function drawOpponentBackground() {
    if (chosenOpponent === "spongebob") {
      // Fenda do Biquíni (fundo do mar com bolhas e areia)
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0369a1");
      grad.addColorStop(0.75, "#0ea5e9");
      grad.addColorStop(1, "#0284c7");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      // Flores no céu do mar
      ctx.strokeStyle = "rgba(255, 255, 255, 0.25)";
      ctx.lineWidth = 4;
      for (const [fx, fy] of [[75, 95], [160, 175], [580, 120], [645, 210]]) {
        ctx.beginPath();
        ctx.arc(fx, fy, 16, 0, Math.PI * 2);
        ctx.stroke();
      }

      // Bolhas subindo
      ctx.fillStyle = "rgba(255, 255, 255, 0.22)";
      const bubbleY = (grooveTime * 18) % H;
      for (let i = 0; i < 6; i++) {
        const bx = 40 + i * 115;
        const by = (H - bubbleY - i * 85 + H * 2) % H;
        ctx.beginPath();
        ctx.arc(bx, by, 7 + (i % 3) * 3, 0, Math.PI * 2);
        ctx.fill();
      }

      // Casa abacaxi ao fundo à esquerda
      ctx.fillStyle = "#f97316";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.ellipse(78, H - 135, 36, 52, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#22c55e";
      ctx.beginPath();
      ctx.moveTo(78, H - 185);
      ctx.lineTo(54, H - 220);
      ctx.lineTo(78, H - 200);
      ctx.lineTo(102, H - 220);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      // Areia
      ctx.fillStyle = "#fde68a";
      ctx.fillRect(0, H - 86, W, 86);
      ctx.strokeStyle = "#eab308";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 86);
      ctx.lineTo(W, H - 86);
      ctx.stroke();
    } else if (chosenOpponent === "tomjerry") {
      // Sala da casa clássica (Tom & Jerry)
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#7c2d12");
      grad.addColorStop(1, "#b45309");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      // Rodapé de madeira
      ctx.fillStyle = "#fef3c7";
      ctx.fillRect(0, H - 110, W, 24);
      ctx.strokeStyle = "#78350f";
      ctx.lineWidth = 2;
      ctx.strokeRect(0, H - 110, W, 24);

      // Toca do Jerry na parede
      ctx.fillStyle = "#1c1917";
      ctx.beginPath();
      ctx.arc(62, H - 86, 20, Math.PI, 0);
      ctx.fill();

      // Piso de madeira
      ctx.fillStyle = "#92400e";
      ctx.fillRect(0, H - 86, W, 86);
      ctx.strokeStyle = "#451a03";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 86);
      ctx.lineTo(W, H - 86);
      ctx.stroke();
    } else {
      // Ruas de Elmore (O Incrível Mundo de Gumball)
      const grad = ctx.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#38bdf8");
      grad.addColorStop(0.68, "#bae6fd");
      grad.addColorStop(1, "#e0f2fe");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);

      // Nuvens fofas
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(90, 95, 24, 0, Math.PI * 2);
      ctx.arc(118, 92, 28, 0, Math.PI * 2);
      ctx.arc(146, 98, 22, 0, Math.PI * 2);
      ctx.fill();

      // Casas coloridas de Elmore
      ctx.fillStyle = "#fb7185";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 3;
      ctx.fillRect(28, H - 175, 76, 89);
      ctx.strokeRect(28, H - 175, 76, 89);
      ctx.fillStyle = "#4ade80";
      ctx.fillRect(118, H - 155, 68, 69);
      ctx.strokeRect(118, H - 155, 68, 69);

      // Calçada e grama
      ctx.fillStyle = "#22c55e";
      ctx.fillRect(0, H - 96, W, 16);
      ctx.fillStyle = "#94a3b8";
      ctx.fillRect(0, H - 80, W, 80);
      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(0, H - 80);
      ctx.lineTo(W, H - 80);
      ctx.stroke();
    }
  }

  function drawCartoonOpponent(x, y) {
    const pulse = Math.sin(opponentPose.anim * Math.PI);
    const motion = getLaneMotion(opponentPose.lane, pulse);
    const idleBob = Math.sin(grooveTime) * 2.5;
    const isSinging = opponentPose.sing > 0.15;
    const armSwing = Math.sin(grooveTime + 1.1) * 5 + (opponentPose.lane === "up" ? -8 * pulse : 0);

    ctx.save();
    ctx.fillStyle = "rgba(0, 0, 0, 0.38)";
    ctx.beginPath();
    ctx.ellipse(x + motion.dx * 0.5, y + 42, 34, 8, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.translate(x + motion.dx, y + motion.dy - idleBob);
    ctx.rotate(motion.tilt);
    ctx.scale(1, motion.squashY);

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 4;

    if (chosenOpponent === "spongebob") {
      // Pernas amarelas finas e sapatos pretos
      ctx.fillStyle = "#facc15";
      ctx.fillRect(-14, 18, 6, 18);
      ctx.fillRect(8, 18, 6, 18);
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.ellipse(-11, 37, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(11, 37, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();

      // Braço esquerdo
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.moveTo(-22, -4);
      ctx.lineTo(-34, 8 + armSwing);
      ctx.stroke();

      // Corpo quadrado esponja amarelo
      ctx.fillStyle = "#facc15";
      ctx.strokeStyle = "#090d16";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.roundRect(-24, -42, 48, 48, 8);
      ctx.fill();
      ctx.stroke();

      // Poros verdes da esponja
      ctx.fillStyle = "#ca8a04";
      ctx.beginPath();
      ctx.arc(-15, -30, 3.5, 0, Math.PI * 2);
      ctx.arc(16, -24, 3, 0, Math.PI * 2);
      ctx.arc(-14, -10, 2.5, 0, Math.PI * 2);
      ctx.fill();

      // Camisa branca, gravata vermelha e calça marrom
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(-22, 4, 44, 11);
      ctx.fillStyle = "#78350f";
      ctx.fillRect(-22, 14, 44, 9);
      ctx.strokeRect(-22, 4, 44, 19);
      ctx.fillStyle = "#ef4444";
      ctx.beginPath();
      ctx.moveTo(0, 4);
      ctx.lineTo(-5, 16);
      ctx.lineTo(0, 21);
      ctx.lineTo(5, 16);
      ctx.closePath();
      ctx.fill();

      // Olhos grandes azuis
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(-8, -24, 9, 0, Math.PI * 2);
      ctx.arc(8, -24, 9, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.arc(-8, -24, 4.5, 0, Math.PI * 2);
      ctx.arc(8, -24, 4.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-8, -24, 2.2, 0, Math.PI * 2);
      ctx.arc(8, -24, 2.2, 0, Math.PI * 2);
      ctx.fill();

      // Sorriso com dois dentinhos
      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(0, -6, isSinging ? 8 : 6, isSinging ? 6 : 3.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(-5, -9, 4, 4);
      ctx.fillRect(1, -9, 4, 4);
    } else if (chosenOpponent === "tomjerry") {
      // Tom (gato cinza-azulado)
      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.roundRect(-16, 16, 11, 18, 5);
      ctx.roundRect(5, 16, 11, 18, 5);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#f8fafc";
      ctx.beginPath();
      ctx.ellipse(-10, 35, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(10, 35, 10, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.roundRect(-22, -14, 44, 34, 12);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#e2e8f0";
      ctx.beginPath();
      ctx.ellipse(0, 3, 12, 13, 0, 0, Math.PI * 2);
      ctx.fill();

      // Cabeça e orelhas de gato
      ctx.fillStyle = "#64748b";
      ctx.beginPath();
      ctx.moveTo(-18, -42);
      ctx.lineTo(-14, -64);
      ctx.lineTo(-4, -48);
      ctx.closePath();
      ctx.moveTo(18, -42);
      ctx.lineTo(14, -64);
      ctx.lineTo(4, -48);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.arc(0, -34, 19, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#fef08a";
      ctx.beginPath();
      ctx.arc(-6, -36, 5.5, 0, Math.PI * 2);
      ctx.arc(7, -36, 5.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-5, -36, 2.2, 0, Math.PI * 2);
      ctx.arc(8, -36, 2.2, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(1, -22, isSinging ? 6 : 4, isSinging ? 6 : 2.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      // Mini Jerry ao lado do Tom
      ctx.save();
      ctx.translate(-38, 22);
      ctx.fillStyle = "#92400e";
      ctx.beginPath();
      ctx.arc(-5, -14, 6, 0, Math.PI * 2);
      ctx.arc(7, -14, 6, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(1, -4, 10, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(-2, -6, 3, 0, Math.PI * 2);
      ctx.arc(4, -6, 3, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    } else {
      // Gumball (gato azul com suéter bege)
      ctx.fillStyle = "#d97706";
      ctx.beginPath();
      ctx.roundRect(-15, 16, 10, 18, 4);
      ctx.roundRect(5, 16, 10, 18, 4);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.ellipse(-10, 35, 9.5, 5.5, 0, 0, Math.PI * 2);
      ctx.ellipse(10, 35, 9.5, 5.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      // Suéter bege com gola listrada
      ctx.fillStyle = "#fde68a";
      ctx.beginPath();
      ctx.roundRect(-21, -13, 42, 32, 10);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#92400e";
      ctx.fillRect(-19, -11, 38, 5);

      // Cabeça azul grande e orelhas de gato
      ctx.fillStyle = "#38bdf8";
      ctx.beginPath();
      ctx.moveTo(-17, -42);
      ctx.lineTo(-14, -62);
      ctx.lineTo(-4, -48);
      ctx.closePath();
      ctx.moveTo(17, -42);
      ctx.lineTo(14, -62);
      ctx.lineTo(4, -48);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();

      ctx.beginPath();
      ctx.ellipse(0, -33, 22, 19, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();

      ctx.fillStyle = "#ffffff";
      ctx.beginPath();
      ctx.arc(-8, -35, 7, 0, Math.PI * 2);
      ctx.arc(8, -35, 7, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#090d16";
      ctx.beginPath();
      ctx.arc(-7, -35, 3, 0, Math.PI * 2);
      ctx.arc(9, -35, 3, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#f97316";
      ctx.beginPath();
      ctx.arc(0, -27, 3.2, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#7f1d1d";
      ctx.beginPath();
      ctx.ellipse(0, -19, isSinging ? 6.5 : 4.5, isSinging ? 6 : 2.5, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }

    // Microfone na mão direita
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.moveTo(22, -4);
    ctx.lineTo(32, -16 - armSwing * 0.5);
    ctx.stroke();
    ctx.fillStyle = "#475569";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(34, -19 - armSwing * 0.5, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#f8fafc";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.strokeText(OPPONENT_NAMES[chosenOpponent] || "OPONENTE", 0, 58);
    ctx.fillText(OPPONENT_NAMES[chosenOpponent] || "OPONENTE", 0, 58);
    ctx.restore();
  }

  function drawCartoonPlayer(x, y) {
    const pulse = Math.sin(playerPose.anim * Math.PI);
    const motion = getLaneMotion(playerPose.lane, pulse);
    const idleBob = Math.sin(grooveTime + 0.6) * 2.5;
    const isSinging = playerPose.sing > 0.15;
    const armSwing = Math.sin(grooveTime) * 5 + (playerPose.lane === "up" ? -8 * pulse : 0);

    ctx.save();
    ctx.fillStyle = "rgba(0, 0, 0, 0.38)";
    ctx.beginPath();
    ctx.ellipse(x + motion.dx * 0.5, y + 42, 32, 8, 0, 0, Math.PI * 2);
    ctx.fill();

    ctx.translate(x + motion.dx, y + motion.dy - idleBob);
    ctx.rotate(motion.tilt);
    ctx.scale(1, motion.squashY);

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 4;
    ctx.fillStyle = "#1d4ed8";
    ctx.beginPath();
    ctx.roundRect(-17, 16, 12, 18, 5);
    ctx.roundRect(5, 16, 12, 18, 5);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#facc15";
    ctx.beginPath();
    ctx.ellipse(-11, 35, 11.5, 6.5, 0, 0, Math.PI * 2);
    ctx.ellipse(11, 35, 11.5, 6.5, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#ef4444";
    ctx.beginPath();
    ctx.roundRect(-24, -15, 48, 36, 12);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#facc15";
    ctx.beginPath();
    ctx.roundRect(-7, -13, 14, 33, 4);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#fed7aa";
    ctx.beginPath();
    ctx.arc(0, -34, 20, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#1e293b";
    ctx.beginPath();
    ctx.arc(0, -37, 20.5, Math.PI * 1.02, Math.PI * 1.98);
    ctx.lineTo(14, -42);
    ctx.lineTo(4, -36);
    ctx.lineTo(-5, -43);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 4.5;
    ctx.beginPath();
    ctx.arc(0, -34, 22.5, Math.PI * 1.05, Math.PI * 1.95);
    ctx.stroke();
    ctx.fillStyle = "#0284c7";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.roundRect(-27, -41, 8, 15, 4);
    ctx.roundRect(19, -41, 8, 15, 4);
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = "#ffffff";
    ctx.beginPath();
    ctx.arc(-7, -34, 6, 0, Math.PI * 2);
    ctx.arc(6, -34, 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.fillStyle = "#090d16";
    ctx.beginPath();
    ctx.arc(-6, -34, 2.8, 0, Math.PI * 2);
    ctx.arc(7, -34, 2.8, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#7f1d1d";
    ctx.beginPath();
    ctx.ellipse(-1, -21, isSinging ? 6.5 : 4.5, isSinging ? 7 : 2.8, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 6;
    ctx.beginPath();
    ctx.moveTo(-21, -5);
    ctx.lineTo(-31, -18 - armSwing * 0.5);
    ctx.stroke();
    ctx.fillStyle = "#475569";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(-33, -21 - armSwing * 0.5, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    ctx.font = "bold 12px Arial";
    ctx.textAlign = "center";
    ctx.fillStyle = "#4ade80";
    ctx.strokeStyle = "#090d16";
    ctx.lineWidth = 3;
    ctx.strokeText("VOCÊ (SETINHAS)", 0, 58);
    ctx.fillText("VOCÊ (SETINHAS)", 0, 58);
    ctx.restore();
  }

  function draw() {
    drawOpponentBackground();

    ctx.fillStyle = "rgba(11, 15, 25, 0.88)";
    ctx.fillRect(TRACK_X, 0, TRACK_W, H);
    ctx.strokeStyle = "rgba(148, 163, 184, 0.25)";
    ctx.lineWidth = 2;
    ctx.strokeRect(TRACK_X, 0, TRACK_W, H);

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
        ctx.fillStyle = `rgba(255, 255, 255, ${(playerPose.flash * 0.18).toFixed(3)})`;
        ctx.fillRect(lx, 0, LANE_W, H);
      }

      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, TARGET_Y, 24, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
      ctx.fill();
      ctx.lineWidth = 2.5;
      ctx.strokeStyle = COLORS[lane];
      ctx.stroke();
      ctx.restore();

      drawArrowShape(cx, TARGET_Y, 13, lane, "rgba(15, 23, 42, 0.92)", COLORS[lane]);
    });

    ctx.save();
    ctx.strokeStyle = "#f8fafc";
    ctx.lineWidth = 2;
    ctx.setLineDash([7, 5]);
    ctx.beginPath();
    ctx.moveTo(TRACK_X, TARGET_Y);
    ctx.lineTo(TRACK_X + TRACK_W, TARGET_Y);
    ctx.stroke();
    ctx.restore();

    for (const n of activeNotes) {
      const col = n.singer === "player" ? COLORS[n.lane] : "#c084fc";
      ctx.save();
      ctx.beginPath();
      ctx.arc(n.x, n.y, 23, 0, Math.PI * 2);
      ctx.fillStyle = n.singer === "player" ? "rgba(255, 255, 255, 0.96)" : "rgba(30, 20, 55, 0.92)";
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.strokeStyle = col;
      ctx.stroke();
      ctx.restore();

      drawArrowShape(
        n.x,
        n.y,
        13,
        n.lane,
        col,
        n.singer === "player" ? "#0f172a" : "#f8fafc"
      );
    }

    for (const fx of effects) {
      ctx.save();
      ctx.globalAlpha = Math.max(0, fx.alpha);
      ctx.font = "bold 14px Arial";
      ctx.textAlign = "center";
      ctx.fillStyle = fx.color;
      ctx.fillText(fx.text, fx.x, fx.y);
      ctx.restore();
    }

    drawCartoonOpponent(115, H - 128);
    drawCartoonPlayer(W - 115, H - 128);

    // Banner grande e chamativo "SUA VEZ!" antes das suas notas
    if (yourTurnBanner > 0 && gameState === "playing") {
      const alpha = Math.min(1, yourTurnBanner * 2.2);
      const scale = 1 + Math.sin(yourTurnBanner * 12) * 0.05;
      ctx.save();
      ctx.globalAlpha = alpha;
      ctx.translate(W / 2, H / 2 - 20);
      ctx.scale(scale, scale);

      ctx.fillStyle = "rgba(15, 23, 42, 0.9)";
      ctx.strokeStyle = "#4ade80";
      ctx.lineWidth = 4;
      ctx.beginPath();
      ctx.roundRect(-122, -32, 244, 64, 16);
      ctx.fill();
      ctx.stroke();

      ctx.font = "900 32px Arial";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillStyle = "#facc15";
      ctx.fillText("SUA VEZ!", 0, 2);
      ctx.restore();
    }
  }

  function loop(now) {
    const dtSec = Math.min(0.05, Math.max(0.001, (now - lastFrameTime) / 1000));
    lastFrameTime = now;

    update(now, dtSec);
    draw();

    if (gameState === "playing") {
      animId = requestAnimationFrame(loop);
    }
  }

  startBtn.addEventListener("click", startGame);
  pauseBtn.addEventListener("click", pauseGame);
  resumeBtn.addEventListener("click", resumeGame);
  chooseOpponentBtn.addEventListener("click", returnToMenu);
  pauseRestartBtn.addEventListener("click", startGame);
  restartBtn.addEventListener("click", returnToMenu);
  updateHUD();
  draw();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=640, scrolling=False)
