mkdir -p /mnt/user-data/outputs/anweshasd5-stack/assets && cd /mnt/user-data/outputs/anweshasd5-stack
cat > assets/profile-neon.svg << 'EOF'
<svg width="860" height="420" viewBox="0 0 860 420" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Anweshaa Debta, AI/ML engineer, systems and open source">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="860" y2="420" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#050811"/>
      <stop offset="1" stop-color="#0A1224"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-40%" width="140%" height="180%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Card -->
  <rect width="860" height="420" rx="16" fill="url(#bg)"/>
  <rect x="2" y="2" width="856" height="416" rx="14" stroke="#1E90FF" stroke-opacity="0.45" stroke-width="2"/>

  <!-- Terminal bar -->
  <circle cx="34" cy="34" r="5" fill="#F87171" fill-opacity="0.8"/>
  <circle cx="54" cy="34" r="5" fill="#FBBF24" fill-opacity="0.8"/>
  <circle cx="74" cy="34" r="5" fill="#34D399" fill-opacity="0.8"/>
  <text x="100" y="39" fill="#60A5FA" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="14">anweshasd5-stack@github:~$</text>
  <circle cx="755" cy="34" r="4" fill="#34D399">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="768" y="39" fill="#60A5FA" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="12">SYS ONLINE</text>
  <line x1="24" y1="58" x2="836" y2="58" stroke="#1E90FF" stroke-opacity="0.2"/>

  <!-- Hero -->
  <text x="430" y="170" text-anchor="middle" fill="#FFFFFF" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="44" font-weight="bold" letter-spacing="3" filter="url(#glow)">ANWESHAA DEBTA</text>
  <text x="430" y="212" text-anchor="middle" fill="#93C5FD" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="16">&gt; ai/ml engineer · systems &amp; open source<tspan fill="#60A5FA">_</tspan></text>
  <text x="430" y="240" text-anchor="middle" fill="#64748B" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="14">student @ upGrad School of Technology, Pune</text>

  <!-- Stat tiles -->
  <g transform="translate(32, 292)">
    <rect width="186" height="82" rx="10" fill="#0B132B" stroke="#1E90FF" stroke-opacity="0.5"/>
    <text x="16" y="30" fill="#64748B" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="11">FOCUS</text>
    <text x="16" y="58" fill="#FFFFFF" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="16" font-weight="bold">AI Agents</text>
  </g>
  <g transform="translate(234, 292)">
    <rect width="186" height="82" rx="10" fill="#0B132B" stroke="#1E90FF" stroke-opacity="0.5"/>
    <text x="16" y="30" fill="#64748B" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="11">PUBLIC REPOS</text>
    <text x="16" y="58" fill="#FFFFFF" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="16" font-weight="bold">16</text>
  </g>
  <g transform="translate(436, 292)">
    <rect width="186" height="82" rx="10" fill="#0B132B" stroke="#1E90FF" stroke-opacity="0.5"/>
    <text x="16" y="30" fill="#64748B" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="11">CONTRIBUTIONS · 1Y</text>
    <text x="16" y="58" fill="#FFFFFF" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="16" font-weight="bold">46</text>
  </g>
  <g transform="translate(638, 292)">
    <rect width="190" height="82" rx="10" fill="#0B132B" stroke="#1E90FF" stroke-opacity="0.5"/>
    <text x="16" y="30" fill="#64748B" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="11">BUILDING</text>
    <text x="16" y="58" fill="#FFFFFF" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="16" font-weight="bold">bolASHAA</text>
  </g>
</svg>
EOF
cat > README.md << 'EOF'
<p align="center">
  <img src="./assets/profile-neon.svg" alt="Anweshaa Debta - GitHub terminal banner" width="100%" />
</p>

---

### `about.md`

I'm **Anweshaa Debta**, a Computer Science undergraduate at **upGrad School of Technology, Pune**. I build software at the intersection of **artificial intelligence, systems engineering, and real-world problem solving**, moving beyond model experimentation to engineer the systems, interfaces, and workflows that make AI genuinely useful.

- **Focus:** AI agents, multi-agent orchestration, security tooling, and offline-first systems
- **Approach:** Investigate the problem → build a working implementation → test assumptions → refine

---

### `stack.json`

```json
{
  "languages": ["Python", "C++", "JavaScript", "TypeScript", "Kotlin", "HTML"],
  "frameworks_and_tools": ["React", "FastAPI", "Streamlit", "Git", "GitHub"],
  "exploring": ["LLMs", "AI Agents", "Multi-Agent Systems", "Cybersecurity", "Robotics"]
}
```

---

### `projects/`

| Project | Focus | Status |
| :--- | :--- | :---: |
| **[bolASHAA](https://github.com/anweshasd5-stack/bolASHAA)** | Multilingual, voice-first, offline-first AI field companion for ASHA workers (Marathi, Hindi, Odia, English). | `● LIVE` |
| **[TokenSlim-X](https://github.com/anweshasd5-stack/TokenSlim-X)** | Local AI tool that fixes Python bugs using fewer tokens by reading only the files that matter. | `● LIVE` |
| **[PatchPilot AI](https://github.com/anweshasd5-stack/Patch-PIlot-AI-2)** | Local-first vulnerability detection and AI-assisted patch verification in Python. | `● ACTIVE` |
| **[Label-Lenss](https://github.com/anweshasd5-stack/Label-Lenss)** | Mobile-first Android application built with Kotlin. | `● LIVE` |

---

### `open-source.log`

Merged contributions will be listed here as they land.

| Repository | Contribution | PR |
| :--- | :--- | :---: |
| _coming soon_ | | |

---

### `$ ping anweshaa --connect`

<p align="center">
  <a href="https://github.com/anweshasd5-stack">
    <img src="https://img.shields.io/badge/GitHub-anweshasd5--stack-0B132B?style=for-the-badge&logo=github&logoColor=60A5FA&labelColor=050811" alt="GitHub"/>
  </a>
  <a href="https://www.linkedin.com/in/anweshaa-r-debta-69892142a">
    <img src="https://img.shields.io/badge/LinkedIn-Anweshaa_Debta-0B132B?style=for-the-badge&logo=linkedin&logoColor=60A5FA&labelColor=050811" alt="LinkedIn"/>
  </a>
  <a href="mailto:anwesha.sd5@gmail.com">
    <img src="https://img.shields.io/badge/Email-anwesha.sd5%40gmail.com-0B132B?style=for-the-badge&logo=gmail&logoColor=60A5FA&labelColor=050811" alt="Email"/>
  </a>
</p>

<p align="center">
  <sub><i>Build. Experiment. Contribute. Repeat.</i></sub>
</p>
EOF
python3 -c "import xml.dom.minidom as m; m.parse('assets/profile-neon.svg'); print('svg ok')"
