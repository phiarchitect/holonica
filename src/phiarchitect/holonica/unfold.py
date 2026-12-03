"""Straightedge-and-compass exact-rational algorithmic unfolding for seed organisms."""

from __future__ import annotations

from fractions import Fraction

from .anatomy import OrganSystem
from .holon import FlowDirection, FlowPort, GeometricAnchor, Holon

__all__ = [
    "unfold_hillside_organism",
]


def unfold_hillside_organism(
    *,
    base_radius_m: Fraction = Fraction(6, 1),
    slope_ratio: Fraction = Fraction(1, 5),
) -> Holon:
    """Unfold an autonomous seven-organ hillside organism from one rational geometric seed.

    Uses exact :class:`fractions.Fraction` coordinates anchored at Working Point ``WP0``
    so structural ribs, thermal skin, respiratory stack, gravity-sloped vessels, energy core,
    nervous spine, and central cavity co-develop without floating-point drift.

    Args:
        base_radius_m: Exact rational primary radial footprint in meters (must be positive).
        slope_ratio: Exact rational north-facing terrain descent ratio (rise/run, non-negative).

    Returns:
        Root :class:`Holon` representing a complete seven-organ living pavilion.

    Raises:
        ValueError: If ``base_radius_m <= 0`` or ``slope_ratio < 0``.
    """
    if base_radius_m <= 0:
        msg = f"base_radius_m must be positive, got {base_radius_m}"
        raise ValueError(msg)
    if slope_ratio < 0:
        msg = f"slope_ratio must be non-negative, got {slope_ratio}"
        raise ValueError(msg)

    # Exact rational harmonic proportions derived by bisection and 3:2 / 5:3 ratios:
    half_r = base_radius_m / 2
    crown_z = base_radius_m * Fraction(2, 3)
    cistern_z = base_radius_m * Fraction(1, 2)
    wet_inflow_z = Fraction(0, 1)
    downslope_drop = base_radius_m * slope_ratio
    outfall_z = -downslope_drop

    wp0 = GeometricAnchor(
        name="WP0",
        x=Fraction(0, 1),
        y=Fraction(0, 1),
        z=Fraction(0, 1),
        construction_rule="Seed origin on primary hillside bench datum.",
    )
    north_pier = GeometricAnchor(
        name="PIER_N",
        x=Fraction(0, 1),
        y=base_radius_m,
        z=outfall_z,
        construction_rule="Intersection of north ray (0, R) with hillside slope plane.",
    )
    crown_oculus = GeometricAnchor(
        name="CROWN_OCULUS",
        x=Fraction(0, 1),
        y=Fraction(0, 1),
        z=crown_z,
        construction_rule="Vertical axis through WP0 at harmonic height 2R/3.",
    )

    skeleton = Holon(
        name="radial-rib-skeleton",
        organ=OrganSystem.SKELETON,
        role="Six radial compression ribs springing from hillside piers to central oculus ring.",
        anchors=(wp0, north_pier, crown_oculus),
        invariants=("All radial ribs resolve continuously into the hillside bearing ring.",),
    )
    skin = Holon(
        name="adaptive-thermal-skin",
        organ=OrganSystem.SKIN,
        role="Continuous insulated shell with north daylight scoop and tuned solar louvers.",
        anchors=(crown_oculus,),
        ports=(
            FlowPort(
                name="solar-aperture-north",
                medium="daylight",
                direction=FlowDirection.INFLOW,
                elevation_m=crown_z,
            ),
        ),
        invariants=("Zero thermal bridges across structural rib anchorage points.",),
    )
    lungs = Holon(
        name="buoyant-erv-lungs",
        organ=OrganSystem.LUNGS,
        role="Earth-tempered low intake feeding a central enthalpy-recovery stack to the oculus.",
        ports=(
            FlowPort(
                name="fresh-air-intake",
                medium="fresh-air",
                direction=FlowDirection.INFLOW,
                elevation_m=Fraction(1, 2),
            ),
            FlowPort(
                name="stack-exhaust",
                medium="exhaust-air",
                direction=FlowDirection.OUTFLOW,
                elevation_m=crown_z,
            ),
        ),
        invariants=("Exhaust port sits strictly above intake to assist passive stack draw.",),
    )
    vessels = Holon(
        name="gravity-vascular-spine",
        organ=OrganSystem.VESSELS,
        role="Roof rainwater cistern, hydronic floor loop, and downhill greywater bio-swale.",
        anchors=(
            GeometricAnchor(
                name="CISTERN_NODE",
                x=-half_r,
                y=Fraction(0, 1),
                z=cistern_z,
                construction_rule="Midpoint west ray elevated to R/2 for gravity-fed head.",
            ),
            GeometricAnchor(
                name="OUTFALL_NODE",
                x=Fraction(0, 1),
                y=base_radius_m,
                z=outfall_z,
                construction_rule="Downhill north pier outfall aligned to natural terrain slope.",
            ),
        ),
        ports=(
            FlowPort(
                name="rain-catchment-in",
                medium="rainwater",
                direction=FlowDirection.INFLOW,
                elevation_m=cistern_z,
                requires_gravity_drain=True,
            ),
            FlowPort(
                name="wet-core-drain-in",
                medium="greywater",
                direction=FlowDirection.INFLOW,
                elevation_m=wet_inflow_z,
                requires_gravity_drain=True,
            ),
            FlowPort(
                name="bioswale-outfall",
                medium="greywater",
                direction=FlowDirection.OUTFLOW,
                elevation_m=outfall_z,
                requires_gravity_drain=True,
            ),
        ),
        invariants=("All waste and stormwater lines flow strictly downhill by gravity.",),
    )
    metabolism = Holon(
        name="solar-thermal-metabolism",
        organ=OrganSystem.METABOLISM,
        role="South-tilted photovoltaic canopy coupled to thermal-mass floor and DC storage core.",
        ports=(
            FlowPort(
                name="pv-dc-harvest",
                medium="dc-energy",
                direction=FlowDirection.INFLOW,
                elevation_m=crown_z,
            ),
            FlowPort(
                name="hydronic-floor-bus",
                medium="thermal-energy",
                direction=FlowDirection.BIDIRECTIONAL,
                elevation_m=Fraction(0, 1),
            ),
        ),
    )
    nervous = Holon(
        name="autonomic-nervous-spine",
        organ=OrganSystem.NERVOUS,
        role="Distributed CO2, temperature, moisture, and leak sensors regulating louvers and ERV.",
        ports=(
            FlowPort(
                name="telemetry-backbone",
                medium="telemetry",
                direction=FlowDirection.BIDIRECTIONAL,
                elevation_m=Fraction(2, 1),
            ),
        ),
    )

    return Holon(
        name="hillside-seed-organism",
        organ=OrganSystem.CAVITIES,
        role=(
            "Autonomous single-cell hillside living cavity unfolded from WP0 — "
            "a self-regulating body housing a human body."
        ),
        anchors=(wp0,),
        invariants=(
            "All seven physiological organ systems co-develop from the same geometric seed.",
        ),
        children=(skeleton, skin, lungs, vessels, metabolism, nervous),
    )
