"""Physiological organ-system taxonomy for living architecture ("bodies living in bodies")."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from fractions import Fraction

__all__ = [
    "DEFAULT_HABITAT_ENVELOPE",
    "ORGAN_ATLAS",
    "HomeostaticEnvelope",
    "OrganSpec",
    "OrganSystem",
    "get_organ",
]


class OrganSystem(StrEnum):
    """Seven coupled physiological organ systems of a homeostatic building organism."""

    SKELETON = "skeleton"
    SKIN = "skin"
    LUNGS = "lungs"
    VESSELS = "vessels"
    METABOLISM = "metabolism"
    NERVOUS = "nervous"
    CAVITIES = "cavities"


@dataclass(frozen=True, slots=True)
class OrganSpec:
    """Canonical specification of an architectural organ system.

    Attributes:
        system: Enumerated :class:`OrganSystem` key.
        biological_analogue: Living-body physiological counterpart.
        architectural_role: Primary building function fulfilled by this system.
        primary_medium: Physical quantity or flow governed (load, heat, air, fluid, signal, life).
        invariants: Topological and geometric laws that must remain unbroken during unfolding.
    """

    system: OrganSystem
    biological_analogue: str
    architectural_role: str
    primary_medium: str
    invariants: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class HomeostaticEnvelope:
    """Internal environmental band maintained by a building body for an inhabitant body.

    Attributes:
        temp_c_min: Minimum comfortable operative air temperature in degrees Celsius.
        temp_c_max: Maximum comfortable operative air temperature in degrees Celsius.
        max_co2_ppm: Upper carbon-dioxide ceiling in parts per million for fresh-air homeostasis.
        rh_percent_min: Minimum relative humidity percentage.
        rh_percent_max: Maximum relative humidity percentage.
        min_daylight_factor_percent: Minimum exact rational daylight factor in primary cavities.
    """

    temp_c_min: Fraction
    temp_c_max: Fraction
    max_co2_ppm: int
    rh_percent_min: int
    rh_percent_max: int
    min_daylight_factor_percent: Fraction


DEFAULT_HABITAT_ENVELOPE = HomeostaticEnvelope(
    temp_c_min=Fraction(19, 1),
    temp_c_max=Fraction(24, 1),
    max_co2_ppm=800,
    rh_percent_min=35,
    rh_percent_max=60,
    min_daylight_factor_percent=Fraction(2, 1),
)


ORGAN_ATLAS: dict[OrganSystem, OrganSpec] = {
    OrganSystem.SKELETON: OrganSpec(
        system=OrganSystem.SKELETON,
        biological_analogue="Musculoskeletal frame",
        architectural_role="Primary compression/tension ribs, load paths, and earth anchorage.",
        primary_medium="force",
        invariants=(
            "Continuous gravity and lateral load path from crown to terrain.",
            "Structural chases co-unfold with vascular and respiratory trunks.",
        ),
    ),
    OrganSystem.SKIN: OrganSpec(
        system=OrganSystem.SKIN,
        biological_analogue="Integument & selective membrane",
        architectural_role="Weather, vapor, thermal, and adaptive solar-aperture boundary.",
        primary_medium="radiation-and-moisture",
        invariants=(
            "Unbroken thermal and air-tightness membrane enclosing conditioned cavities.",
            "Daylight apertures tuned to reject summer glare while admitting winter gain.",
        ),
    ),
    OrganSystem.LUNGS: OrganSpec(
        system=OrganSystem.LUNGS,
        biological_analogue="Respiratory tract & alveoli",
        architectural_role="Fresh-air intake, filtration, heat/enthalpy recovery, and stack flow.",
        primary_medium="air",
        invariants=(
            "Continuous pressure gradient from clean supply zones to wet exhaust zones.",
            "Low-velocity acoustic quietness across primary breathing plenums.",
        ),
    ),
    OrganSystem.VESSELS: OrganSpec(
        system=OrganSystem.VESSELS,
        biological_analogue="Circulatory & excretory vasculature",
        architectural_role=(
            "Fluids in and out: potable supply, rainwater capture, hydronic loops, "
            "and grey/blackwater drainage."
        ),
        primary_medium="fluid",
        invariants=(
            "Gravity-driven waste and storm drains descend monotonically toward outfall.",
            "Pressurized water runs stay inside the freeze-protected thermal envelope.",
        ),
    ),
    OrganSystem.METABOLISM: OrganSpec(
        system=OrganSystem.METABOLISM,
        biological_analogue="Energy capture, storage & thermoregulation",
        architectural_role=(
            "Solar harvesting, thermal mass flywheel, DC/AC distribution, and heat pumps."
        ),
        primary_medium="energy",
        invariants=(
            "Thermal storage mass couples directly to solar-lit floors or hydronic loops.",
            "High-current energy paths remain short between capture, storage, and loads.",
        ),
    ),
    OrganSystem.NERVOUS: OrganSpec(
        system=OrganSystem.NERVOUS,
        biological_analogue="Central & autonomic nervous system",
        architectural_role=(
            "Sensing, telemetry, and homeostatic actuation (temperature, CO2, humidity, "
            "light, leaks, dampers, shades, valves)."
        ),
        primary_medium="information",
        invariants=(
            "Every critical flow and microclimate exposes local sensing and manual override.",
            "Low-voltage spine routes cleanly alongside maintenance-accessible chases.",
        ),
    ),
    OrganSystem.CAVITIES: OrganSpec(
        system=OrganSystem.CAVITIES,
        biological_analogue="Protected internal body cavities",
        architectural_role="Habitable interior volumes shaped for human movement, rest, and craft.",
        primary_medium="inhabitation",
        invariants=(
            "Every occupied cavity connects cleanly to daylight, fresh air, and safe egress.",
            "Occupant activity sequences remain free of circulation bottlenecks.",
        ),
    ),
}


def get_organ(system: OrganSystem | str) -> OrganSpec:
    """Retrieve the canonical :class:`OrganSpec` for a physiological system.

    Args:
        system: An :class:`OrganSystem` member or its lowercase string slug.

    Returns:
        Matching :class:`OrganSpec` entry from :data:`ORGAN_ATLAS`.
    """
    key = system if isinstance(system, OrganSystem) else OrganSystem(system.strip().lower())
    return ORGAN_ATLAS[key]
