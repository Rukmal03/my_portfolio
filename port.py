import streamlit as st
import os


# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Rukmal Manoj | Portfolio",
    page_icon="₄:₂₀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------- GLOBAL STYLING -----------------
st.markdown("""
    <!-- Load FontAwesome Icon Library -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <style>
    /* Global Page Styling */
    html, body, [data-testid="stAppViewContainer"], .stApp {
        background-color: #d5d1d4 !important;
        color: #111111 !important;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        
        min-height: 100vh !important;
    }

    /* Main Container Padding */
    [data-testid="stMainBlockContainer"] {
        padding-top: 4.5rem !important;
        padding-bottom: 2rem !important;
        max-width: 1000px !important;
        margin: 0 auto !important;
    }

    /* Text Readability */
    p, span, label, h1, h2, h3, h4, h5, h6, div, a {
        opacity: 1 !important;
        color: #111111 !important;
    }

    /* Hide Sidebar Collapse Button */
    [data-testid="stSidebarCollapseButton"] { display: none !important; }

    /* NAVIGATION BAR CONTAINER */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] {
        display: flex !important;
        justify-content: center !important;
        gap: 12px !important;
        flex-wrap: wrap !important;
        margin-top: 0.5rem !important;
        margin-bottom: 0rem !important;
        padding-bottom: 10px !important;
    }

    /* Remove Default Streamlit Radio Indicators */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label > div:first-child,
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label svg,
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label input,
    [data-testid="stMainBlockContainer"] [role="radiogroup"] [data-aria-hidden="true"] {
        display: none !important;
        visibility: hidden !important;
        width: 0 !important;
        height: 0 !important;
    }

    /* BASE TAB ANIMATED STYLING */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label {
        position: relative !important;
        background-color: rgba(255, 255, 255, 0.75) !important;
        border: 1px solid rgba(150, 150, 150, 0.8) !important;
        border-radius: 12px !important;
        padding: 9px 20px !important;
        cursor: pointer !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;

        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05) !important;
        -webkit-tap-highlight-color: transparent !important;
        outline: none !important;
        user-select: none !important;
    }

    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label p {
        font-size: 0.9rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        transition: color 0.3s ease !important;
    }

    /* TAB HOVER ANIMATION */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label:hover {
        background-color: #ffffff !important;
        border-color: #333333 !important;
        transform: translateY(-4px) !important;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.12) !important;
    }

    /* TAB CLICK / PRESS ANIMATION */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label:active {
        transform: translateY(-1px) scale(0.97) !important;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08) !important;
        transition: transform 0.1s ease !important;
    }

    /* ACTIVE / SELECTED TAB ANIMATED STATE */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label[data-checked="true"],
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label[aria-checked="true"],
    [data-testid="stMainBlockContainer"] [role="radiogroup"] > label[aria-selected="true"] {
        background-color: #ffffff !important;
        border-color: #000000 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.15) !important;
    }

    /* REMOVE FOCUS OUTLINES */
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label:focus,
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label:focus-within,
    [data-testid="stMainBlockContainer"] [role="radiogroup"] label:focus-visible {
        outline: none !important;
    }

    .nav-divider {
        width: 100%;
        height: 1px;
        background-color: #888888;
        margin-top: 0.2rem;
        margin-bottom: 1.8rem;
    }

    /* EDITORIAL CONTENT STYLES */
    .editorial-title {
        text-align: center;
        font-size: 2rem;
        font-weight: 800 !important;
        margin-bottom: 1rem;
    }

    .editorial-bio {
        text-align: center;
        font-size: 1rem;
        line-height: 1.6;
        font-weight: 500 !important;
        max-width: 800px;
        margin: 0 auto 1.5rem auto;
    }

    .editorial-divider {
        width: 100px;
        height: 1px;
        background-color: #666666;
        margin: 0 auto 1.5rem auto;
    }

    .name-badge {
        background-color: #ffffff;
        color: #000000 !important;
        padding: 8px 20px;
        font-size: 0.9rem;
        font-weight: 800;
        letter-spacing: 2px;
        border: 1px solid #888888;
        text-transform: uppercase;
        margin-top: -15px;
        z-index: 10;
        box-shadow: 0 4px 10px rgba(0,0,0,0.08);
    }

    .social-icons-container {
        display: flex;
        justify-content: center;
        gap: 15px;
        margin-top: 18px;
    }

    .social-icon-link {
        color: #333333 !important;
        font-size: 1.2rem;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 36px;
        height: 36px;
        border-radius: 50%;
        background-color: rgba(255, 255, 255, 0.6);
        border: 1px solid rgba(150, 150, 150, 0.5);
        transition: all 0.3s ease;
        text-decoration: none !important;
    }

    .social-icon-link:hover {
        color: #ffffff !important;
        background-color: #111111 !important;
        transform: translateY(-2px);
    }

    /* ----------------- HOMIES SYMBOLS ANIMATION ----------------- */
    .homie-symbol {
        display: inline-block;
        font-size: 1.5rem;
        margin: 0 3px;
        animation: homieBounce 1.8s infinite ease-in-out;
        transition: all 0.3s ease;
    }

    .h1 { animation-delay: 0.0s; }
    .h2 { animation-delay: 0.2s; }
    .h3 { animation-delay: 0.4s; }
    .h4 { animation-delay: 0.6s; }

    @keyframes homieBounce {
        0%, 100% {
            transform: translateY(0px) rotate(0deg) scale(1);
        }
        30% {
            transform: translateY(-8px) rotate(-10deg) scale(1.2);
        }
        60% {
            transform: translateY(2px) rotate(10deg) scale(1.05);
        }
    }

    /* ----------------- PLAYSTATION SYMBOLS ANIMATION ----------------- */
    .ps-symbol {
        display: inline-block;
        font-weight: 900;
        font-size: 1.6rem;
        margin: 0 2px;
        animation: psWave 2s infinite ease-in-out;
        transition: all 0.3s ease;
    }

    /* Playstation Iconic Colors */
    .ps-triangle { color: #000000 !important; animation-delay: 0.0s; } /* Black */
    .ps-circle   { color: #000000 !important; animation-delay: 0.2s; } /* Black */
    .ps-cross    { color: #000000 !important; animation-delay: 0.4s; } /* Black */
    .ps-square   { color: #000000 !important; animation-delay: 0.6s; } /* Black */

    @keyframes psWave {
        0%, 100% {
            transform: translateY(0px) scale(1);
            filter: drop-shadow(0 0 0px transparent);
        }
        50% {
            transform: translateY(-6px) scale(1.2);
            filter: drop-shadow(0 4px 8px rgba(0,0,0,0.25));
        }
    }

    /* Mobile View Adjustments */
    @media (max-width: 600px) {
        [data-testid="stMainBlockContainer"] {
            padding-top: 3.5rem !important;
        }
        [data-testid="stMainBlockContainer"] [role="radiogroup"] > label {
            padding: 6px 12px !important;
        }
        [data-testid="stMainBlockContainer"] [role="radiogroup"] > label p {
            font-size: 0.8rem !important;
        }
        .ps-symbol, .homie-symbol {
            font-size: 1.3rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

# ----------------- TOP NAVIGATION BAR -----------------
page = st.radio(
    "Navigation",
    [" 🏠︎ Home", " 📽 What IF", " ☣︎ Game Plays", " ✉ Contact Details", "🗁 Others"],
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown('<div class="nav-divider"></div>', unsafe_allow_html=True)

# ----------------- PAGE ROUTING -----------------
if page.endswith("Home"):
    st.markdown('<div class="editorial-title">About Me</div>',
                unsafe_allow_html=True)

    st.markdown(
        """
        <div class="editorial-bio">
            Hi, I'm Rukmal Manoj.<br>
            Technology and an endless curiosity for the unknown are major parts of my life.
            As a BIS undergraduate at the University of Sri Jayewardenepura,
            my academic world revolves around software, data, and management.
            As an Agnostic who views any idea with an open mind, I love learning new things,
            finding calm through music, and seeking to understand the true nature of the universe.
            Ultimately, my hope is to lead a simple and peaceful life,
            while remaining eager to exchange new ideas and work together with others. &nbsp;&nbsp;✌︎︎ ₄:₂₀
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="editorial-divider"></div>',
                unsafe_allow_html=True)

    col_left, col_center, col_right = st.columns([1, 2, 1])
    with col_center:
        image_path = "rukmal.jpg"
        if os.path.exists(image_path):
            st.image(image_path, use_container_width=True)
        else:
            st.info("💡 Place `rukmal.jpg` in your project directory.")

        st.markdown(
            '<div style="display:flex; justify-content:center;"><div class="name-badge">Rukmal Manoj</div></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div class="social-icons-container">
                <a href="https://instagram.com" target="_blank" class="social-icon-link" title="Instagram"><i class="fab fa-instagram"></i></a>
                <a href="https://www.youtube.com/channel/UCzpd_QGX_KvvpwS0SewgtnA" target="_blank" class="social-icon-link" title="YouTube"><i class="fab fa-youtube"></i></a>
                <a href="https://www.linkedin.com/in/rukmal-manoj-1a47a7376" target="_blank" class="social-icon-link" title="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
                <a href="https://github.com/Rukmal03" target="_blank" class="social-icon-link" title="GitHub"><i class="fab fa-github"></i></a>
            </div>
            """,
            unsafe_allow_html=True
        )


elif page.endswith("What IF"):
    st.title("What IF")

    # Animated Homies Greeting
    st.markdown(
        """
        <div style="font-size: 1.15rem; font-weight: 600; margin-bottom: 1rem; display: flex; align-items: center; gap: 8px;">
            <span>Welcome Homies...</span>
            <span style="display: inline-flex; align-items: center;">
                <span class="homie-symbol h1">𐦂</span>
                <span class="homie-symbol h2">𖨆</span>
                <span class="homie-symbol h3">𐀪</span>
                <span class="homie-symbol h4">𖠋</span>
                <span class="homie-symbol h4">👽</span>
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Featured Projects ↻ ◁ || ▷ ↺ ⩇⩇:⩇⩇")
    st.info("Portfolio showcase pending.")

elif page.endswith("Game Plays"):
    # Animated Title with Playstation Icons
    st.markdown(
        """
        <h1 style="display: flex; align-items: center; gap: 15px; flex-wrap: wrap;">
            <span>Game Plays</span>
            <span style="display: inline-flex; align-items: center; gap: 4px;">
                <span class="ps-symbol ps-triangle">△</span>
                <span class="ps-symbol ps-circle">○</span>
                <span class="ps-symbol ps-cross">⛌</span>
                <span class="ps-symbol ps-square">□</span>
            </span>
        </h1>
        """,
        unsafe_allow_html=True
    )
    st.write("Game Plays By **@lbedo**.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Ghost Of Tsushima")
        st.video("https://youtu.be/xU6p9t3xV2A")
    with col2:
        st.subheader("Call of Duty: WWII")
        st.video("https://youtu.be/88r7el5zshc")

    st.write("---")
    st.subheader("")
    st.caption(
        "Press Space / Up / Tap to jump, Down to duck, and avoid the obstacles!")

    dino_game_html = """
        <div style="background: #f7f7f7; border: 1px solid #888888; border-radius: 12px; padding: 14px; font-family: 'Courier New', Courier, monospace; color: #202124; box-shadow: 0 8px 20px rgba(0,0,0,0.12);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; font-weight: 700; font-size: 0.9rem;">
                <span>HI <span id="hi-score">00000</span> &nbsp; <span id="cur-score">00000</span></span>
                <span id="game-status" style="font-size: 0.8rem; color: #535353;">SPACE / TAP = JUMP</span>
            </div>
    
            <canvas id="dino-canvas" width="760" height="200" style="width: 100%; height: 200px; display: block; background: #ffffff; border: 1px solid #b5b5b5; border-radius: 8px; touch-action: manipulation; cursor: pointer;"></canvas>
    
            <div style="display: flex; gap: 8px; margin-top: 10px; flex-wrap: wrap;">
                <button id="jump-btn" style="flex: 1; padding: 8px 12px; border-radius: 8px; border: 1px solid #202124; background: #202124; color: #ffffff; font-weight: 700; font-family: inherit; cursor: pointer;">
                    ▲ Jump
                </button>
                <button id="duck-btn" style="flex: 1; padding: 8px 12px; border-radius: 8px; border: 1px solid #535353; background: #ffffff; color: #202124; font-weight: 700; font-family: inherit; cursor: pointer;">
                    ▼ Duck
                </button>
                <button id="restart-btn" style="padding: 8px 14px; border-radius: 8px; border: 1px solid #535353; background: #e8eaed; color: #202124; font-weight: 700; font-family: inherit; cursor: pointer;">
                    ↻ Restart
                </button>
            </div>
        </div>
    
        <script>
            (function () {
                const canvas = document.getElementById("dino-canvas");
                const ctx = canvas.getContext("2d");
                const scoreEl = document.getElementById("cur-score");
                const hiEl = document.getElementById("hi-score");
                const statusEl = document.getElementById("game-status");
                const jumpBtn = document.getElementById("jump-btn");
                const duckBtn = document.getElementById("duck-btn");
                const restartBtn = document.getElementById("restart-btn");
    
                const groundY = 166;
                let hiScore = Number(localStorage.getItem("rukmal_dino_hi") || 0);
                let gameState = "ready"; // "ready" | "playing" | "gameover"
                let score = 0;
                let speed = 6.2;
                let animFrameId = null;
                let lastTime = 0;
                let obstacleTimer = 0;
                let legToggle = false;
                let legTimer = 0;
    
                const dino = {
                    x: 56,
                    y: groundY - 44,
                    w: 36,
                    h: 44,
                    vy: 0,
                    gravity: 2100,
                    jumpVel: -690,
                    grounded: true,
                    ducking: false
                };
    
                let obstacles = [];
                let clouds = [
                    { x: 180, y: 38, w: 46 },
                    { x: 460, y: 54, w: 54 },
                    { x: 690, y: 32, w: 42 }
                ];
    
                function formatScore(val) {
                    return String(Math.floor(val)).padStart(5, "0");
                }
    
                hiEl.textContent = formatScore(hiScore);
    
                function startRun() {
                    score = 0;
                    speed = 6.2;
                    obstacles = [];
                    obstacleTimer = 0.7;
                    dino.y = groundY - 44;
                    dino.h = 44;
                    dino.vy = 0;
                    dino.grounded = true;
                    dino.ducking = false;
                    gameState = "playing";
                    scoreEl.textContent = formatScore(0);
                    statusEl.textContent = "RUNNING — DODGE!";
                    lastTime = performance.now();
                    cancelAnimationFrame(animFrameId);
                    animFrameId = requestAnimationFrame(loop);
                }
    
                function triggerJump() {
                    if (gameState !== "playing") {
                        startRun();
                    }
                    if (dino.grounded) {
                        dino.ducking = false;
                        dino.h = 44;
                        dino.vy = dino.jumpVel;
                        dino.grounded = false;
                    }
                }
    
                function setDuck(isDucking) {
                    if (gameState !== "playing") return;
                    if (!dino.grounded && isDucking) {
                        // Fast-fall if pressed mid-air
                        dino.vy = Math.max(dino.vy, 520);
                    }
                    dino.ducking = isDucking && dino.grounded;
                    dino.h = dino.ducking ? 26 : 44;
                    dino.y = groundY - dino.h;
                }
    
                function spawnObstacle() {
                    const roll = Math.random();
                    if (score > 120 && roll > 0.72) {
                        // Low/mid flying hazard
                        const high = Math.random() > 0.5;
                        obstacles.push({
                            type: "bird",
                            x: canvas.width + 20,
                            y: high ? groundY - 68 : groundY - 42,
                            w: 38,
                            h: 24
                        });
                    } else {
                        // Cactus cluster
                        const count = score > 60 && Math.random() > 0.55 ? 2 : 1;
                        const singleW = 18;
                        const h = Math.random() > 0.5 ? 40 : 30;
                        obstacles.push({
                            type: "cactus",
                            x: canvas.width + 20,
                            y: groundY - h,
                            w: singleW * count + (count - 1) * 4,
                            h: h,
                            count: count
                        });
                    }
                }
    
                function rectsOverlap(a, b) {
                    const pad = 5;
                    return (
                        a.x + pad < b.x + b.w - pad &&
                        a.x + a.w - pad > b.x + pad &&
                        a.y + pad < b.y + b.h - pad &&
                        a.y + a.h - pad > b.y + pad
                    );
                }
    
                function update(dt) {
                    // Clouds always drift gently
                    clouds.forEach(c => {
                        c.x -= speed * 0.22 * dt * 60;
                        if (c.x + c.w < 0) {
                            c.x = canvas.width + 30;
                            c.y = 26 + Math.random() * 38;
                        }
                    });
    
                    if (gameState !== "playing") return;
    
                    speed = Math.min(13.5, speed + dt * 0.22);
                    score += dt * 11 * (speed / 6.2);
                    scoreEl.textContent = formatScore(score);
    
                    if (Math.floor(score) > hiScore) {
                        hiScore = Math.floor(score);
                        hiEl.textContent = formatScore(hiScore);
                        localStorage.setItem("rukmal_dino_hi", hiScore);
                    }
    
                    // Leg animation
                    legTimer += dt;
                    if (legTimer > 0.09) {
                        legTimer = 0;
                        legToggle = !legToggle;
                    }
    
                    // Vertical physics
                    if (!dino.grounded) {
                        dino.vy += dino.gravity * dt;
                        dino.y += dino.vy * dt;
                        if (dino.y >= groundY - dino.h) {
                            dino.y = groundY - dino.h;
                            dino.vy = 0;
                            dino.grounded = true;
                        }
                    } else {
                        dino.y = groundY - dino.h;
                    }
    
                    // Obstacles
                    obstacleTimer -= dt;
                    if (obstacleTimer <= 0) {
                        spawnObstacle();
                        const minGap = Math.max(0.75, 1.35 - (speed - 6.2) * 0.08);
                        obstacleTimer = minGap + Math.random() * 0.55;
                    }
    
                    for (let i = obstacles.length - 1; i >= 0; i--) {
                        const obs = obstacles[i];
                        obs.x -= speed * dt * 60;
    
                        const dinoBox = { x: dino.x, y: dino.y, w: dino.w, h: dino.h };
                        if (rectsOverlap(dinoBox, obs)) {
                            gameState = "gameover";
                            statusEl.textContent = "Iwariii !☹️ — PRESS SPACE OR RESTART";
                            break;
                        }
    
                        if (obs.x + obs.w < -30) {
                            obstacles.splice(i, 1);
                        }
                    }
                }
    
                function drawDino() {
                    ctx.fillStyle = "#535353";
                    const x = dino.x;
                    const y = dino.y;
    
                    if (dino.ducking) {
                        // Crouched runner
                        ctx.fillRect(x, y + 4, 34, 16);
                        ctx.fillRect(x + 28, y, 14, 12);
                        ctx.fillStyle = "#ffffff";
                        ctx.fillRect(x + 32, y + 3, 3, 3);
                        ctx.fillStyle = "#535353";
                        if (legToggle) {
                            ctx.fillRect(x + 6, y + 20, 5, 6);
                            ctx.fillRect(x + 20, y + 20, 5, 3);
                        } else {
                            ctx.fillRect(x + 6, y + 20, 5, 3);
                            ctx.fillRect(x + 20, y + 20, 5, 6);
                        }
                    } else {
                        // Upright dino
                        ctx.fillRect(x + 14, y, 18, 14); // head
                        ctx.fillRect(x + 6, y + 14, 20, 18); // torso
                        ctx.fillRect(x, y + 16, 6, 10); // tail
                        ctx.fillRect(x + 26, y + 18, 5, 4); // arm
    
                        // Eye
                        ctx.fillStyle = "#ffffff";
                        ctx.fillRect(x + 18, y + 3, 3, 3);
                        ctx.fillStyle = "#535353";
    
                        // Legs
                        if (!dino.grounded) {
                            ctx.fillRect(x + 9, y + 32, 5, 10);
                            ctx.fillRect(x + 18, y + 32, 5, 10);
                        } else if (legToggle) {
                            ctx.fillRect(x + 9, y + 32, 5, 12);
                            ctx.fillRect(x + 18, y + 32, 5, 5);
                        } else {
                            ctx.fillRect(x + 9, y + 32, 5, 5);
                            ctx.fillRect(x + 18, y + 32, 5, 12);
                        }
                    }
                }
    
                function drawObstacles() {
                    obstacles.forEach(obs => {
                        ctx.fillStyle = "#535353";
                        if (obs.type === "cactus") {
                            const count = obs.count || 1;
                            for (let c = 0; c < count; c++) {
                                const cx = obs.x + c * 22;
                                const cw = 18;
                                // Main stem
                                ctx.fillRect(cx + 6, obs.y, 6, obs.h);
                                // Left & right arms
                                ctx.fillRect(cx + 1, obs.y + Math.floor(obs.h * 0.35), 5, 4);
                                ctx.fillRect(cx + 1, obs.y + Math.floor(obs.h * 0.18), 3, Math.floor(obs.h * 0.22));
                                ctx.fillRect(cx + 12, obs.y + Math.floor(obs.h * 0.45), 5, 4);
                                ctx.fillRect(cx + 14, obs.y + Math.floor(obs.h * 0.25), 3, Math.floor(obs.h * 0.24));
                                ctx.fillRect(cx, obs.y + obs.h - 3, cw, 3);
                            }
                        } else {
                            // Winged hazard
                            ctx.fillRect(obs.x + 6, obs.y + 8, 24, 8);
                            ctx.fillRect(obs.x, obs.y + 10, 8, 5);
                            const wingY = legToggle ? obs.y + 1 : obs.y + 15;
                            ctx.fillRect(obs.x + 12, wingY, 10, 5);
                        }
                    });
                }
    
                function draw() {
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
                    // Clouds
                    ctx.fillStyle = "#d8d8d8";
                    clouds.forEach(c => {
                        ctx.fillRect(c.x, c.y, c.w, 8);
                        ctx.fillRect(c.x + 8, c.y - 5, c.w - 16, 5);
                    });
    
                    // Ground line
                    ctx.fillStyle = "#535353";
                    ctx.fillRect(0, groundY, canvas.width, 2);
    
                    drawDino();
                    drawObstacles();
    
                    if (gameState === "ready") {
                        ctx.fillStyle = "#535353";
                        ctx.font = "bold 15px 'Courier New', monospace";
                        ctx.textAlign = "center";
                        ctx.fillText("PRESS SPACE OR TAP TO START", canvas.width / 2, 85);
                    } else if (gameState === "gameover") {
                        ctx.fillStyle = "#202124";
                        ctx.font = "bold 18px 'Courier New', monospace";
                        ctx.textAlign = "center";
                        ctx.fillText("G A M E   O V E R", canvas.width / 2, 78);
                        ctx.font = "bold 13px 'Courier New', monospace";
                        ctx.fillStyle = "#535353";
                        ctx.fillText("Click Restart or Press Space to Play Again", canvas.width / 2, 102);
                    }
                }
    
                function loop(now) {
                    const dt = Math.min(0.05, (now - lastTime) / 1000);
                    lastTime = now;
                    update(dt);
                    draw();
                    if (gameState === "playing") {
                        animFrameId = requestAnimationFrame(loop);
                    }
                }
    
                window.addEventListener("keydown", (e) => {
                    if (e.code === "Space" || e.code === "ArrowUp") {
                        e.preventDefault();
                        triggerJump();
                    } else if (e.code === "ArrowDown") {
                        e.preventDefault();
                        setDuck(true);
                    }
                });
    
                window.addEventListener("keyup", (e) => {
                    if (e.code === "ArrowDown") {
                        setDuck(false);
                    }
                });
    
                canvas.addEventListener("pointerdown", () => {
                    triggerJump();
                });
    
                jumpBtn.addEventListener("click", triggerJump);
                duckBtn.addEventListener("pointerdown", () => setDuck(true));
                duckBtn.addEventListener("pointerup", () => setDuck(false));
                duckBtn.addEventListener("pointerleave", () => setDuck(false));
                restartBtn.addEventListener("click", startRun);
    
                draw();
            })();
        </script>
        """
    st.components.v1.html(dino_game_html, height=295, scrolling=False)


elif page.endswith("Contact Details"):
    st.title("Contact Details")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            "📧 **Email**\n\n[rukmalmanoj651@gmail.com](mailto:rukmalmanoj651@gmail.com)")
    with c2:
        st.markdown(
            "🔗 **LinkedIn**\n\n[Connect](https://www.linkedin.com/in/rukmal-manoj-1a47a7376)")
    with c3:
        st.markdown(
            "🐙 **GitHub**\n\n[Repositories](https://github.com/Rukmal03)")

    st.write("---")
    st.subheader("Send a Message")

    WEB3FORMS_ACCESS_KEY = "af82c152-73aa-42f8-8d53-53e162073c10"

    contact_form_html = f"""
    <div style="width: 100%; box-sizing: border-box;">
        <form action="https://api.web3forms.com/submit" method="POST" style="background-color: rgba(255,255,255,0.7); padding: 15px; border-radius: 8px; border: 1px solid #999999;">
            <input type="hidden" name="access_key" value="{WEB3FORMS_ACCESS_KEY}">

            <div style="margin-bottom: 12px;">
                <label style="font-weight: 600; font-size: 0.9rem; font-family: sans-serif; color: #111111;">Name</label><br>
                <input type="text" name="name" required style="width: 100%; padding: 8px; border: 1px solid #777777; background: #ffffff; color: #000000; border-radius: 4px; box-sizing: border-box;">
            </div>
            <div style="margin-bottom: 12px;">
                <label style="font-weight: 600; font-size: 0.9rem; font-family: sans-serif; color: #111111;">Email Address</label><br>
                <input type="email" name="email" required style="width: 100%; padding: 8px; border: 1px solid #777777; background: #ffffff; color: #000000; border-radius: 4px; box-sizing: border-box;">
            </div>
            <div style="margin-bottom: 15px;">
                <label style="font-weight: 600; font-size: 0.9rem; font-family: sans-serif; color: #111111;">Message</label><br>
                <textarea name="message" rows="4" required style="width: 100%; padding: 8px; border: 1px solid #777777; background: #ffffff; color: #000000; border-radius: 4px; resize: vertical; box-sizing: border-box;"></textarea>
            </div>

            <button type="submit" style="background-color: #111111; color: white; padding: 10px 20px; border: none; cursor: pointer; font-weight: bold; width: 100%; text-transform: uppercase; letter-spacing: 1px; border-radius: 4px;">
                Send Message
            </button>
        </form>
    </div>
    """
    st.components.v1.html(contact_form_html, height=380, scrolling=False)

elif page.endswith("Others"):
    st.title("Others")
    st.write("Download my CV below.")

    cv_path = "Rukmal_Manoj_CV.pdf"
    if os.path.exists(cv_path):
        with open(cv_path, "rb") as cv_file:
            st.download_button(
                label="📄 Download CV (PDF)",
                data=cv_file.read(),
                file_name="Rukmal_Manoj_CV.pdf",
                mime="application/pdf",
            )
    else:
        st.info(
            "💡 Place `Rukmal_Manoj_CV.pdf` in your project directory to enable the download button."
        )


st.markdown(
    """
    <div style="text-align: center; margin-top: 3rem; padding-top: 1rem; border-top: 1px solid #999999; font-size: 0.82rem; color: #333333;">
        © 2026 Rukmal Manoj. All Rights Reserved. | Unauthorized reproduction or distribution of this portfolio, code, or media is prohibited.
    </div>
    """,
    unsafe_allow_html=True,
)
