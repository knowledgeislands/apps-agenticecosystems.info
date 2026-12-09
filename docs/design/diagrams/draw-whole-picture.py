"""Redraw both whole-picture SVG themes."""

from pathlib import Path
from string import Template


THEMES = {
    "light": {
        "bg": "#f8f7f4",
        "surface": "#ffffff",
        "area": "#eeece6",
        "focus": "#e7eff7",
        "ink": "#1b2230",
        "muted": "#4f5868",
        "line": "#697481",
        "link": "#1f4e79",
        "onLink": "#ffffff",
        "draft": "#fdf3dc",
        "draftLine": "#8a5a00",
    },
    "dark": {
        "bg": "#11161f",
        "surface": "#18202c",
        "area": "#151c27",
        "focus": "#1d2d40",
        "ink": "#e6e9ef",
        "muted": "#a7b0bf",
        "line": "#8190a4",
        "link": "#9cc3e6",
        "onLink": "#0d1622",
        "draft": "#2b2412",
        "draftLine": "#c49e48",
    },
}

DRAWING = Template('''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="623" viewBox="0 0 960 623" role="img" aria-labelledby="whole-picture-title whole-picture-desc">
  <title id="whole-picture-title">Agentic system</title>
  <desc id="whole-picture-desc">A client is a window onto a session. The agent host owns sessions and runs harnesses. A harness runs a session and turns a model into an agent, which can start a subagent. An agent team is several sessions messaging each other. A bot is a named agent the host keeps and wakes. The host may provide an execution environment, where session tool calls run, on a machine. AHP connects the client and agent host, ACP connects the client and agent, MCP connects the harness and an MCP server, Agent Skills connects a skill folder and the harness that loads it by progressive disclosure, and A2A connects the agent and a remote agent.</desc>
  <style>
    text { font: 16px ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif; fill: ${ink}; }
    .heading { font-size: 26px; font-weight: 700; }
    .label { font-size: 18px; font-weight: 650; }
    .note { fill: ${muted}; }
    .centre { text-anchor: middle; }
    .area { fill: ${area}; stroke: ${line}; stroke-width: 1.5; }
    .surface { fill: ${surface}; stroke: ${line}; stroke-width: 1.5; }
    .focus { fill: ${focus}; stroke: ${link}; stroke-width: 1.75; }
    .draft { fill: ${draft}; stroke: ${draftLine}; stroke-width: 1.5; stroke-dasharray: 4 3; }
    .edge, .protocol { fill: none; stroke-linecap: round; stroke-linejoin: round; }
    .edge { stroke: ${line}; stroke-width: 1.75; }
    .optional { stroke-dasharray: 4 4; }
    .protocol { stroke: ${link}; stroke-width: 2.75; }
    .badge { fill: ${link}; }
    .badge-label { fill: ${onLink}; font-weight: 700; text-anchor: middle; }
  </style>
  <defs>
    <marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" orient="auto-start-reverse" markerUnits="userSpaceOnUse">
      <path d="M1 1 7 4 1 7" class="edge"/>
    </marker>
  </defs>

  <rect width="960" height="623" fill="${bg}"/>
  <text x="28" y="47" class="heading">Agentic system</text>

  <g transform="translate(0 -65)">
    <!-- Agent host and machine are distinct boundaries. -->
    <rect x="220" y="144" width="538" height="380" rx="20" class="area"/>
    <text x="242" y="179" class="heading">Agent host</text>
    <text x="242" y="203" class="note">Owns sessions and runs agent harnesses</text>
    <rect x="597" y="568" width="335" height="104" rx="16" class="area"/>
    <text x="614" y="591" class="label">Machine</text>
    <text x="708" y="591" class="note">Physical or virtual</text>

    <!-- Runtime relationships. -->
    <path d="M87 258V262Q87 270 95 270H255" class="edge" marker-end="url(#arrow)"/>
    <text x="35" y="303" class="note">Window onto a session</text>
    <path d="M375 257H551" class="edge" marker-start="url(#arrow)" marker-end="url(#arrow)"/>
    <text x="463" y="245" class="label centre">Agent team</text>
    <text x="463" y="280" class="note centre">Message each other</text>
    <path d="M315 350V285" class="edge" marker-end="url(#arrow)"/>
    <text x="327" y="322" class="note">Runs</text>
    <path d="M420 456V405" class="edge" marker-end="url(#arrow)"/>
    <path d="M448 377H489" class="edge" marker-end="url(#arrow)"/>
    <text x="471" y="341" class="note centre">Turns a model into</text>
    <path d="M602 377H646" class="edge" marker-end="url(#arrow)"/>
    <text x="625" y="341" class="note centre">Starts</text>
    <path d="M741 524V539Q741 547 749 547H885Q893 547 893 555V600" class="edge optional" marker-end="url(#arrow)"/>
    <text x="812" y="538" class="note centre">May provide</text>

    <!-- Each specification is labelled on its own connection. -->
    <path d="M146 219H220" class="protocol"/>
    <path d="M28 237H20Q12 237 12 245V543Q12 551 20 551H540Q548 551 548 543V404" class="protocol"/>
    <path d="M167 375H271" class="protocol"/>
    <path d="M208 480H326Q334 480 334 472V404" class="protocol"/>
    <path d="M570 350V320Q570 312 578 312H792" class="protocol"/>

    <!-- Endpoints. -->
    <rect x="28" y="180" width="118" height="78" rx="10" class="focus"/>
    <path d="M69 194H105V216H69ZM79 222H95M87 216V222" class="edge"/>
    <text x="87" y="245" class="label centre">Client</text>

    <rect x="256" y="234" width="118" height="46" rx="8" class="surface"/>
    <text x="315" y="263" class="label centre">Session</text>
    <rect x="552" y="234" width="118" height="46" rx="8" class="surface"/>
    <text x="611" y="263" class="label centre">Session</text>

    <rect x="28" y="345" width="139" height="60" rx="10" class="surface"/>
    <text x="97.5" y="371" class="label centre">MCP server</text>
    <text x="97.5" y="393" class="note centre">Tools and data</text>
    <rect x="271" y="350" width="177" height="54" rx="9" class="focus"/>
    <text x="359.5" y="383" class="label centre">Agent harness</text>
    <rect x="490" y="350" width="112" height="54" rx="9" class="focus"/>
    <text x="546" y="383" class="label centre">Agent</text>
    <rect x="647" y="350" width="100" height="54" rx="9" class="surface"/>
    <text x="697" y="383" class="label centre">Subagent</text>
    <rect x="792" y="282" width="140" height="60" rx="10" class="surface"/>
    <text x="862" y="318" class="label centre">Remote agent</text>

    <rect x="28" y="443" width="180" height="74" rx="10" class="surface"/>
    <text x="118" y="469" class="label centre">Skill folder</text>
    <text x="118" y="490" class="note centre">Loaded by</text>
    <text x="118" y="509" class="note centre">progressive disclosure</text>
    <rect x="374" y="456" width="92" height="47" rx="8" class="surface"/>
    <text x="420" y="486" class="label centre">Model</text>
    <rect x="615" y="425" width="129" height="90" rx="10" class="draft"/>
    <text x="627" y="448" class="label">Bot</text>
    <text x="702" y="448" class="note centre">Draft</text>
    <text x="627" y="469" class="note">Named agent</text>
    <text x="627" y="488" class="note">Its host keeps</text>
    <text x="627" y="506" class="note">and wakes</text>

    <rect x="610" y="601" width="309" height="59" rx="9" class="surface"/>
    <text x="624" y="625" class="label">Execution environment</text>
    <text x="624" y="647" class="note">Where the session’s tool calls run</text>

    <g>
      <rect x="157" y="206" width="52" height="26" rx="13" class="badge"/>
      <text x="183" y="225" class="badge-label">AHP</text>
      <rect x="201" y="538" width="52" height="26" rx="13" class="badge"/>
      <text x="227" y="557" class="badge-label">ACP</text>
      <rect x="193" y="362" width="52" height="26" rx="13" class="badge"/>
      <text x="219" y="381" class="badge-label">MCP</text>
      <rect x="213" y="467" width="108" height="26" rx="13" class="badge"/>
      <text x="267" y="486" class="badge-label">Agent Skills</text>
      <rect x="670" y="299" width="52" height="26" rx="13" class="badge"/>
      <text x="696" y="318" class="badge-label">A2A</text>
    </g>
  </g>
</svg>
''')


if __name__ == "__main__":
    repo = Path(__file__).resolve().parents[3]
    diagrams = repo / "apps/site/src/assets/images/diagrams"
    for theme, palette in THEMES.items():
        target = diagrams / f"whole-picture-{theme}.svg"
        target.write_text(DRAWING.substitute(palette), encoding="utf-8")
