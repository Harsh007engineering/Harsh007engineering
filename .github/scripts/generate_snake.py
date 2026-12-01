#!/usr/bin/env python3
"""
Profile SVG Visual Generator.
Generates dark and light theme System Architecture Flow SVGs for the GitHub profile README.
"""

import os


def generate_stack_flow_svg(is_dark: bool = True) -> str:
    if is_dark:
        card_bg_1 = "#0d1117"
        card_bg_2 = "#111827"
        card_border = "#263042"
        node_bg = "#131b2b"
        node_border = "#283548"
        title_color = "#f1f5f9"
        muted_color = "#8b949e"
        header_color = "#94a3b8"
        track_color = "#283548"
        badge_bg = "#111c2d"
        badge_border = "#1e3a5f"
        badge_text = "#38bdf8"
        accent_1 = "#38bdf8"  # Cyan
        accent_2 = "#818cf8"  # Indigo
        accent_3 = "#34d399"  # Emerald
        live_dot = "#22c55e"
        top_glow = "#38bdf8"
    else:
        card_bg_1 = "#ffffff"
        card_bg_2 = "#f8fafc"
        card_border = "#e2e8f0"
        node_bg = "#ffffff"
        node_border = "#cbd5e1"
        title_color = "#0f172a"
        muted_color = "#475569"
        header_color = "#64748b"
        track_color = "#cbd5e1"
        badge_bg = "#eff6ff"
        badge_border = "#bfdbfe"
        badge_text = "#0284c7"
        accent_1 = "#0284c7"  # Deep Sky
        accent_2 = "#4f46e5"  # Deep Indigo
        accent_3 = "#059669"  # Deep Emerald
        live_dot = "#16a34a"
        top_glow = "#0284c7"

    return f'''<svg viewBox="0 0 840 112" width="840" height="112" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Full-Stack System Architecture Flow">
  <defs>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{card_bg_1}"/>
      <stop offset="100%" stop-color="{card_bg_2}"/>
    </linearGradient>
    <linearGradient id="topHairline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{top_glow}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{accent_1}" stop-opacity="0.7"/>
      <stop offset="70%" stop-color="{accent_2}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{accent_3}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="flow12" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent_1}"/>
      <stop offset="100%" stop-color="{accent_2}"/>
    </linearGradient>
    <linearGradient id="flow23" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent_2}"/>
      <stop offset="100%" stop-color="{accent_3}"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.4; transform: scale(0.82); }}
    }}
    @keyframes flowRight {{
      0% {{ transform: translate(0px, 0px); opacity: 0; }}
      15% {{ opacity: 1; }}
      85% {{ opacity: 1; }}
      100% {{ transform: translate(62px, 0px); opacity: 0; }}
    }}
    @keyframes flowLeft {{
      0% {{ transform: translate(62px, 0px); opacity: 0; }}
      15% {{ opacity: 0.9; }}
      85% {{ opacity: 0.9; }}
      100% {{ transform: translate(0px, 0px); opacity: 0; }}
    }}
    .live-ring {{ animation: pulseDot 2.2s ease-in-out infinite; }}
    .pkt-r1 {{ animation: flowRight 2.1s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
    .pkt-r2 {{ animation: flowRight 2.1s cubic-bezier(0.4, 0, 0.2, 1) infinite 1.05s; opacity: 0; }}
    .pkt-l1 {{ animation: flowLeft 2.1s cubic-bezier(0.4, 0, 0.2, 1) infinite 0.55s; opacity: 0; }}
  </style>

  <!-- Card Background -->
  <rect x="1" y="1" width="838" height="110" rx="12" fill="url(#cardGrad)" stroke="{card_border}" stroke-width="1"/>
  <rect x="40" y="1" width="760" height="1.5" fill="url(#topHairline)"/>

  <!-- Header Strip -->
  <g transform="translate(28, 18)">
    <circle cx="0" cy="0" r="5" fill="{live_dot}" opacity="0.22" class="live-ring"/>
    <circle cx="0" cy="0" r="2.8" fill="{live_dot}"/>
  </g>
  <text x="40" y="21" class="mono" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{header_color}">ARCHITECTURE PIPELINE // REQUEST &amp; STORAGE FLOW</text>

  <rect x="720" y="9" width="100" height="18" rx="9" fill="{badge_bg}" stroke="{badge_border}" stroke-width="1"/>
  <text x="770" y="21" text-anchor="middle" class="mono" font-size="9" font-weight="600" fill="{badge_text}">LIVE STACK</text>

  <!-- Node 1: Client & Edge UI -->
  <g>
    <rect x="20" y="34" width="220" height="64" rx="8" fill="{node_bg}" stroke="{node_border}" stroke-width="1"/>
    <rect x="36" y="34" width="188" height="2" rx="1" fill="{accent_1}"/>
    <text x="130" y="54" text-anchor="middle" class="sans" font-size="13" font-weight="700" fill="{title_color}">Client &amp; Edge UI</text>
    <text x="130" y="71" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{accent_1}">React 18 • Next.js • Tailwind</text>
    <text x="130" y="87" text-anchor="middle" class="sans" font-size="10" fill="{muted_color}">SSR, Motion &amp; Responsive UX</text>
  </g>

  <!-- Connector 1 -> 2 -->
  <g>
    <text x="275" y="56" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{muted_color}">HTTPS / JWT</text>
    <line x1="242" y1="64" x2="308" y2="64" stroke="url(#flow12)" stroke-width="1.5" opacity="0.45"/>
    <line x1="242" y1="73" x2="308" y2="73" stroke="{track_color}" stroke-width="1" stroke-dasharray="3 3"/>
    <g class="pkt-r1">
      <circle cx="244" cy="64" r="5" fill="{accent_1}" opacity="0.25"/>
      <circle cx="244" cy="64" r="2.4" fill="{accent_1}"/>
    </g>
    <g class="pkt-r2">
      <circle cx="244" cy="64" r="5" fill="{accent_2}" opacity="0.25"/>
      <circle cx="244" cy="64" r="2.4" fill="{accent_2}"/>
    </g>
    <g class="pkt-l1">
      <circle cx="244" cy="73" r="4" fill="{accent_2}" opacity="0.22"/>
      <circle cx="244" cy="73" r="2" fill="{accent_2}"/>
    </g>
  </g>

  <!-- Node 2: Serverless & AI Core -->
  <g>
    <rect x="310" y="34" width="220" height="64" rx="8" fill="{node_bg}" stroke="{node_border}" stroke-width="1"/>
    <rect x="326" y="34" width="188" height="2" rx="1" fill="{accent_2}"/>
    <text x="420" y="54" text-anchor="middle" class="sans" font-size="13" font-weight="700" fill="{title_color}">Serverless &amp; AI Core</text>
    <text x="420" y="71" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{accent_2}">Node.js • Express • FastAPI</text>
    <text x="420" y="87" text-anchor="middle" class="sans" font-size="10" fill="{muted_color}">REST APIs, ANN &amp; Telemetry</text>
  </g>

  <!-- Connector 2 -> 3 -->
  <g>
    <text x="565" y="56" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{muted_color}">S3 / QUERY</text>
    <line x1="532" y1="64" x2="598" y2="64" stroke="url(#flow23)" stroke-width="1.5" opacity="0.45"/>
    <line x1="532" y1="73" x2="598" y2="73" stroke="{track_color}" stroke-width="1" stroke-dasharray="3 3"/>
    <g class="pkt-r1">
      <circle cx="534" cy="64" r="5" fill="{accent_2}" opacity="0.25"/>
      <circle cx="534" cy="64" r="2.4" fill="{accent_2}"/>
    </g>
    <g class="pkt-r2">
      <circle cx="534" cy="64" r="5" fill="{accent_3}" opacity="0.25"/>
      <circle cx="534" cy="64" r="2.4" fill="{accent_3}"/>
    </g>
    <g class="pkt-l1">
      <circle cx="534" cy="73" r="4" fill="{accent_3}" opacity="0.22"/>
      <circle cx="534" cy="73" r="2" fill="{accent_3}"/>
    </g>
  </g>

  <!-- Node 3: Data & Cloud Storage -->
  <g>
    <rect x="600" y="34" width="220" height="64" rx="8" fill="{node_bg}" stroke="{node_border}" stroke-width="1"/>
    <rect x="616" y="34" width="188" height="2" rx="1" fill="{accent_3}"/>
    <text x="710" y="54" text-anchor="middle" class="sans" font-size="13" font-weight="700" fill="{title_color}">Data &amp; Cloud Storage</text>
    <text x="710" y="71" text-anchor="middle" class="mono" font-size="10" font-weight="600" fill="{accent_3}">MongoDB • SQLite • R2 / AWS</text>
    <text x="710" y="87" text-anchor="middle" class="sans" font-size="10" fill="{muted_color}">0-Egress Media &amp; Virtual FS</text>
  </g>
</svg>
'''


def main():
    for out_dir in ("assets", "dist"):
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "stack-flow-dark.svg"), "w", encoding="utf-8") as f:
            f.write(generate_stack_flow_svg(is_dark=True))
        with open(os.path.join(out_dir, "stack-flow-light.svg"), "w", encoding="utf-8") as f:
            f.write(generate_stack_flow_svg(is_dark=False))
    print("Generated stack-flow-dark.svg and stack-flow-light.svg in assets/ and dist/.")


if __name__ == "__main__":
    main()
