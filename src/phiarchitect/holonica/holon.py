"""Holarchic architectural composition with exact rational geometric anchors and flow ports."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from fractions import Fraction

from .anatomy import OrganSystem

__all__ = [
    "FlowDirection",
    "FlowPort",
    "GeometricAnchor",
    "Holon",
]


class FlowDirection(StrEnum):
    """Direction of matter, energy, or information across a holon boundary."""

    INFLOW = "inflow"
    OUTFLOW = "outflow"
    BIDIRECTIONAL = "bidirectional"


@dataclass(frozen=True, slots=True)
class GeometricAnchor:
    """Exact rational 3D handle derived from straightedge-and-compass regulating geometry.

    Attributes:
        name: Symbolic handle identifier (e.g. ``"WP0"``, ``"R_NORTH_CROWN"``).
        x: Exact rational X coordinate in meters.
        y: Exact rational Y coordinate in meters.
        z: Exact rational Z elevation in meters.
        construction_rule: Concise geometric derivation from parent seed elements.
    """

    name: str
    x: Fraction
    y: Fraction
    z: Fraction
    construction_rule: str


@dataclass(frozen=True, slots=True)
class FlowPort:
    """Typed matter, energy, or signal interface on a holon boundary.

    Attributes:
        name: Port identifier.
        medium: Flow medium (e.g. ``"rainwater"``, ``"greywater"``, ``"fresh-air"``, ``"dc-bus"``).
        direction: Flow direction across the holon boundary.
        elevation_m: Exact rational port elevation in meters above working-point datum.
        requires_gravity_drain: Whether outflow must lie at or below inflow elevation.
    """

    name: str
    medium: str
    direction: FlowDirection
    elevation_m: Fraction
    requires_gravity_drain: bool = False


@dataclass(frozen=True, slots=True)
class Holon:
    """Compositional whole-part building unit in a holarchic living organism.

    Attributes:
        name: Unique holon name within its composition.
        organ: Primary :class:`OrganSystem` realized by this holon.
        role: Concise description of what this holon contributes to homeostasis.
        anchors: Exact rational geometric handles binding the holon to the regulating seed.
        ports: Typed flow interfaces exchanging fluids, air, energy, or signals.
        invariants: Declarative topological or environmental laws enforced by this holon.
        children: Nested sub-holons forming the holarchy.
    """

    name: str
    organ: OrganSystem
    role: str
    anchors: tuple[GeometricAnchor, ...] = ()
    ports: tuple[FlowPort, ...] = ()
    invariants: tuple[str, ...] = ()
    children: tuple[Holon, ...] = ()

    def walk(self) -> Iterator[Holon]:
        """Yield this holon and every descendant holon in pre-order traversal.

        Yields:
            Each :class:`Holon` in the subtree starting with ``self``.
        """
        yield self
        for child in self.children:
            yield from child.walk()

    def organs_present(self) -> frozenset[OrganSystem]:
        """Return the set of physiological organ systems represented in this holarchy.

        Returns:
            Frozen set of :class:`OrganSystem` members present in ``self`` and descendants.
        """
        return frozenset(node.organ for node in self.walk())

    def missing_organs(self) -> tuple[OrganSystem, ...]:
        """Return organ systems absent from this holarchy in canonical order.

        Returns:
            Tuple of missing :class:`OrganSystem` members.
        """
        present = self.organs_present()
        return tuple(organ for organ in OrganSystem if organ not in present)

    def validate_gravity_drains(self) -> list[str]:
        """Verify that gravity-driven fluid outflows never sit higher than matching inflows.

        Returns:
            List of human-readable violation messages (empty when all drains descend).
        """
        inflows: dict[str, list[tuple[str, Fraction]]] = {}
        outflows: dict[str, list[tuple[str, Fraction]]] = {}
        for node in self.walk():
            for port in node.ports:
                if not port.requires_gravity_drain:
                    continue
                if port.direction is FlowDirection.INFLOW:
                    inflows.setdefault(port.medium, []).append((node.name, port.elevation_m))
                elif port.direction is FlowDirection.OUTFLOW:
                    outflows.setdefault(port.medium, []).append((node.name, port.elevation_m))

        violations: list[str] = []
        for medium, out_list in outflows.items():
            in_list = inflows.get(medium, [])
            if not in_list:
                continue
            lowest_in = min(elev for _, elev in in_list)
            for out_node, out_elev in out_list:
                if out_elev > lowest_in:
                    violations.append(
                        f"Gravity drain violation for {medium!r}: outflow {out_node!r} "
                        f"at {out_elev} m exceeds lowest inflow at {lowest_in} m."
                    )
        return violations

    def audit(self) -> dict[str, object]:
        """Audit holarchic completeness and physical flow invariants.

        Returns:
            Structured audit dictionary summarizing organ coverage and drain validity.
        """
        nodes = list(self.walk())
        missing = self.missing_organs()
        drain_errors = self.validate_gravity_drains()
        return {
            "root": self.name,
            "holon_count": len(nodes),
            "anchor_count": sum(len(node.anchors) for node in nodes),
            "port_count": sum(len(node.ports) for node in nodes),
            "organs_present": sorted(organ.value for organ in self.organs_present()),
            "missing_organs": [organ.value for organ in missing],
            "gravity_drain_violations": drain_errors,
            "is_homeostatic_whole": (len(missing) == 0 and len(drain_errors) == 0),
        }
