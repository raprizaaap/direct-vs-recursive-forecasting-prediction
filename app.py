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
