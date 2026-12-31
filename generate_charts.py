"""Generate crisp, zero-dependency SVG charts for README.md from repository models.

Usage:
    python generate_charts.py
"""
from decimal import Decimal as D
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent
CHARTS_DIR = REPO_ROOT / "charts"


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_header(width: int, height: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(title)}">',
        "  <defs>",
        '    <style>',
        '      .bg { fill: #0f172a; }',
        '      .panel { fill: #1e293b; stroke: #334155; stroke-width: 1; }',
        '      .title { font: 700 20px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #f8fafc; }',
        '      .subtitle { font: 400 13px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #94a3b8; }',
        '      .label { font: 600 12.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #e2e8f0; }',
        '      .sublabel { font: 400 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #94a3b8; }',
        '      .val { font: 700 12.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #f8fafc; }',
        '      .axis { font: 500 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #94a3b8; }',
        '      .grid { stroke: #334155; stroke-width: 1; stroke-dasharray: 3,4; }',
        '      .refline { stroke-width: 1.5; stroke-dasharray: 5,4; }',
        '      .foot { font: 400 10.5px -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; fill: #64748b; }',
        '    </style>',
        "  </defs>",
        f'  <rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="12" />',
    ]


def build_scenario_spectrum() -> str:
    w, h = 900, 540
    left, right, top, bottom = 275, 835, 92, 475
    max_val = 420.0
    plot_w = right - left

    def x_of(v: float) -> float:
        return left + (v / max_val) * plot_w

    bars = [
        ("Desktop Umber Finch Only (S1 mid)", "1%–9.9% on assumed 15–50M base", 1.50, "#38bdf8", "1.50M (0.15–4.95M)"),
        ("Restrictive Low (baseline)", "15M desktop + unverified mobile/Summit", 12.19, "#60a5fa", "12.19M"),
        ("Desktop-Only Exact Union (S2 mod)", "U + S − I, zero unverified mobile", 20.03, "#38bdf8", "19.50–21.00M"),
        ("Restrictive Moderate (audited)", "Exact assumptions.csv (replaces 44.4M)", 41.13, "#60a5fa", "41.13M"),
        ("Restrictive High (baseline)", "50M desktop + 78M mobile + 30M Summit", 86.87, "#60a5fa", "86.87M"),
        ("13-Day Login-Gated Sift (S4)", "Hypothetical 13-day login-trigger model", 90.67, "#a78bfa", "90.67M"),
        ("Broad Low (Sift union)", "50% web–mobile overlap", 178.71, "#f59e0b", "178.71M"),
        ("Broad Moderate (Sift union)", "35% web–mobile overlap", 293.72, "#f97316", "293.72M"),
        ("Broad High (capped at FPS MAU)", "1:1 people cap at 338.1M deduplicated", 338.10, "#fb7185", "338.10M"),
        ("Broad High (uncapped upper bound)", "20% overlap; >1 account/person implied", 387.42, "#ef4444", "387.42M"),
    ]

    lines = svg_header(w, h, "Full Spectrum of Modeled Claude Account Exposure")
    lines.append('  <text class="title" x="28" y="38">Full Spectrum of Modeled Exposure (Millions of Account Equivalents)</text>')
    lines.append('  <text class="subtitle" x="28" y="60">Why headlines diverge: confirmed 1st-party test ceiling vs. standing 3rd-party Sift scenarios (no probabilities assigned)</text>')

    # Grid lines & X axis ticks
    for tick in [0, 50, 100, 150, 200, 250, 300, 350, 400]:
        x = x_of(tick)
        lines.append(f'  <line class="grid" x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" />')
        lines.append(f'  <text class="axis" x="{x:.1f}" y="{bottom + 18}" text-anchor="middle">{tick}M</text>')

    # Reference threshold lines: 250M, 300M, 338.1M
    refs = [
        (250.0, "#facc15", "250M"),
        (300.0, "#fb923c", "300M"),
        (338.1, "#f43f5e", "338.1M FPS cap"),
    ]
    for rv, col, rlabel in refs:
        rx = x_of(rv)
        lines.append(f'  <line class="refline" stroke="{col}" x1="{rx:.1f}" y1="{top - 10}" x2="{rx:.1f}" y2="{bottom}" />')
        lines.append(f'  <text class="axis" style="fill:{col};font-weight:700" x="{rx:.1f}" y="{top - 15}" text-anchor="middle">{esc(rlabel)}</text>')

    # Bars
    step = (bottom - top) / len(bars)
    bar_h = 20
    for idx, (name, desc, val, color, val_txt) in enumerate(bars):
        cy = top + idx * step + step / 2
        bw = max(3.0, (val / max_val) * plot_w)
        lines.append(f'  <text class="label" x="{left - 12}" y="{cy - 2:.1f}" text-anchor="end">{esc(name)}</text>')
        lines.append(f'  <text class="sublabel" x="{left - 12}" y="{cy + 12:.1f}" text-anchor="end">{esc(desc)}</text>')
        lines.append(f'  <rect x="{left}" y="{cy - bar_h/2:.1f}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{color}" />')
        tx = left + bw + 8
        anchor = "start"
        if tx > w - 120:
            tx = left + bw - 8
            anchor = "end"
        lines.append(f'  <text class="val" x="{tx:.1f}" y="{cy + 4.5:.1f}" text-anchor="{anchor}">{esc(val_txt)}</text>')

    lines.append('  <text class="foot" x="28" y="522">Source: model.py, assumptions.csv, and findings/antigravity/audit_repro.py (2026-12-31). Hypothetical account equivalents; not measured collection.</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def build_overlap_sensitivity() -> str:
    w, h = 900, 440
    left, right, top, bottom = 85, 845, 88, 370
    plot_w = right - left
    plot_h = bottom - top
    y_min, y_max = 180.0, 360.0

    def x_of(p_pct: float) -> float:
        return left + (p_pct / 100.0) * plot_w

    def y_of(val: float) -> float:
        return bottom - ((val - y_min) / (y_max - y_min)) * plot_h

    w_mid = 197.43
    m_base = 148.14
    m_dual5 = 156.0 * 0.95 * 0.95  # 140.79

    lines = svg_header(w, h, "Broad Moderate Sensitivity to Web-Mobile Overlap")
    lines.append('  <text class="title" x="28" y="38">How Cross-Platform Overlap Swings the Broad Moderate Estimate</text>')
    lines.append('  <text class="subtitle" x="28" y="60">Every +1% of web–mobile overlap removes 1.48M accounts. Crossing 300M requires overlap ≤ 30.8%; crossing 250M requires ≤ 64.5%.</text>')

    # Horizontal grid + Y ticks
    for tick in [180, 210, 240, 250, 270, 300, 330, 360]:
        y = y_of(tick)
        if tick in (250, 300):
            col = "#facc15" if tick == 250 else "#fb923c"
            lines.append(f'  <line class="refline" stroke="{col}" x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" />')
            lines.append(f'  <text class="axis" style="fill:{col};font-weight:700" x="{left - 10}" y="{y + 4:.1f}" text-anchor="end">{tick}M</text>')
        else:
            lines.append(f'  <line class="grid" x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" />')
            lines.append(f'  <text class="axis" x="{left - 10}" y="{y + 4:.1f}" text-anchor="end">{tick}M</text>')

    # Vertical grid + X ticks
    for p in range(0, 101, 10):
        x = x_of(p)
        lines.append(f'  <line class="grid" x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" />')
        lines.append(f'  <text class="axis" x="{x:.1f}" y="{bottom + 18}" text-anchor="middle">{p}%</text>')
    lines.append(f'  <text class="axis" x="{(left + right)/2:.1f}" y="{bottom + 38}" text-anchor="middle">Assumed Web–Mobile Overlap (p = % of mobile Sift accounts also on web/desktop)</text>')

    # Line 1: Repo Broad Moderate (W=197.43, M=148.14)
    x0, y0 = x_of(0), y_of(w_mid + m_base)
    x1, y1 = x_of(100), y_of(w_mid)
    lines.append(f'  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#f97316" stroke-width="3.5" />')

    # Line 2: Illustrative 5% dual-OS dedup (W=197.43, M=140.79)
    y0_d = y_of(w_mid + m_dual5)
    lines.append(f'  <line x1="{x0:.1f}" y1="{y0_d:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="6,4" />')

    # Key annotated points on Line 1
    pts = [
        (30.76, 300.0, "#fb923c", "300M cutoff (p = 30.8%)", 10, -12),
        (35.0, 293.72, "#f97316", "Broad Mod (35%: 293.7M)", 12, 16),
        (50.0, 271.50, "#e2e8f0", "50%: 271.5M", 10, -10),
        (64.51, 250.0, "#facc15", "250M cutoff (p = 64.5%)", 10, -12),
        (100.0, 197.43, "#94a3b8", "Web only: 197.4M", -10, -12),
    ]
    for px, py, col, lbl, dx, dy in pts:
        cx, cy = x_of(px), y_of(py)
        anchor = "end" if dx < 0 else "start"
        lines.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.5" fill="{col}" stroke="#0f172a" stroke-width="2" />')
        lines.append(f'  <text class="label" style="fill:{col}" x="{cx + dx:.1f}" y="{cy + dy:.1f}" text-anchor="{anchor}">{esc(lbl)}</text>')

    # Legend
    lines.append('  <rect class="panel" x="560" y="96" width="275" height="58" rx="6" />')
    lines.append('  <line x1="574" y1="115" x2="604" y2="115" stroke="#f97316" stroke-width="3.5" />')
    lines.append('  <text class="sublabel" style="fill:#f8fafc" x="614" y="119">Repo Broad Moderate (M = 148.14M)</text>')
    lines.append('  <line x1="574" y1="138" x2="604" y2="138" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="6,4" />')
    lines.append('  <text class="sublabel" style="fill:#f8fafc" x="614" y="142">Illustrative 5% dual-OS dedup (140.79M)</text>')

    lines.append('  <text class="foot" x="28" y="424">Formula: Union = W + M × (1 − p), holding W = 197.43M fixed. Overlap p is unmeasured in public sources.</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def build_real_world_scale() -> str:
    w, h = 900, 470
    left, right, top, bottom = 270, 845, 90, 405
    max_val = 460.0
    plot_w = right - left

    def x_of(v: float) -> float:
        return left + (v / max_val) * plot_w

    items = [
        ("Desktop Umber Finch (S1 mid)", 1.5, "#38bdf8", "1.5M — ~Philadelphia metro city (1.6M)", False),
        ("Restrictive Moderate", 41.1, "#60a5fa", "41.1M — ~Canada (41M) or California (39M)", False),
        ("Hypothetical 13-Day Sift (S4)", 90.7, "#a78bfa", "90.7M — Larger than Germany (84M)", False),
        ("Broad Low (Sift)", 178.7, "#f59e0b", "178.7M — >Half the U.S. population", False),
        ("U.S. Adult Population (ref)", 265.0, "#475569", "265M — Reference benchmark", True),
        ("Broad Moderate (Sift, 35%)", 293.7, "#f97316", "293.7M — Larger than Indonesia (281M)", False),
        ("United States Population (ref)", 340.0, "#475569", "340M — ~Broad High FPS-capped (338.1M)", True),
        ("Broad High (Uncapped Upper Bound)", 387.4, "#ef4444", "387.4M — Larger than U.S. + Canada (381M)", False),
        ("European Union Population (ref)", 449.0, "#475569", "449M — Reference benchmark", True),
    ]

    lines = svg_header(w, h, "Putting Modeled Claude Account Numbers in Real-World Population Context")
    lines.append('  <text class="title" x="28" y="38">Putting the Numbers in Real-World Context</text>')
    lines.append('  <text class="subtitle" x="28" y="60">Modeled Claude account equivalents compared with familiar population benchmarks (gray bars = population references)</text>')

    for tick in [0, 100, 200, 300, 400]:
        x = x_of(tick)
        lines.append(f'  <line class="grid" x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" />')
        lines.append(f'  <text class="axis" x="{x:.1f}" y="{bottom + 18}" text-anchor="middle">{tick}M</text>')

    step = (bottom - top) / len(items)
    bar_h = 20
    for idx, (name, val, col, note, is_ref) in enumerate(items):
        cy = top + idx * step + step / 2
        bw = max(4.0, (val / max_val) * plot_w)
        lbl_style = ' style="fill:#94a3b8;font-style:italic"' if is_ref else ""
        lines.append(f'  <text class="label"{lbl_style} x="{left - 12}" y="{cy + 4.5:.1f}" text-anchor="end">{esc(name)}</text>')
        lines.append(f'  <rect x="{left}" y="{cy - bar_h/2:.1f}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{col}" />')
        tx = left + bw + 8
        anchor = "start"
        val_col = "#94a3b8" if is_ref else "#f8fafc"
        if tx > w - 250:
            tx = left + bw - 8
            anchor = "end"
            val_col = "#f8fafc"
        lines.append(f'  <text class="sublabel" style="fill:{val_col};font-weight:600" x="{tx:.1f}" y="{cy + 4:.1f}" text-anchor="{anchor}">{esc(note)}</text>')

    lines.append('  <text class="foot" x="28" y="452">Note: Account equivalents ≠ unique people (one person can operate multiple accounts). Population benchmarks are approximate 2025–2026 figures.</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> int:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    outputs = {
        "scenario-spectrum.svg": build_scenario_spectrum(),
        "overlap-sensitivity.svg": build_overlap_sensitivity(),
        "real-world-scale.svg": build_real_world_scale(),
    }
    for filename, content in outputs.items():
        path = CHARTS_DIR / filename
        path.write_text(content, encoding="utf-8")
        print(f"Generated {path.relative_to(REPO_ROOT)} ({len(content)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
