"""Generate compass-and-straightedge SVG card plates for Holonica documentation.

Zero Bezier commands - pure straightedge lines, circles, and circular arcs in the
adaptive dark/light ``medallion-coin`` visual grammar of ``phiarchitect.com``.
"""

from __future__ import annotations

import html
import math
from pathlib import Path
from typing import Any

W, H = 320.0, 200.0
CX, CY = 160.0, 100.0
PHI = (1.0 + math.sqrt(5.0)) / 2.0


def polar(cx: float, cy: float, r: float, deg: float) -> tuple[float, float]:
    """Return ``(x, y)`` on circle ``(cx, cy, r)`` at angle ``deg``."""
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def arc_path(cx: float, cy: float, r: float, deg1: float, deg2: float) -> str:
    """Return exact SVG circular arc path (``M ... A ...`` only)."""
    x1, y1 = polar(cx, cy, r, deg1)
    x2, y2 = polar(cx, cy, r, deg2)
    delta = deg2 - deg1
    sweep = 1 if delta >= 0.0 else 0
    large = 1 if abs(delta) > 180.0 else 0
    return f"M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} {sweep} {x2:.2f} {y2:.2f}"


class PlateBuilder:
    """Four-layer straightedge-and-compass SVG diagram builder."""

    def __init__(self) -> None:
        """Initialize vector layers with radial astrolabe scaffold."""
        self.layers: dict[str, list[dict[str, Any]]] = {
            "scaffold": [],
            "golden": [],
            "detail": [],
            "primary": [],
        }
        self.circle("scaffold", CX, CY, 82.0)
        self.circle("scaffold", CX, CY, 44.0)
        self.line("scaffold", 16.0, CY, W - 16.0, CY)
        self.line("scaffold", CX, 16.0, CX, H - 16.0)
        self.rect("detail", 12.0, 12.0, W - 24.0, H - 24.0)

    def circle(
        self, layer: str, cx: float, cy: float, r: float, *, filled: bool = False
    ) -> None:
        """Add a circle primitive."""
        self.layers[layer].append(
            {"kind": "circle", "cx": cx, "cy": cy, "r": r, "filled": filled}
        )

    def line(self, layer: str, x1: float, y1: float, x2: float, y2: float) -> None:
        """Add a straightedge line segment."""
        self.layers[layer].append(
            {"kind": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2}
        )

    def arc(
        self, layer: str, cx: float, cy: float, r: float, deg1: float, deg2: float
    ) -> None:
        """Add a circular arc primitive."""
        self.layers[layer].append(
            {"kind": "arc", "d": arc_path(cx, cy, r, deg1, deg2)}
        )

    def polygon(
        self, layer: str, pts: list[tuple[float, float]], *, closed: bool = True
    ) -> None:
        """Add a polygon or polyline as straightedge segments."""
        count = len(pts) if closed else len(pts) - 1
        for i in range(count):
            p1 = pts[i]
            p2 = pts[(i + 1) % len(pts)]
            self.line(layer, p1[0], p1[1], p2[0], p2[1])

    def rect(self, layer: str, x: float, y: float, w: float, h: float) -> None:
        """Add a rectangle."""
        self.polygon(layer, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)])

    def node(self, layer: str, cx: float, cy: float, r: float = 3.2) -> None:
        """Add a concentric geometric anchor node."""
        self.circle(layer, cx, cy, r)
        self.circle(layer, cx, cy, r * 0.45, filled=True)


def render_svg(layers: dict[str, list[dict[str, Any]]], label: str) -> str:
    """Serialize layers to adaptive dark/light SVG."""
    escaped = html.escape(label, quote=True)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(W)} {int(H)}" '
        f'width="640" height="400" class="euclid-graphic holonica-plate" '
        f'role="img" aria-label="{escaped}">',
        "  <style>",
        "    .holonica-plate {",
        "      --pl-bg: #0d1017; --pl-fg: #eef2f7;",
        "      --pl-det: #8e9db2; --pl-scaf: #334155; --pl-gold: #d4af37;",
        "    }",
        "    @media (prefers-color-scheme: light) {",
        "      .holonica-plate {",
        "        --pl-bg: #f8f5ee; --pl-fg: #181c24;",
        "        --pl-det: #556173; --pl-scaf: #cbd5e1; --pl-gold: #b07f10;",
        "      }",
        "    }",
        "    body.light-mode .holonica-plate {",
        "      --pl-bg: #f8f5ee; --pl-fg: #181c24;",
        "      --pl-det: #556173; --pl-scaf: #cbd5e1; --pl-gold: #b07f10;",
        "    }",
        "  </style>",
        f'  <rect width="{int(W)}" height="{int(H)}" fill="var(--pl-bg, #0d1017)"/>',
    ]
    specs = (
        ("scaffold", "var(--pl-scaf, #334155)", 0.65, 0.55),
        ("detail", "var(--pl-det, #8e9db2)", 1.05, 0.85),
        ("golden", "var(--pl-gold, #d4af37)", 1.45, 0.96),
        ("primary", "var(--pl-fg, #eef2f7)", 1.9, 1.0),
    )
    for name, stroke, width, opacity in specs:
        out.append(
            f'  <g class="layer-{name}" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" fill="none" opacity="{opacity}">'
        )
        for el in layers[name]:
            if el["kind"] == "circle":
                fill = stroke if el["filled"] else "none"
                out.append(
                    f'    <circle cx="{el["cx"]:.2f}" cy="{el["cy"]:.2f}" '
                    f'r="{el["r"]:.2f}" fill="{fill}"/>'
                )
            elif el["kind"] == "line":
                out.append(
                    f'    <line x1="{el["x1"]:.2f}" y1="{el["y1"]:.2f}" '
                    f'x2="{el["x2"]:.2f}" y2="{el["y2"]:.2f}"/>'
                )
            elif el["kind"] == "arc":
                out.append(f'    <path d="{el["d"]}"/>')
        out.append("  </g>")
    out.append("</svg>\n")
    return "\n".join(out)


def plate_skeleton() -> PlateBuilder:
    """Radial compression ribs and continuous crown-to-ground load paths."""
    pb = PlateBuilder()
    pb.line("primary", 46.0, 156.0, 274.0, 156.0)
    pb.arc("primary", CX, 156.0, 96.0, -180.0, 0.0)
    pb.arc("detail", CX, 156.0, 68.0, -180.0, 0.0)
    for deg in (-150.0, -120.0, -90.0, -60.0, -30.0):
        p_out = polar(CX, 156.0, 96.0, deg)
        p_in = polar(CX, 156.0, 68.0, deg)
        pb.line("golden", p_in[0], p_in[1], p_out[0], p_out[1])
        pb.node("golden", p_out[0], p_out[1], 3.2)
    pb.node("golden", CX, 60.0, 4.5)
    return pb


def plate_skin() -> PlateBuilder:
    """Selective concentric membrane rejecting glare while admitting winter light."""
    pb = PlateBuilder()
    pb.circle("primary", CX, CY, 62.0)
    pb.circle("detail", CX, CY, 52.0)
    pb.circle("golden", CX, CY, 36.0)
    for k in range(12):
        deg = k * 30.0
        p1 = polar(CX, CY, 52.0, deg)
        p2 = polar(CX, CY, 68.0, deg + 8.0)
        pb.line("golden" if k % 3 == 0 else "detail", p1[0], p1[1], p2[0], p2[1])
    pb.node("golden", CX, CY, 4.0)
    return pb


def plate_lungs() -> PlateBuilder:
    """Buoyant convective respiratory arcs uniting intake, cavity, and crown exhaust."""
    pb = PlateBuilder()
    pb.circle("primary", CX, CY, 46.0)
    pb.arc("golden", CX - 32.0, CY, 52.0, -70.0, 70.0)
    pb.arc("golden", CX + 32.0, CY, 52.0, 110.0, 250.0)
    pb.line("primary", CX, 162.0, CX, 36.0)
    for y in (156.0, 100.0, 42.0):
        pb.node("golden", CX, y, 3.8)
    return pb


def plate_vessels() -> PlateBuilder:
    """Monotonic downhill gravity drainage slope paired with hillside terrain."""
    pb = PlateBuilder()
    pb.line("primary", 42.0, 62.0, 278.0, 148.0)
    pb.line("golden", 62.0, 52.0, 258.0, 124.0)
    pb.line("detail", 62.0, 82.0, 258.0, 154.0)
    for x, y in ((62.0, 52.0), (160.0, 88.0), (258.0, 124.0)):
        pb.circle("primary", x, y, 11.0)
        pb.node("golden", x, y, 3.4)
    return pb


def plate_metabolism() -> PlateBuilder:
    """Solar harvesting arc coupled to a central thermal-mass flywheel."""
    pb = PlateBuilder()
    pb.circle("primary", CX, CY, 34.0)
    pb.circle("golden", CX, CY, 20.0)
    pb.arc("golden", CX, CY, 68.0, -155.0, -25.0)
    for deg in (-140.0, -110.0, -90.0, -70.0, -40.0):
        p1 = polar(CX, CY, 34.0, deg)
        p2 = polar(CX, CY, 68.0, deg)
        pb.line("golden", p1[0], p1[1], p2[0], p2[1])
        pb.node("golden", p2[0], p2[1], 3.0)
    pb.node("golden", CX, CY, 4.5)
    return pb


def plate_nervous() -> PlateBuilder:
    """Distributed autonomic sensing ring with local feedback nodes."""
    pb = PlateBuilder()
    pts = [polar(CX, CY, 60.0, -90.0 + k * 60.0) for k in range(6)]
    pb.polygon("detail", pts)
    for i in range(6):
        pb.line("golden", CX, CY, pts[i][0], pts[i][1])
        pb.line("detail", pts[i][0], pts[i][1], pts[(i + 2) % 6][0], pts[(i + 2) % 6][1])
        pb.circle("primary", pts[i][0], pts[i][1], 8.0)
        pb.node("golden", pts[i][0], pts[i][1], 2.8)
    pb.circle("primary", CX, CY, 16.0)
    pb.node("golden", CX, CY, 4.0)
    return pb


def plate_cavities() -> PlateBuilder:
    """Bodies living in bodies - nested protected microclimate around human center."""
    pb = PlateBuilder()
    for r, layer in ((68.0, "detail"), (52.0, "primary"), (32.0, "golden"), (18.0, "primary")):
        pb.circle(layer, CX, CY, r)
    pb.node("golden", CX, CY, 4.2)
    for deg in (0.0, 90.0, 180.0, 270.0):
        p = polar(CX, CY, 52.0, deg)
        pb.node("golden", p[0], p[1], 2.8)
    return pb


def plate_hillside_unfold() -> PlateBuilder:
    """Exact-rational hillside seed unfolding ribs, cistern head, and gravity outfall."""
    pb = PlateBuilder()
    pb.line("detail", 36.0, 148.0, 284.0, 74.0)
    pb.arc("primary", CX, 112.0, 62.0, -172.0, -18.0)
    pb.circle("golden", CX, 112.0, 22.0)
    pb.line("golden", 72.0, 90.0, 248.0, 144.0)
    for pt in ((CX, 112.0), (CX, 50.0), (72.0, 90.0), (248.0, 144.0)):
        pb.node("golden", pt[0], pt[1], 3.8)
    return pb


def plate_janus_holarchy() -> PlateBuilder:
    """Koestlerian Janus holarchy - two coupled thresholds looking inward and outward."""
    pb = PlateBuilder()
    pb.circle("primary", CX - 34.0, CY, 44.0)
    pb.circle("primary", CX + 34.0, CY, 44.0)
    pb.circle("golden", CX, CY, 22.0)
    pb.line("golden", CX - 78.0, CY, CX + 78.0, CY)
    for x in (CX - 34.0, CX, CX + 34.0):
        pb.node("golden", x, CY, 4.0)
    return pb


def plate_modules() -> PlateBuilder:
    """Five Python package modules orbiting core phiarchitect.holonica."""
    pb = PlateBuilder()
    pb.circle("primary", CX, CY, 20.0)
    pb.circle("golden", CX, CY, 58.0)
    pb.node("golden", CX, CY, 4.0)
    for k in range(5):
        deg = -90.0 + k * 72.0
        mx, my = polar(CX, CY, 58.0, deg)
        p_in = polar(CX, CY, 20.0, deg)
        pb.line("detail", p_in[0], p_in[1], mx, my)
        pb.circle("primary", mx, my, 13.0)
        pb.node("golden", mx, my, 2.8)
    return pb


def main() -> None:
    """Generate all Holonica SVG plates into ``docsrc/_static/diagrams/``."""
    out_dir = Path(__file__).resolve().parents[1] / "docsrc" / "_static" / "diagrams"
    out_dir.mkdir(parents=True, exist_ok=True)
    catalog: dict[str, tuple[str, PlateBuilder]] = {
        "organ_skeleton.svg": ("Skeleton Organ Load Paths", plate_skeleton()),
        "organ_skin.svg": ("Skin Organ Selective Membrane", plate_skin()),
        "organ_lungs.svg": ("Lungs Organ Convective Airways", plate_lungs()),
        "organ_vessels.svg": ("Vessels Organ Gravity Drainage Slope", plate_vessels()),
        "organ_metabolism.svg": ("Metabolism Organ Solar Flywheel", plate_metabolism()),
        "organ_nervous.svg": ("Nervous System Autonomic Sensing Ring", plate_nervous()),
        "organ_cavities.svg": ("Cavities Organ Bodies Living in Bodies", plate_cavities()),
        "hillside_unfold.svg": (
            "Hillside Organism Exact Rational Unfolding",
            plate_hillside_unfold(),
        ),
        "janus_holarchy.svg": ("Koestler Janus Holarchy Threshold", plate_janus_holarchy()),
        "section_modules.svg": ("Holonica Five Python Modules", plate_modules()),
    }
    for filename, (label, builder) in catalog.items():
        target = out_dir / filename
        target.write_text(render_svg(builder.layers, label), encoding="utf-8")
        print(f"wrote {target.name}")


if __name__ == "__main__":
    main()
