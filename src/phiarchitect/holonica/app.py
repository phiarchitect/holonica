"""Command-line interface for ``phiarchitect.holonica``."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from fractions import Fraction

from .anatomy import ORGAN_ATLAS, OrganSystem
from .lexicon import LIVING_LEXICON
from .unfold import unfold_hillside_organism

__all__ = [
    "build_parser",
    "main",
    "run",
]


def build_parser() -> argparse.ArgumentParser:
    """Construct the command-line argument parser.

    Returns:
        Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="holonica",
        description=(
            "Theoretical anchor for experimental living architecture — bodies living in "
            "bodies, homeostatic organ systems, holarchic composition, evolving language, "
            "and straightedge-and-compass unfolding."
        ),
    )
    parser.add_argument(
        "command",
        nargs="?",
        default="atlas",
        choices=("atlas", "seed", "audit", "lexicon"),
        help="Inspection command to run (default: atlas).",
    )
    parser.add_argument(
        "--radius",
        default="6",
        help="Exact rational base radius in meters for seed unfolding (e.g. '6' or '15/2').",
    )
    parser.add_argument(
        "--slope",
        default="1/5",
        help="Exact rational hillside slope ratio rise/run (e.g. '1/5').",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit structured JSON output.",
    )
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the command-line workflow.

    Args:
        argv: Optional sequence of CLI arguments (defaults to empty list when ``None``).

    Returns:
        Exit code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else [])

    if args.command == "atlas":
        payload = [
            {
                "system": organ.value,
                "analogue": ORGAN_ATLAS[organ].biological_analogue,
                "medium": ORGAN_ATLAS[organ].primary_medium,
                "role": ORGAN_ATLAS[organ].architectural_role,
            }
            for organ in OrganSystem
        ]
        if args.as_json:
            print(json.dumps(payload, indent=2))
        else:
            for item in payload:
                print(f"{item['system']:12s}  {item['analogue']} — {item['role']}")
        return 0

    if args.command == "lexicon":
        payload = [
            {
                "term": entry.term,
                "replaces": entry.replaces_drafting_term,
                "lineage": entry.lineage,
                "stage": entry.stage.value,
                "definition": entry.definition,
            }
            for entry in LIVING_LEXICON
        ]
        if args.as_json:
            print(json.dumps(payload, indent=2))
        else:
            for entry in LIVING_LEXICON:
                print(
                    f"{entry.term:16s}  <- {entry.replaces_drafting_term} "
                    f"[{entry.stage.value}]"
                )
        return 0

    organism = unfold_hillside_organism(
        base_radius_m=Fraction(args.radius),
        slope_ratio=Fraction(args.slope),
    )

    if args.command == "audit":
        report = organism.audit()
        if args.as_json:
            print(json.dumps(report, indent=2))
        else:
            status = "HOMEOSTATIC WHOLE" if report["is_homeostatic_whole"] else "INCOMPLETE"
            print(f"{report['root']} [{status}] — {report['holon_count']} holons")
            print(f"Organs: {', '.join(report['organs_present'])}")
        return 0

    nodes = [
        {"name": node.name, "organ": node.organ.value, "role": node.role}
        for node in organism.walk()
    ]
    if args.as_json:
        print(json.dumps(nodes, indent=2))
    else:
        for node in nodes:
            print(f"{node['organ']:12s}  {node['name']} — {node['role']}")
    return 0


def main() -> None:
    """Console-script entry point."""
    raise SystemExit(run())
