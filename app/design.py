"""Shared visual system for AutoFlow's server-rendered pages.

The product uses a restrained, accessible interface: neutral surfaces, clear type,
consistent spacing, and one muted green action color. Page-specific behavior stays
in the existing templates; this module only unifies presentation.
"""

DESIGN_CSS = r"""
:root {
  color-scheme: light;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
  color: #202a33 !important;
  background: #f5f7f8 !important;
  --af-bg: #f5f7f8;
  --af-surface: #ffffff;
  --af-border: #e2e7e9;
  --af-text: #202a33;
  --af-muted: #687780;
  --af-accent: #28664f;
  --af-accent-hover: #1f533f;
  --af-radius: 12px;
}
* { box-sizing: border-box; }
body {
  background: var(--af-bg) !important;
  color: var(--af-text) !important;
  font-family: inherit !important;
  line-height: 1.5;
}
header {
  background: #fff !important;
  color: var(--af-text) !important;
  border-bottom: 1px solid var(--af-border) !important;
  box-shadow: none !important;
  backdrop-filter: none !important;
}
header a, .toplink, nav a { color: #43535c !important; }
.brand { color: #1f2c33 !important; letter-spacing: -0.7px !important; }
.brand span { color: var(--af-accent) !important; }
.wrap, main, .shell { max-width: 1240px; }
.hero {
  background: #fff !important;
  color: var(--af-text) !important;
  border: 1px solid var(--af-border) !important;
  border-radius: var(--af-radius) !important;
  box-shadow: none !important;
}
.hero p, .hero .muted { color: var(--af-muted) !important; }
h1, h2, h3 { color: var(--af-text) !important; letter-spacing: -0.45px !important; }
h1 { font-weight: 720 !important; }
.panel, .stat, .card, .role, .auth, .empty, .stat-card {
  background: var(--af-surface) !important;
  color: var(--af-text) !important;
  border: 1px solid var(--af-border) !important;
  border-radius: var(--af-radius) !important;
  box-shadow: none !important;
}
.role { transition: border-color .15s ease, background .15s ease !important; }
.role:hover { transform: none !important; border-color: #9ab9aa !important; box-shadow: none !important; }
.role .desc, .role ul, .muted, .empty, .clientcar { color: var(--af-muted) !important; }
.ico { background: #edf3ef !important; color: var(--af-accent) !important; }
.tag, .chip, .pill {
  background: #edf4ef !important;
  color: #285d46 !important;
  border: 1px solid #dce9df !important;
  letter-spacing: .02em !important;
}
.btn, button.btn, .action {
  background: var(--af-accent) !important;
  color: #fff !important;
  border: 1px solid var(--af-accent) !important;
  border-radius: 8px !important;
  box-shadow: none !important;
  font-weight: 650 !important;
  transition: background .15s ease, border-color .15s ease !important;
}
.btn:hover, button.btn:hover, .action:hover {
  background: var(--af-accent-hover) !important;
  border-color: var(--af-accent-hover) !important;
}
.btn.secondary, .btn.dark {
  background: #eef1f2 !important;
  color: #26343b !important;
  border-color: #dce2e4 !important;
}
.btn.danger { background: #9f3f3f !important; color: #fff !important; }
input, select, textarea {
  background: #fff !important;
  color: var(--af-text) !important;
  border: 1px solid #d5dddf !important;
  border-radius: 8px !important;
  box-shadow: none !important;
}
input::placeholder, textarea::placeholder { color: #87949a !important; }
input:focus, select:focus, textarea:focus, button:focus-visible, a:focus-visible {
  outline: 2px solid #6c9d84 !important;
  outline-offset: 2px !important;
}
label { color: #53636b !important; }
.item, .history-entry, .hours-row { border-color: var(--af-border) !important; }
.draft, .history-panel {
  background: #f7f9f8 !important;
  color: var(--af-text) !important;
  border-color: var(--af-border) !important;
}
.topnav a {
  background: #fff !important;
  color: #43535c !important;
  border-color: var(--af-border) !important;
}
.topnav a:hover { color: var(--af-accent) !important; border-color: #9ab9aa !important; }
.foot { color: var(--af-muted) !important; border-color: var(--af-border) !important; }
.booking-dialog {
  background: #fff !important;
  color: var(--af-text) !important;
  border: 1px solid var(--af-border) !important;
  border-radius: 14px !important;
  box-shadow: 0 20px 60px #172a351f !important;
}
.booking-dialog::backdrop { background: #172a3566 !important; }
@media (max-width: 700px) {
  .wrap, main, .shell { padding-left: 16px !important; padding-right: 16px !important; }
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { scroll-behavior: auto !important; transition-duration: .01ms !important; }
}
"""

def apply_design_system(document: str) -> str:
    """Inject the shared stylesheet once into an HTML document."""
    if 'id="autoflow-design-system"' in document:
        return document
    style = f'<style id="autoflow-design-system">{DESIGN_CSS}</style>'
    if "</head>" not in document.lower():
        return document
    head_end = document.lower().find("</head>")
    return document[:head_end] + style + document[head_end:]
