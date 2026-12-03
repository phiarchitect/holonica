"""Runnable demonstration unfolding a seven-organ living hillside organism."""

from __future__ import annotations

import json
from fractions import Fraction

from phiarchitect.holonica import DEFAULT_HABITAT_ENVELOPE, unfold_hillside_organism

__all__ = ["main"]


def main() -> None:
    """Unfold the canonical hillside seed organism and print its physiological audit."""
    organism = unfold_hillside_organism(
        base_radius_m=Fraction(6, 1),
        slope_ratio=Fraction(1, 5),
    )
    print(f"Organism: {organism.name}")
    print(
        f"Target Homeostasis: {DEFAULT_HABITAT_ENVELOPE.temp_c_min}-"
        f"{DEFAULT_HABITAT_ENVELOPE.temp_c_max} C | "
        f"CO2 <= {DEFAULT_HABITAT_ENVELOPE.max_co2_ppm} ppm"
    )
    print("\nHolarchy:")
    for node in organism.walk():
        print(f"  [{node.organ.value:10s}] {node.name}: {node.role}")
    print("\nAudit:")
    print(json.dumps(organism.audit(), indent=2))


if __name__ == "__main__":
    main()
