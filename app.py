import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Litho - Build With Light",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hilangkan padding, header, dan scrollbar ganda bawaan Streamlit agar tampil full-screen
st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"] {
            margin: 0 !important;
            padding: 0 !important;
            background: #120f0b !important;
            overflow: hidden !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"],
        div[data-testid="stToolbar"],
        div[data-testid="stDecoration"],
        footer {
            display: none !important;
        }
        iframe {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            z-index: 9999 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Litho - Build With Light</title>

  <script type="importmap">
    {
      "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/",
        "gsap": "https://cdn.jsdelivr.net/npm/gsap@3.13.0/+esm",
        "gsap/ScrollTrigger": "https://cdn.jsdelivr.net/npm/gsap@3.13.0/ScrollTrigger/+esm",
        "gsap/ScrollSmoother": "https://cdn.jsdelivr.net/npm/gsap@3.13.0/ScrollSmoother/+esm",
        "gsap/SplitText": "https://cdn.jsdelivr.net/npm/gsap@3.13.0/SplitText/+esm"
      }
    }
  </script>

  <style>
    @font-face {
      font-family: "Oswald Variable";
      src: url("https://cdn.jsdelivr.net/fontsource/fonts/oswald:vf@latest/latin-wght-normal.woff2") format("woff2-variations");
      font-weight: 200 700;
      font-display: swap;
    }

    @font-face {
      font-family: "Montserrat Variable";
      src: url("https://cdn.jsdelivr.net/fontsource/fonts/montserrat:vf@latest/latin-wght-normal.woff2") format("woff2-variations");
      font-weight: 100 900;
      font-display: swap;
    }

    :root {
      --bg: #120f0b;
      --head: #0c0a07;
      --text: #f4ece2;
      --muted: #b9a993;
      --body: #d9ccb9;
      --sand: #d9b892;
      --terracotta: #c47a52;
      --fit: 100px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      border: 0 solid;
    }

    ul {
      list-style: none;
    }

    a {
      color: inherit;
      text-decoration: none;
      cursor: none;
    }

    body {
      background: var(--bg);
      color: var(--text);
      font-family: "Montserrat Variable", sans-serif;
      line-height: 1.5;
      cursor: none;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }

    @media (max-width: 1023px) {
      body, a {
        cursor: auto;
      }
    }

    canvas {
      position: fixed;
      top: 0;
      left: 0;
      z-index: -1;
      pointer-events: none;
    }

    /* Container */
    .container {
      width: 100%;
      margin-left: auto;
      margin-right: auto;
      padding-left: 1rem;
      padding-right: 1rem;
    }
    @media (min-width: 640px) { .container { max-width: 640px; } }
    @media (min-width: 768px) { .container { max-width: 768px; } }
    @media (min-width: 1024px) { .container { max-width: 1024px; } }
    @media (min-width: 1280px) { .container { max-width: 1280px; } }
    @media (min-width: 1536px) { .container { max-width: 1536px; } }

    /* Typography Utilities */
    .text-outline {
      color: transparent;
      -webkit-text-stroke: 1px var(--text);
    }
    @media (min-width: 1024px) {
      .text-outline {
        -webkit-text-stroke: 2px var(--text);
      }
    }

    .title {
      font-family: "Oswald Variable", sans-serif;
      font-weight: 600;
      line-height: 1em;
      color: var(--text);
      margin-bottom: 1rem;
      font-size: 50px;
      text-transform: uppercase;
    }
    @media (min-width: 768px) { .title { font-size: 84px; } }
    @media (min-width: 1280px) { .title { font-size: 104px; } }

    .subtitle {
      font-family: "Montserrat Variable", sans-serif;
      font-weight: 200;
      font-size: 1.25rem;
      line-height: 1.3;
      color: var(--body);
    }
    @media (min-width: 1024px) {
      .subtitle {
        font-size: 1.5rem;
      }
    }
    .subtitle strong {
      font-weight: 600;
      color: var(--text);
    }

    /* Header */
    #main-header {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: 40;
      background: var(--head);
      padding: 0.75rem 0;
      opacity: 0;
    }

    #main-header nav {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 0 1rem;
      width: 100%;
    }

    .logo {
      font-family: "Montserrat Variable", sans-serif;
      font-weight: 900;
      font-size: 22px;
      letter-spacing: 0.14em;
      line-height: 1;
      display: inline-flex;
      align-items: center;
      min-height: 28px;
      gap: 0.08em;
      color: var(--text);
    }

    .logo i {
      display: inline-block;
      width: 0.82em;
      height: 0.82em;
      border-radius: 50%;
      background: var(--text);
    }

    .nav-list {
      display: flex;
      gap: 2rem;
      align-items: center;
      font-size: 18px;
      font-weight: 400;
    }

    .nav-list > li > a {
      display: inline-flex;
      align-items: center;
      min-height: 28px;
      transition: opacity 0.2s ease;
    }
    .nav-list > li > a:hover {
      opacity: 0.75;
    }

    .has-dropdown {
      position: relative;
    }

    .burger {
      width: 40px;
      height: 40px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: none;
    }
    @media (max-width: 1023px) {
      .burger { cursor: pointer; }
    }

    .dropdown {
      position: absolute;
      top: 100%;
      right: 0;
      width: max-content;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      padding-top: 1.5rem;
      opacity: 0;
      visibility: hidden;
    }

    .dropdown li {
      transition: padding-right 0.15s cubic-bezier(0.4, 0, 0.2, 1);
    }

    .dropdown li:not(.close):hover {
      padding-right: 1rem;
    }

    .dropdown li a {
      display: block;
      padding: 1rem 0;
      font-size: 18px;
    }

    .dropdown li.close {
      display: none;
    }

    @media (max-width: 1023px) {
      .dropdown {
        position: fixed;
        top: 100%;
        left: 0;
        right: 0;
        width: 100%;
        height: 100vh;
        padding-right: 1rem;
        background: rgba(12, 10, 7, 0);
      }
      .dropdown li.close {
        display: block;
        margin-top: 2.5rem;
        text-decoration: underline;
        cursor: pointer;
        padding: 0.5rem 0;
      }
    }

    /* Loader */
    #loader {
      position: fixed;
      inset: 0;
      z-index: 30;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: "Montserrat Variable", sans-serif;
      font-weight: 200;
      font-size: 20px;
      letter-spacing: 4px;
      color: var(--text);
      background: var(--bg);
      pointer-events: none;
    }

    #loader h3 {
      font-weight: 200;
      font-size: 20px;
      margin-right: 0.5rem;
    }

    /* Custom Cursor */
    #cursor {
      position: fixed;
      top: -40px;
      left: -40px;
      width: 16px;
      aspect-ratio: 1;
      border-radius: 50%;
      background: #ffffff;
      z-index: 100;
      pointer-events: none;
      transform: translate(-50%, -50%);
      mix-blend-mode: difference;
      display: none;
    }
    @media (min-width: 1024px) {
      #cursor {
        display: block;
      }
    }

    /* Main Content Wrapper */
    #content {
      opacity: 0;
    }

    /* Section 1: Hero */
    section#home {
      min-height: 100vh;
      display: flex;
      align-items: flex-end;
      padding: 5rem 0 4rem;
    }
    @media (min-width: 1024px) {
      section#home {
        padding: 0 0 9vh;
        margin-bottom: 50vh;
      }
    }

    section#home .container {
      max-width: none;
      padding: 0 1rem;
    }

    #main-title {
      font-family: "Oswald Variable", sans-serif;
      font-weight: 700;
      white-space: nowrap;
      line-height: 0.9;
      margin-bottom: 0.12em;
      letter-spacing: 0.005em;
      font-size: var(--fit);
      opacity: 0;
      text-transform: uppercase;
    }

    #main-description {
      max-width: 560px;
      font-size: 1.25rem;
      line-height: 1.35;
      opacity: 0;
    }
    @media (min-width: 1024px) {
      #main-description {
        font-size: 1.5rem;
      }
    }
    @media (min-width: 1920px) {
      #main-description {
        font-size: 2rem;
        max-width: 760px;
      }
    }

    /* Section 2: Craft */
    section#craft {
      min-height: 100vh;
      padding: 6rem 0;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    @media (min-width: 1024px) {
      section#craft {
        padding: 7rem 0;
        margin-bottom: 50vh;
      }
    }

    .ov {
      overflow: hidden;
      width: 100%;
    }

    .strip {
      display: flex;
      white-space: nowrap;
      width: max-content;
    }

    .marquee {
      font-family: "Oswald Variable", sans-serif;
      font-weight: 600;
      line-height: 1.05;
      font-size: 60px;
      margin-bottom: 16rem;
      text-transform: uppercase;
    }
    @media (min-width: 768px) {
      .marquee {
        font-size: 100px;
      }
    }
    @media (min-width: 1280px) {
      .marquee {
        font-size: 140px;
        margin-bottom: 22rem;
      }
    }

    .marquee span {
      margin-right: 2rem;
      display: inline-block;
    }
    @media (min-width: 768px) {
      .marquee span { margin-right: 2.5rem; }
    }
    @media (min-width: 1280px) {
      .marquee span { margin-right: 5rem; }
    }

    .cols {
      display: grid;
      grid-template-columns: 1fr;
      gap: 2.5rem;
    }
    @media (min-width: 768px) {
      .cols {
        grid-template-columns: repeat(2, 1fr);
        gap: 3rem 5rem;
      }
    }
    @media (min-width: 1024px) {
      .cols {
        grid-template-columns: repeat(4, 1fr);
      }
    }

    .cols h3 {
      font-family: "Oswald Variable", sans-serif;
      font-weight: 600;
      font-size: 2rem;
      line-height: 1.2;
      border-bottom: 1px solid var(--text);
      padding-bottom: 0.9rem;
      margin-bottom: 1rem;
      color: var(--text);
    }

    .cols li {
      position: relative;
      z-index: 10;
      padding: 0.3rem 0;
      font-size: 1.05rem;
      font-weight: 400;
      color: var(--muted);
    }

    .cols li::before {
      content: "";
      position: absolute;
      left: -0.5rem;
      right: -0.5rem;
      bottom: 0.3rem;
      top: 100%;
      background: #ffffff;
      transition: all 0.7s cubic-bezier(0, 0, 0.2, 1);
      z-index: -1;
    }

    .cols li:hover::before {
      top: 0;
    }

    .cols li > div {
      position: relative;
      mix-blend-mode: difference;
      color: var(--text);
    }

    /* Section 3: Guild */
    section#guild {
      min-height: 100vh;
      padding: 5rem 0;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    @media (min-width: 1024px) {
      section#guild {
        padding: 10rem 0;
      }
    }

    .guild-copy {
      max-width: 460px;
      margin: 0 auto;
      text-align: center;
      line-height: 1.2;
    }

    .guild-copy .subtitle {
      font-size: 1.15rem;
      line-height: 1.3;
    }

    /* Name Marquees */
    .strip-row {
      font-family: "Oswald Variable", sans-serif;
      font-weight: 600;
      line-height: 1em;
      font-size: 48px;
      margin-top: 2.25rem;
      text-transform: uppercase;
    }
    @media (min-width: 1024px) {
      .strip-row { font-size: 80px; }
    }
    @media (min-width: 1536px) {
      .strip-row { font-size: 92px; }
    }

    .strip-row.first {
      margin-top: 4rem;
    }
    @media (min-width: 1024px) {
      .strip-row.first { margin-top: 6rem; }
    }

    .member {
      display: inline-flex;
      align-items: flex-start;
      margin-right: 2rem;
    }
    @media (min-width: 768px) {
      .member { margin-right: 2.5rem; }
    }
    @media (min-width: 1024px) {
      .member { margin-right: 3rem; }
    }

    .member::after {
      content: "";
      display: block;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--text);
      margin: 0.5em 0 0 2rem;
      flex: none;
    }
    @media (min-width: 768px) {
      .member::after { margin-left: 2.5rem; }
    }
    @media (min-width: 1024px) {
      .member::after { margin-left: 3rem; }
    }

    .who {
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .role {
      font-family: "Montserrat Variable", sans-serif;
      font-weight: 400;
      font-size: 0.95rem;
      margin-top: 0.6rem;
      color: var(--muted);
      text-transform: none;
      line-height: 1.2;
    }
    @media (min-width: 1024px) {
      .role { font-size: 1rem; }
    }

    a.in {
      font-family: "Montserrat Variable", sans-serif;
      font-weight: 700;
      font-size: 0.95rem;
      color: var(--text);
      padding: 0.25rem 0.4rem;
      min-height: 24px;
      text-transform: lowercase;
      line-height: 1;
      margin-top: 0.25rem;
      transition: opacity 0.2s ease;
    }
    @media (min-width: 1024px) {
      a.in { font-size: 1rem; }
    }
    a.in:hover {
      opacity: 0.7;
    }

    #end {
      height: 30vh;
    }
  </style>
</head>
<body>

  <!-- Fixed Header -->
  <header id="main-header">
    <nav>
      <a href="#home" data-cursor="400" class="logo" aria-label="Litho home">LITH<i></i></a>
      <ul class="nav-list">
        <li><a href="#guild" data-cursor="100">Let's talk</a></li>
        <li><a href="#home" data-cursor="100">En</a></li>
        <li class="has-dropdown">
          <span class="burger" data-cursor="100" aria-label="Menu">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
              <path d="M3 6h18M3 12h18M3 18h18" />
            </svg>
          </span>
          <ul class="dropdown">
            <li><a href="#home">Home</a></li>
            <li><a href="#craft">Craft</a></li>
            <li><a href="#guild">Guild</a></li>
            <li class="close"><span>close</span></li>
          </ul>
        </li>
      </ul>
    </nav>
  </header>

  <!-- Loader -->
  <div id="loader">
    <h3>LITHO</h3><span id="counter">0</span><span>%</span>
  </div>

  <!-- Custom Difference Cursor -->
  <div id="cursor"></div>

  <!-- Smooth Scroll Wrapper -->
  <div id="smooth-wrapper">
    <div id="smooth-content">
      <main id="content">

        <!-- Section 1: Hero -->
        <section id="home">
          <div class="container">
            <h1 id="main-title" class="title">BUILD <span class="text-outline">WITH</span> LIGHT</h1>
            <p id="main-description" class="subtitle">
              We shape <strong>spatial stories</strong> where architecture meets <strong>digital craft</strong>, helping studios sell buildings <strong>before they exist.</strong>
            </p>
          </div>
        </section>

        <!-- Section 2: Craft -->
        <section id="craft">
          <div class="ov">
            <h3 class="marquee strip" data-duration="30">
              <span class="text-outline">Our craft</span><span>Our craft</span>
            </h3>
          </div>

          <div class="container">
            <div class="cols">
              <div class="words-splitted" data-amount="1">
                <h3>Concept</h3>
                <ul>
                  <li><div>Strategy & Positioning</div></li>
                  <li><div>Spatial Storytelling</div></li>
                  <li><div>Creative Direction</div></li>
                </ul>
              </div>

              <div class="words-splitted" data-amount="1">
                <h3>Visuals</h3>
                <ul>
                  <li><div>3D Visualisation</div></li>
                  <li><div>Archviz Rendering</div></li>
                  <li><div>Post Production</div></li>
                </ul>
              </div>

              <div class="words-splitted" data-amount="1">
                <h3>Interactive</h3>
                <ul>
                  <li><div>WebGL Experiences</div></li>
                  <li><div>Real-time 3D</div></li>
                  <li><div>Experiential UI</div></li>
                </ul>
              </div>

              <div class="words-splitted" data-amount="1">
                <h3>Film</h3>
                <ul>
                  <li><div>Cinematic Renders</div></li>
                  <li><div>Motion Design</div></li>
                  <li><div>Brand Films</div></li>
                </ul>
              </div>
            </div>
          </div>
        </section>

        <!-- Section 3: Guild -->
        <section id="guild">
          <div class="container">
            <div class="guild-copy words-splitted" data-amount="3">
              <h2 class="title">OUR<br><span class="text-outline">MAKERS</span><br>GUILD</h2>
              <p class="subtitle">
                A multidisciplinary team of <strong>designers</strong>, <strong>artists</strong> and <strong>engineers</strong>, united by a shared passion for turning ideas into immersive spatial experiences.
              </p>
            </div>
          </div>
        </section>

        <!-- Name Marquees -->
        <div class="ov">
          <h3 class="strip-row strip first" data-duration="32">
            <span class="member"><span class="who"><span class="name">Aurelio</span><span class="role">3D Artist</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Dina</span><span class="role">Architect</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name">Hugo</span><span class="role">Developer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Selma</span><span class="role">Creative Director</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
          </h3>

          <h3 class="strip-row strip" data-duration="35" data-direction="reverse">
            <span class="member"><span class="who"><span class="name">Piero</span><span class="role">CG Supervisor</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Vera</span><span class="role">Motion Designer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name">Anselm</span><span class="role">Technical Artist</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Lia</span><span class="role">Product Designer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
          </h3>

          <h3 class="strip-row strip" data-duration="30">
            <span class="member"><span class="who"><span class="name">Ottavio</span><span class="role">Lighting Artist</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Mara</span><span class="role">Interior Designer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name">Ezio</span><span class="role">WebGL Developer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
            <span class="member"><span class="who"><span class="name text-outline">Nives</span><span class="role">Film Producer</span><a href="#guild" class="in" data-cursor="60">in</a></span></span>
          </h3>
        </div>

        <div id="end"></div>

      </main>
    </div>
  </div>

  <script type="module">
    import * as THREE from "three";
    import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
    import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
    import { ShaderPass } from "three/addons/postprocessing/ShaderPass.js";
    import gsap from "gsap";
    import { ScrollTrigger } from "gsap/ScrollTrigger";
    import { ScrollSmoother } from "gsap/ScrollSmoother";
    import { SplitText } from "gsap/SplitText";

    gsap.registerPlugin(ScrollTrigger, ScrollSmoother, SplitText);

    const isMobile = () => window.innerWidth <= 768;
    const isDesktop = () => window.innerWidth >= 1024;
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    // =========================================================
    // 1. FIT TITLE UTILITY
    // =========================================================
    function fitTitle() {
      const h1 = document.getElementById("main-title");
      const container = h1.parentElement;
      const styles = getComputedStyle(container);
      const availW = container.clientWidth - parseFloat(styles.paddingLeft) - parseFloat(styles.paddingRight);

      h1.style.display = "inline-block";
      h1.style.setProperty("--fit", "100px");
      const measuredW = h1.getBoundingClientRect().width || 1;
      h1.style.display = "block";

      const fitSize = Math.min((100 * availW) / measuredW, window.innerHeight * 0.26);
      h1.style.setProperty("--fit", `${fitSize}px`);
    }

    window.addEventListener("resize", fitTitle);

    // =========================================================
    // 2. PROCEDURAL HIGH-DETAIL ARCHITECTURAL POINT GENERATORS
    // =========================================================
    function generatePavilionPositions(count) {
      const pts = new Float32Array(count * 3);
      const cosY = Math.cos(0.48), sinY = Math.sin(0.48);
      const cosX = Math.cos(0.24), sinX = Math.sin(0.24);

      function project(x, y, z) {
        const x1 = x * cosY - z * sinY;
        const z1 = x * sinY + z * cosY;
        const y2 = y * cosX - z1 * sinX;
        const z2 = y * sinX + z1 * cosX;
        return [x1, y2, z2];
      }

      for (let i = 0; i < count; i++) {
        let lx = 0, ly = 0, lz = 0;
        const r = Math.random();

        if (r < 0.36) {
          const w = 10.2, d = 5.4, h = 0.36;
          const yBase = 1.65;
          const edgeBias = Math.random();
          if (edgeBias < 0.72) {
            const side = Math.floor(Math.random() * 4);
            const t = (Math.random() - 0.5);
            const yOff = (Math.random() - 0.5) * h;
            if (side === 0) { lx = t * w; lz = d * 0.5; ly = yBase + yOff; }
            else if (side === 1) { lx = t * w; lz = -d * 0.5; ly = yBase + yOff; }
            else if (side === 2) { lx = w * 0.5; lz = t * d; ly = yBase + yOff; }
            else { lx = -w * 0.5; lz = t * d; ly = yBase + yOff; }
          } else {
            lx = (Math.random() - 0.5) * w;
            lz = (Math.random() - 0.5) * d;
            ly = yBase + (Math.random() < 0.5 ? h * 0.5 : -h * 0.5);
          }
        } else if (r < 0.72) {
          const colX = [-3.6, -1.2, 1.2, 3.6][Math.floor(Math.random() * 4)];
          const colZ = [-1.7, 1.7][Math.floor(Math.random() * 2)];
          const cSize = 0.24;
          const y = -1.35 + Math.random() * 2.85;
          const face = Math.floor(Math.random() * 4);
          const u = (Math.random() - 0.5) * cSize;
          if (face === 0) { lx = colX + u; lz = colZ + cSize * 0.5; }
          else if (face === 1) { lx = colX + u; lz = colZ - cSize * 0.5; }
          else if (face === 2) { lx = colX + cSize * 0.5; lz = colZ + u; }
          else { lx = colX - cSize * 0.5; lz = colZ + u; }
          ly = y;
        } else {
          const step = Math.random() < 0.52 ? 0 : 1;
          const w = step === 0 ? 9.4 : 10.6;
          const d = step === 0 ? 4.8 : 5.6;
          const yBase = step === 0 ? -1.48 : -1.78;
          const h = 0.26;
          if (Math.random() < 0.75) {
            const side = Math.floor(Math.random() * 4);
            const t = (Math.random() - 0.5);
            const yOff = (Math.random() - 0.5) * h;
            if (side === 0) { lx = t * w; lz = d * 0.5; ly = yBase + yOff; }
            else if (side === 1) { lx = t * w; lz = -d * 0.5; ly = yBase + yOff; }
            else if (side === 2) { lx = w * 0.5; lz = t * d; ly = yBase + yOff; }
            else { lx = -w * 0.5; lz = t * d; ly = yBase + yOff; }
          } else {
            lx = (Math.random() - 0.5) * w;
            lz = (Math.random() - 0.5) * d;
            ly = yBase + h * 0.5;
          }
        }

        const [px, py, pz] = project(lx, ly, lz);
        pts[i * 3] = px * 1.12 + (Math.random() - 0.5) * 0.04;
        pts[i * 3 + 1] = py * 1.12 + (Math.random() - 0.5) * 0.04;
        pts[i * 3 + 2] = pz * 0.22 + (Math.random() - 0.5) * 0.14;
      }
      return pts;
    }

    function generateDomePositions(count) {
      const pts = new Float32Array(count * 3);
      const R = 5.8;
      const numRibs = 20;
      const tiltX = 0.34;
      const cosX = Math.cos(tiltX), sinX = Math.sin(tiltX);

      for (let i = 0; i < count; i++) {
        let lx = 0, ly = 0, lz = 0;
        const sel = Math.random();

        if (sel < 0.14) {
          const theta = Math.random() * Math.PI * 2;
          const phi = 0.24 + (Math.random() - 0.5) * 0.05;
          const rad = R * Math.sin(phi);
          lx = rad * Math.cos(theta);
          lz = rad * Math.sin(theta);
          ly = R * Math.cos(phi) - 1.9;
        } else if (sel < 0.30) {
          const theta = Math.random() * Math.PI * 2;
          const ringLayer = Math.random();
          const rad = R * (0.98 + ringLayer * 0.05);
          lx = rad * Math.cos(theta);
          lz = rad * Math.sin(theta);
          ly = -1.9 - ringLayer * 0.35 + (Math.random() - 0.5) * 0.06;
        } else {
          const ribIdx = Math.floor(Math.random() * numRibs);
          const baseTheta = (ribIdx / numRibs) * Math.PI * 2;
          const phi = 0.24 + Math.random() * (Math.PI * 0.5 - 0.24);
          const ribHalfWidth = 0.038;
          const edgeOffset = (Math.random() < 0.7 ? (Math.random() < 0.5 ? -1 : 1) : (Math.random() * 2 - 1)) * ribHalfWidth;
          const theta = baseTheta + edgeOffset / Math.max(0.25, Math.sin(phi));
          const rad = R + (Math.random() < 0.5 ? 0.08 : -0.05);
          lx = rad * Math.sin(phi) * Math.cos(theta);
          lz = rad * Math.sin(phi) * Math.sin(theta);
          ly = rad * Math.cos(phi) - 1.9;
        }

        const py = ly * cosX - lz * sinX;
        const pz = ly * sinX + lz * cosX;

        pts[i * 3] = lx + (Math.random() - 0.5) * 0.035;
        pts[i * 3 + 1] = py + (Math.random() - 0.5) * 0.035;
        pts[i * 3 + 2] = pz * 0.25 + (Math.random() - 0.5) * 0.14;
      }
      return pts;
    }

    function generateColumnPositions(count) {
      const pts = new Float32Array(count * 3);
      const numFlutes = 20;

      for (let i = 0; i < count; i++) {
        let lx = 0, ly = 0, lz = 0;
        const r = Math.random();

        if (r < 0.24) {
          const sub = Math.random();
          if (sub < 0.25) {
            const w = 2.75, h = 0.28;
            ly = 4.95 + (Math.random() - 0.5) * h;
            if (Math.random() < 0.75) {
              const s = Math.floor(Math.random() * 4);
              const t = (Math.random() - 0.5) * w;
              if (s === 0) { lx = t; lz = w * 0.5; }
              else if (s === 1) { lx = t; lz = -w * 0.5; }
              else if (s === 2) { lx = w * 0.5; lz = t; }
              else { lx = -w * 0.5; lz = t; }
            } else {
              lx = (Math.random() - 0.5) * w;
              lz = (Math.random() - 0.5) * w;
            }
          } else if (sub < 0.80) {
            const side = Math.random() < 0.5 ? -1 : 1;
            const turns = Math.random() * Math.PI * 4.5;
            const spiralR = 0.62 * (1 - turns / (Math.PI * 5.2));
            lx = side * 1.18 + Math.cos(turns) * spiralR;
            ly = 4.35 + Math.sin(turns) * spiralR;
            lz = (Math.random() < 0.5 ? 0.55 : -0.55) + (Math.random() - 0.5) * 0.16;
          } else {
            const theta = Math.random() * Math.PI * 2;
            const rad = 0.95 + Math.random() * 0.25;
            lx = rad * Math.cos(theta);
            lz = rad * Math.sin(theta);
            ly = 3.85 + (Math.random() - 0.5) * 0.35;
          }
        } else if (r < 0.82) {
          const t = Math.random();
          ly = -3.85 + t * 7.55;
          const entasis = 0.88 - 0.13 * Math.pow(t, 1.35) + 0.025 * Math.sin(t * Math.PI);
          const fluteIdx = Math.floor(Math.random() * numFlutes);
          const fluteCenter = (fluteIdx / numFlutes) * Math.PI * 2;
          const ridgeOffset = (Math.random() < 0.68 ? (Math.random() < 0.5 ? -1 : 1) : (Math.random() * 2 - 1)) * (Math.PI / numFlutes);
          const theta = fluteCenter + ridgeOffset;
          const groove = Math.cos((theta - fluteCenter) * numFlutes * 0.5);
          const rad = entasis - 0.045 * Math.max(0, groove);
          lx = rad * Math.cos(theta);
          lz = rad * Math.sin(theta);
        } else {
          const sub = Math.random();
          if (sub < 0.55) {
            const isUpper = Math.random() < 0.48;
            const theta = Math.random() * Math.PI * 2;
            const baseR = isUpper ? 1.04 : 1.24;
            const tubeR = isUpper ? 0.14 : 0.18;
            const phi = Math.random() * Math.PI * 2;
            const rad = baseR + tubeR * Math.cos(phi);
            lx = rad * Math.cos(theta);
            lz = rad * Math.sin(theta);
            ly = (isUpper ? -4.05 : -4.48) + tubeR * Math.sin(phi);
          } else {
            const w = 2.75, h = 0.52;
            ly = -4.98 + (Math.random() - 0.5) * h;
            if (Math.random() < 0.78) {
              const s = Math.floor(Math.random() * 4);
              const t = (Math.random() - 0.5) * w;
              if (s === 0) { lx = t; lz = w * 0.5; }
              else if (s === 1) { lx = t; lz = -w * 0.5; }
              else if (s === 2) { lx = w * 0.5; lz = t; }
              else { lx = -w * 0.5; lz = t; }
            } else {
              lx = (Math.random() - 0.5) * w;
              lz = (Math.random() - 0.5) * w;
            }
          }
        }

        pts[i * 3] = lx + (Math.random() - 0.5) * 0.03;
        pts[i * 3 + 1] = ly + (Math.random() - 0.5) * 0.03;
        pts[i * 3 + 2] = lz * 0.35 + (Math.random() - 0.5) * 0.12;
      }
      return pts;
    }

    // =========================================================
    // 3. WEBGL SCENE, SHADERS & POST-PROCESSING
    // =========================================================
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const renderer = new THREE.WebGLRenderer({ antialias: (window.devicePixelRatio || 1) < 2 });
    renderer.setPixelRatio(dpr);
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setClearColor(0x120f0b, 1);
    document.body.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 200);
    camera.position.set(0, 0, prefersReducedMotion ? 12 : 60);

    const sharedUniforms = {
      uOpacity: { value: isMobile() ? 0.5 : 1.0 },
      uProgress: { value: 0.0 },
      uIntro: { value: prefersReducedMotion ? 1.0 : 0.0 },
      uTime: { value: 0.0 },
      uCursor: { value: new THREE.Vector2(-10, -10) },
      uColorA: { value: new THREE.Color("#d9b892") },
      uColorD: { value: new THREE.Color("#c47a52") }
    };

    const vertexShader = /* glsl */ `
      attribute vec3 position2;
      attribute vec3 position3;
      attribute float opacity;
      attribute float scale;

      uniform float uOpacity;
      uniform float uProgress;
      uniform float uIntro;
      uniform float uTime;
      uniform vec2 uCursor;

      varying float vOpacity;
      varying float vScale;
      varying vec3 vPos;
      varying vec3 vColor;
      varying float vVawe;

      void main() {
        float progress = uProgress * 1.999;
        float f = fract(progress);

        vec3 posA = mix(position, position2, step(1.0, progress));
        vec3 posB = mix(position2, position3, step(1.0, progress));
        vec3 mixed = mix(posA, posB, smoothstep(0.01, 0.99, f));

        float vawe = sin(smoothstep(0.1, 0.95, f) * 3.14159265);
        vawe = vawe * vawe * vawe;

        vec3 pos = mixed * (1.0 + vawe * 5.0);
        vec4 world = modelMatrix * vec4(pos, 1.0);
        world.xyz += normalize(normal) * vawe * 6.0 * scale;

        float sf = scale * 2.0 - 1.0;
        float off = scale * 10.0;
        float intensity = (0.05 + vawe * 0.2) * sf;
        world.x += sin(uTime * scale + off) * intensity;
        world.y += cos(uTime * scale + off) * intensity;

        vec2 diff = world.xy - uCursor;
        float near = 1.0 - smoothstep(0.0, 4.0, length(diff));
        world.xyz += normalize(vec3(diff, 1.0)) * near * (0.5 + vawe);

        vec4 mvPosition = viewMatrix * world;
        gl_Position = projectionMatrix * mvPosition;

        float size = clamp(6.0 * scale, 2.0, 6.0);
        gl_PointSize = 1.45 * (size + (sin(uTime * 5.0 + off) * 0.5 + 0.5) * 1.9 * sf - 1.5 * vawe * sf) + near * 12.0;

        vOpacity = opacity;
        vScale = scale;
        vPos = world.xyz;
        vColor = color;
        vVawe = vawe;
      }
    `;

    const fragmentShader = /* glsl */ `
      uniform float uOpacity;
      uniform float uIntro;
      uniform float uTime;
      uniform vec3 uColorA;
      uniform vec3 uColorD;

      varying float vOpacity;
      varying float vScale;
      varying vec3 vPos;
      varying vec3 vColor;
      varying float vVawe;

      vec4 permute(vec4 x) { return mod(((x * 34.0) + 1.0) * x, 289.0); }

      float noise3D(vec3 p) {
        vec3 a = floor(p);
        vec3 d = p - a;
        d = d * d * (3.0 - 2.0 * d);

        vec4 b = a.xxyy + vec4(0.0, 1.0, 0.0, 1.0);
        vec4 k1 = permute(b.xyxy);
        vec4 k2 = permute(k1.xyxy + b.zzww);

        vec4 c = k2 + a.zzzz;
        vec4 k3 = permute(c);
        vec4 k4 = permute(c + 1.0);

        vec4 o1 = fract(k3 * (1.0 / 41.0));
        vec4 o2 = fract(k4 * (1.0 / 41.0));

        vec4 o3 = o2 * d.z + o1 * (1.0 - d.z);
        vec2 o4 = o3.yw * d.x + o3.xz * (1.0 - d.x);

        return o4.y * d.y + o4.x * (1.0 - d.y);
      }

      void main() {
        float dist = distance(gl_PointCoord, vec2(0.5));
        float strength = smoothstep(0.7, 0.8, 1.0 - 2.0 * dist);
        if (strength <= 0.001) discard;

        float pct = noise3D((vPos + uTime * 0.5) * 0.5) * 2.0 - 0.5;
        vec3 color = mix(uColorD, uColorA, pct);

        vec3 rgb = strength * color;
        float a = vScale * vOpacity * uIntro;
        a *= (1.0 - smoothstep(1.0, -3.0, vPos.z) * 0.8) * (1.0 - vVawe * 0.3);
        a *= uOpacity;

        gl_FragColor = vec4(rgb, a);
      }
    `;

    const particleCount = isMobile() ? 25000 : 60000;
    const paletteHex = ["#d9b892", "#c47a52", "#e8cfae", "#a86848", "#f4ece2", "#c99a6e"];
    const paletteColors = paletteHex.map((h) => new THREE.Color(h));

    const geometry = new THREE.BufferGeometry();
    const normals = new Float32Array(particleCount * 3);
    const opacities = new Float32Array(particleCount);
    const colors = new Float32Array(particleCount * 3);
    const scales = new Float32Array(particleCount);

    for (let i = 0; i < particleCount; i++) {
      const u = Math.random() * 2 - 1;
      const theta = Math.random() * Math.PI * 2;
      const sq = Math.sqrt(1 - u * u);
      normals[i * 3] = sq * Math.cos(theta);
      normals[i * 3 + 1] = sq * Math.sin(theta);
      normals[i * 3 + 2] = u;

      opacities[i] = 1.0;
      scales[i] = Math.random();

      const c = paletteColors[i % paletteColors.length];
      colors[i * 3] = c.r;
      colors[i * 3 + 1] = c.g;
      colors[i * 3 + 2] = c.b;
    }

    geometry.setAttribute("normal", new THREE.BufferAttribute(normals, 3));
    geometry.setAttribute("opacity", new THREE.BufferAttribute(opacities, 1));
    geometry.setAttribute("color", new THREE.BufferAttribute(colors, 3));
    geometry.setAttribute("scale", new THREE.BufferAttribute(scales, 1));

    const cloudMaterial = new THREE.ShaderMaterial({
      uniforms: sharedUniforms,
      vertexShader,
      fragmentShader,
      vertexColors: true,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
      depthTest: true,
      transparent: true
    });

    const cloud = new THREE.Points(geometry, cloudMaterial);
    const initialStop = isMobile() ? [0, 2.45 * 0.5, 0] : [0, 2.45, 0];
    cloud.position.set(...initialStop);
    scene.add(cloud);

    // Background Dust (700 points)
    const dustCount = 700;
    const dustGeo = new THREE.BufferGeometry();
    const dustPos = new Float32Array(dustCount * 3);
    const dustNorm = new Float32Array(dustCount * 3);
    const dustOp = new Float32Array(dustCount);
    const dustCol = new Float32Array(dustCount * 3);
    const dustScale = new Float32Array(dustCount);

    for (let i = 0; i < dustCount; i++) {
      dustPos[i * 3] = (Math.random() - 0.5) * 20;
      dustPos[i * 3 + 1] = (Math.random() - 0.5) * 20;
      dustPos[i * 3 + 2] = (Math.random() - 0.5) * 20;

      const u = Math.random() * 2 - 1;
      const theta = Math.random() * Math.PI * 2;
      const sq = Math.sqrt(1 - u * u);
      dustNorm[i * 3] = sq * Math.cos(theta);
      dustNorm[i * 3 + 1] = sq * Math.sin(theta);
      dustNorm[i * 3 + 2] = u;

      dustOp[i] = 1.0;
      dustScale[i] = Math.random() * 2.0;

      const c = paletteColors[i % paletteColors.length];
      dustCol[i * 3] = c.r;
      dustCol[i * 3 + 1] = c.g;
      dustCol[i * 3 + 2] = c.b;
    }

    dustGeo.setAttribute("position", new THREE.BufferAttribute(dustPos, 3));
    dustGeo.setAttribute("position2", new THREE.BufferAttribute(dustPos, 3));
    dustGeo.setAttribute("position3", new THREE.BufferAttribute(dustPos, 3));
    dustGeo.setAttribute("normal", new THREE.BufferAttribute(dustNorm, 3));
    dustGeo.setAttribute("opacity", new THREE.BufferAttribute(dustOp, 1));
    dustGeo.setAttribute("color", new THREE.BufferAttribute(dustCol, 3));
    dustGeo.setAttribute("scale", new THREE.BufferAttribute(dustScale, 1));

    const dustUniforms = {
      ...sharedUniforms,
      uProgress: { value: 0.0 }
    };

    const dustMaterial = new THREE.ShaderMaterial({
      uniforms: dustUniforms,
      vertexShader,
      fragmentShader,
      vertexColors: true,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
      depthTest: true,
      transparent: true
    });

    const dust = new THREE.Points(dustGeo, dustMaterial);
    scene.add(dust);

    // Invisible Raycast Plane at z = 1
    const rayPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(200, 200),
      new THREE.MeshBasicMaterial({ visible: false })
    );
    rayPlane.position.z = 1;
    scene.add(rayPlane);

    // Desktop Cursor Glow Sprite
    let glowSprite = null;
    if (!isMobile()) {
      const c2d = document.createElement("canvas");
      c2d.width = 256;
      c2d.height = 256;
      const ctx = c2d.getContext("2d");
      const grad = ctx.createRadialGradient(128, 128, 0, 128, 128, 128);
      grad.addColorStop(0, "rgba(255,255,255,1)");
      grad.addColorStop(1, "rgba(255,255,255,0)");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, 256, 256);

      const tex = new THREE.CanvasTexture(c2d);
      const spriteMat = new THREE.SpriteMaterial({
        map: tex,
        transparent: true,
        opacity: 0.15,
        blending: THREE.AdditiveBlending,
        depthWrite: false
      });
      glowSprite = new THREE.Sprite(spriteMat);
      glowSprite.position.set(0, 0, 1);
      scene.add(glowSprite);
    }

    // Post-Processing Grain Shader
    function getGrainSize() {
      const w = window.innerWidth;
      if (w < 540) return 40;
      if (w < 768) return 80;
      if (w < 1020) return 120;
      if (w < 1400) return 200;
      return 300;
    }

    const grainShader = {
      uniforms: {
        tDiffuse: { value: null },
        uResolution: { value: new THREE.Vector2(window.innerWidth * dpr, window.innerHeight * dpr) },
        uSize: { value: getGrainSize() },
        uDpr: { value: dpr },
        uIntro: sharedUniforms.uIntro,
        uTime: sharedUniforms.uTime,
        uBg: { value: new THREE.Color("#120f0b") }
      },
      vertexShader: /* glsl */ `
        varying vec2 vUv;
        void main() {
          vUv = uv;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
        }
      `,
      fragmentShader: /* glsl */ `
        uniform sampler2D tDiffuse;
        uniform vec2 uResolution;
        uniform float uSize;
        uniform float uDpr;
        uniform float uIntro;
        uniform float uTime;
        uniform vec3 uBg;
        varying vec2 vUv;

        float random(vec2 st) {
          return fract(sin(dot(st.xy, vec2(12.9898, 78.233))) * 43758.5453123);
        }

        void main() {
          vec4 texel = texture2D(tDiffuse, vUv);
          vec3 sceneColor = texel.rgb;

          vec2 st = gl_FragCoord.xy / uResolution;
          float aspect = uResolution.y / uResolution.x;
          st.y *= aspect;

          vec2 ipos = floor(st * uSize);
          float d = length(ipos + 0.5 - st * uSize);
          float dotVal = (1.0 - smoothstep(0.1, 0.3, d)) / (uDpr * uDpr);
          dotVal *= random(ipos + floor(uTime * 12.0) * 0.13);

          vec2 center = vec2(0.5, 0.5 * aspect);
          float vignette = max(0.0, 1.0 - length(center - st) * 1.15);

          float tcp = max(sceneColor.r, sceneColor.g);
          vec3 darkGrain = uBg + dotVal * 0.15 * vignette * uIntro;
          vec3 outColor = mix(uBg + sceneColor, darkGrain, 1.0 - smoothstep(0.0, 0.2, tcp));

          gl_FragColor = vec4(outColor, 1.0);
        }
      `
    };

    const composer = new EffectComposer(renderer);
    composer.addPass(new RenderPass(scene, camera));
    const grainPass = new ShaderPass(grainShader);
    composer.addPass(grainPass);

    // =========================================================
    // 4. POINTER & INTERACTION STATE
    // =========================================================
    const mouseNDC = new THREE.Vector2(-0.85, -0.45);
    const raycaster = new THREE.Raycaster();
    const cursorEl = document.getElementById("cursor");
    let targetCursorW = 16;
    let currentCursorW = 16;
    let targetGlowScale = 1;
    let currentGlowScale = 1;

    window.addEventListener("mousemove", (e) => {
      mouseNDC.x = (2 * e.clientX) / window.innerWidth - 1;
      mouseNDC.y = -(2 * e.clientY) / window.innerHeight + 1;
      if (cursorEl) {
        cursorEl.style.left = `${e.clientX}px`;
        cursorEl.style.top = `${e.clientY}px`;
      }
    });

    function bindCursorTargets() {
      document.querySelectorAll("[data-cursor]").forEach((el) => {
        el.addEventListener("mouseenter", () => {
          targetCursorW = parseFloat(el.getAttribute("data-cursor")) || 16;
          targetGlowScale = 0;
        });
        el.addEventListener("mouseleave", () => {
          targetCursorW = 16;
          targetGlowScale = 1;
        });
      });
    }

    // =========================================================
    // 5. MARQUEES & DROPDOWN MENU
    // =========================================================
    const marqueeTweens = [];

    function setupMarquees() {
      document.querySelectorAll(".strip").forEach((strip) => {
        const original = strip.innerHTML;
        strip.innerHTML = original + original + original + original;

        const duration = parseFloat(strip.dataset.duration) || 30;
        const isReverse = strip.dataset.direction === "reverse";

        const tween = gsap.to(strip, {
          keyframes: { xPercent: isReverse ? [-25, 0] : [0, -25] },
          duration,
          repeat: -1,
          ease: "none",
          paused: prefersReducedMotion
        });

        marqueeTweens.push(tween);

        if (!prefersReducedMotion) {
          strip.addEventListener("mouseenter", () => {
            gsap.to(tween, { timeScale: 0.15, duration: 0.5, ease: "power3.out" });
          });
          strip.addEventListener("mouseleave", () => {
            gsap.to(tween, { timeScale: 1, duration: 0.5, ease: "power3.out" });
          });
        }
      });
    }

    function setupMenu() {
      const hasDropdown = document.querySelector(".has-dropdown");
      const burger = document.querySelector(".burger");
      const dropdown = document.querySelector(".dropdown");
      const items = dropdown.querySelectorAll("li");
      const closeBtn = dropdown.querySelector(".close");

      const menuTl = gsap.timeline({
        paused: true,
        onStart: () => {
          gsap.set(dropdown, { autoAlpha: 1 });
        },
        onReverseComplete: () => {
          gsap.set(dropdown, { autoAlpha: 0 });
        }
      });

      if (!isDesktop()) {
        menuTl.to(dropdown, {
          backgroundColor: "rgba(12,10,7,0.92)",
          duration: 0.3
        }, 0);
      }

      menuTl.from(items, {
        duration: 0.5,
        ease: "back",
        autoAlpha: 0,
        y: -50,
        stagger: { amount: 0.2 }
      }, 0);

      let isOpen = false;

      if (isDesktop()) {
        hasDropdown.addEventListener("mouseenter", () => {
          menuTl.play();
        });
        hasDropdown.addEventListener("mouseleave", () => {
          menuTl.reverse();
        });
      } else {
        burger.addEventListener("click", () => {
          isOpen = !isOpen;
          isOpen ? menuTl.play() : menuTl.reverse();
        });
        if (closeBtn) {
          closeBtn.addEventListener("click", () => {
            isOpen = false;
            menuTl.reverse();
          });
        }
      }

      dropdown.querySelectorAll("a").forEach((link) => {
        link.addEventListener("click", () => {
          isOpen = false;
          menuTl.reverse();
        });
      });
    }

    // =========================================================
    // 6. SCROLL SMOOTHER, MORPH, OBJECT PATH & TEXT REVEALS
    // =========================================================
    let smoother = null;

    function setupScrollAndReveals() {
      const mobile = isMobile();
      const sectionH = window.innerHeight * (mobile ? 1.3 : 1.5);
      const scaleFactor = mobile ? 0.5 : 1.0;

      if (!prefersReducedMotion) {
        smoother = ScrollSmoother.create({
          wrapper: "#smooth-wrapper",
          content: "#smooth-content",
          smooth: 1.5,
          speed: 1,
          smoothTouch: 0.2,
          effects: true
        });
        smoother.scrollTo(0, false);
      }

      gsap.to(sharedUniforms.uProgress, {
        value: 1,
        ease: "linear",
        scrollTrigger: {
          trigger: "#content",
          scrub: prefersReducedMotion ? false : 1,
          start: "top top",
          end: `+=${sectionH * 2}`
        }
      });

      const pathTl = gsap.timeline({
        scrollTrigger: {
          trigger: "#content",
          scrub: prefersReducedMotion ? false : 1,
          start: "top top",
          end: `+=${sectionH * 2 * (7 / 6)}`
        }
      });

      pathTl
        .to(cloud.position, {
          x: 0 * scaleFactor,
          y: -1.1 * scaleFactor,
          z: 0,
          duration: 1,
          ease: prefersReducedMotion ? "none" : "power3.inOut"
        })
        .to(cloud.position, {
          x: 5.3 * scaleFactor,
          y: -0.4 * scaleFactor,
          z: 0,
          duration: 1,
          ease: prefersReducedMotion ? "none" : "power3.inOut"
        });

      gsap.to(dust.rotation, {
        x: Math.PI * 2,
        y: Math.PI * 2,
        ease: "none",
        scrollTrigger: {
          trigger: "body",
          start: "top top",
          end: "bottom bottom",
          scrub: prefersReducedMotion ? false : 1
        }
      });

      document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
        anchor.addEventListener("click", (e) => {
          const hash = anchor.getAttribute("href");
          if (hash && hash.length > 1) {
            const target = document.querySelector(hash);
            if (target) {
              e.preventDefault();
              if (smoother) {
                smoother.scrollTo(target, true);
              } else {
                target.scrollIntoView({ behavior: "smooth" });
              }
            }
          }
        });
      });

      document.querySelectorAll(".words-splitted").forEach((block) => {
        const amount = parseFloat(block.dataset.amount) || 1;
        const split = new SplitText(block, { type: "words,chars" });

        split.words.forEach((w) => {
          w.style.overflow = "hidden";
          w.style.display = "inline-block";
          w.style.verticalAlign = "top";
        });
        split.chars.forEach((c) => {
          c.style.display = "inline-block";
        });

        if (!prefersReducedMotion) {
          gsap.set(split.chars, { autoAlpha: 0, y: 100 });
          gsap.to(split.chars, {
            y: 0,
            rotate: 0,
            autoAlpha: 1,
            stagger: { amount: amount / 2 },
            ease: "power3.out",
            scrollTrigger: {
              trigger: block,
              start: mobile ? "top 60%" : "top 90%",
              once: true
            }
          });
        }
      });
    }

    // =========================================================
    // 7. LOADER & CHOREOGRAPHED INTRO
    // =========================================================
    function playIntro() {
      const loaderEl = document.getElementById("loader");
      const contentEl = document.getElementById("content");
      const headerEl = document.getElementById("main-header");
      const titleEl = document.getElementById("main-title");
      const descEl = document.getElementById("main-description");

      if (prefersReducedMotion) {
        loaderEl.style.display = "none";
        gsap.set([contentEl, headerEl, titleEl, descEl], { autoAlpha: 1, opacity: 1 });
        sharedUniforms.uIntro.value = 1;
        camera.position.z = 12;
        return;
      }

      const loaderSplit = new SplitText(loaderEl, { type: "chars" });
      loaderSplit.chars.forEach((c) => (c.style.display = "inline-block"));

      const titleSplit = new SplitText(titleEl, { type: "lines,words" });
      titleSplit.lines.forEach((l) => (l.style.overflow = "hidden"));
      titleSplit.words.forEach((w) => (w.style.display = "inline-block"));

      const descSplit = new SplitText(descEl, { type: "chars" });
      descSplit.chars.forEach((c) => (c.style.display = "inline-block"));

      const introTl = gsap.timeline();

      introTl.to(loaderSplit.chars, {
        y: 200,
        autoAlpha: 0,
        duration: 0.8,
        ease: "back.in",
        stagger: { amount: 0.5 },
        onComplete: () => {
          loaderEl.style.display = "none";
        }
      }, 0);

      introTl.to(contentEl, {
        autoAlpha: 1,
        duration: 0.5
      }, 0.5);

      introTl.to(camera.position, {
        z: 12,
        duration: 3,
        ease: "power4.out"
      }, 0.5);

      introTl.to(sharedUniforms.uIntro, {
        value: 1,
        duration: 3,
        ease: "power4.out"
      }, 1.3);

      introTl.fromTo(titleSplit.words,
        { y: 200, rotate: 15 },
        {
          y: 0,
          rotate: 0,
          duration: 1,
          stagger: 0.1,
          ease: "power4.out",
          onStart: () => {
            titleEl.style.opacity = "1";
          }
        },
        1.75
      );

      gsap.set(descEl, { opacity: 1 });
      introTl.fromTo(descSplit.chars,
        { y: 50, rotate: 15, opacity: 0 },
        {
          y: 0,
          rotate: 0,
          opacity: 1,
          duration: 0.5,
          stagger: { amount: 0.5 },
          ease: "power4.out"
        },
        2.0
      );

      introTl.fromTo(headerEl,
        { opacity: 0, y: -50 },
        {
          opacity: 1,
          y: 0,
          duration: 1,
          ease: "power4.out"
        },
        2.0
      );
    }

    // =========================================================
    // 8. ASYNC INITIALIZATION & LOADING SEQUENCE
    // =========================================================
    async function init() {
      await document.fonts.ready;
      fitTitle();

      const stepProgress = (val) =>
        new Promise((resolve) => {
          gsap.to("#counter", {
            duration: 0.55,
            innerText: val,
            snap: { innerText: 1 },
            ease: "power2.out",
            onComplete: resolve
          });
        });

      await stepProgress(25);

      const pos1 = generatePavilionPositions(particleCount);
      for (let n = particleCount - 1; n >= 1; n--) {
        const idx = Math.floor(Math.random() * n);
        for (let k = 0; k < 3; k++) {
          const tmp = pos1[n * 3 + k];
          pos1[n * 3 + k] = pos1[idx * 3 + k];
          pos1[idx * 3 + k] = tmp;
        }
      }
      geometry.setAttribute("position", new THREE.BufferAttribute(pos1, 3));
      await stepProgress(50);

      const pos2 = generateDomePositions(particleCount);
      geometry.setAttribute("position2", new THREE.BufferAttribute(pos2, 3));
      await stepProgress(75);

      const pos3 = generateColumnPositions(particleCount);
      geometry.setAttribute("position3", new THREE.BufferAttribute(pos3, 3));
      await stepProgress(100);

      setupMarquees();
      setupMenu();
      setupScrollAndReveals();
      bindCursorTargets();
      playIntro();

      setTimeout(() => {
        const headerEl = document.getElementById("main-header");
        const contentEl = document.getElementById("content");
        const titleEl = document.getElementById("main-title");
        const descEl = document.getElementById("main-description");
        if (getComputedStyle(contentEl).opacity === "0") {
          gsap.set([headerEl, contentEl, titleEl, descEl], { autoAlpha: 1, opacity: 1 });
        }
      }, 9000);
    }

    init();

    // =========================================================
    // 9. RESIZE & ANIMATION LOOP
    // =========================================================
    window.addEventListener("resize", () => {
      const w = window.innerWidth;
      const h = window.innerHeight;
      const newDpr = Math.min(window.devicePixelRatio || 1, 2);

      camera.aspect = w / h;
      camera.updateProjectionMatrix();

      renderer.setPixelRatio(newDpr);
      renderer.setSize(w, h);
      composer.setSize(w, h);

      grainPass.uniforms.uResolution.value.set(w * newDpr, h * newDpr);
      grainPass.uniforms.uSize.value = getGrainSize();
      grainPass.uniforms.uDpr.value = newDpr;
      sharedUniforms.uOpacity.value = isMobile() ? 0.5 : 1.0;
    });

    const clock = new THREE.Clock();

    function animate() {
      requestAnimationFrame(animate);

      const dt = Math.min(clock.getDelta(), 0.1);
      const elapsed = clock.elapsedTime;
      sharedUniforms.uTime.value = elapsed;

      const aspect = window.innerWidth / window.innerHeight;
      const fitScale = Math.min(1, aspect / 1.25, window.innerHeight / 720);
      cloud.scale.setScalar(fitScale);

      cloud.rotation.y = Math.sin(elapsed * 0.5) * 0.15;
      cloud.rotation.z = Math.sin(-elapsed * 0.5) * 0.15;

      const targetCamX = mouseNDC.x * 4;
      const targetCamY = mouseNDC.y * 4;
      camera.position.x += (targetCamX - camera.position.x) * Math.min(1, dt * 4);
      camera.position.y += (targetCamY - camera.position.y) * Math.min(1, dt * 4);
      camera.lookAt(0, 0, 0);

      composer.render();

      raycaster.setFromCamera(mouseNDC, camera);
      const hits = raycaster.intersectObject(rayPlane);
      if (hits.length > 0) {
        const pt = hits[0].point;
        sharedUniforms.uCursor.value.x += (pt.x - sharedUniforms.uCursor.value.x) * Math.min(1, dt * 4);
        sharedUniforms.uCursor.value.y += (pt.y - sharedUniforms.uCursor.value.y) * Math.min(1, dt * 4);

        if (glowSprite) {
          glowSprite.position.x += (pt.x - glowSprite.position.x) * Math.min(1, dt * 6);
          glowSprite.position.y += (pt.y - glowSprite.position.y) * Math.min(1, dt * 6);
          currentGlowScale += (targetGlowScale - currentGlowScale) * Math.min(1, dt * 10);
          glowSprite.scale.setScalar(currentGlowScale * 3.5);
        }
      }

      if (cursorEl) {
        currentCursorW += (targetCursorW - currentCursorW) * Math.min(1, dt * 10);
        cursorEl.style.width = `${currentCursorW}px`;
      }
    }

    animate();
  </script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=True)
