"""Evolving architectural lexicon translating drafting silos into living systems language."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

__all__ = [
    "LIVING_LEXICON",
    "GraduationStage",
    "LexiconEntry",
    "entries_by_stage",
]


class GraduationStage(StrEnum):
    """Maturity stage of a theoretical concept along the Graduation Bridge to ``fabrica``."""

    SPECULATIVE = "speculative"
    PROTOTYPED = "prototyped"
    GRADUATED_TO_FABRICA = "graduated-to-fabrica"


@dataclass(frozen=True, slots=True)
class LexiconEntry:
    """Single conceptual term in the evolving living-architecture language.

    Attributes:
        term: Canonical term adopted in ``holonica`` prompts, models, and analyses.
        replaces_drafting_term: Conventional CAD/BIM or trade term this concept reframes.
        lineage: Intellectual or mathematical root (e.g. Koestler, Engelbart, Geometor).
        definition: Precise architectural and systems meaning.
        stage: Current maturity along the Graduation Bridge toward ``phiarchitect/fabrica``.
    """

    term: str
    replaces_drafting_term: str
    lineage: str
    definition: str
    stage: GraduationStage = GraduationStage.PROTOTYPED


LIVING_LEXICON: tuple[LexiconEntry, ...] = (
    LexiconEntry(
        term="Regulating Seed",
        replaces_drafting_term="Floor plan / CAD grid",
        lineage="Geometor (straightedge & compass) + Mount Angel WP #4",
        definition=(
            "An exact rational or symbolic geometric DAG from which structural ribs, "
            "envelope apertures, and service slopes unfold together."
        ),
        stage=GraduationStage.GRADUATED_TO_FABRICA,
    ),
    LexiconEntry(
        term="Holon",
        replaces_drafting_term="Block / Revit family / isolated detail",
        lineage="Arthur Koestler (The Ghost in the Machine, 1967)",
        definition=(
            "A Janus-faced architectural sub-whole maintaining local homeostasis inward "
            "while integrating into larger assemblies through typed FlowPorts outward."
        ),
        stage=GraduationStage.PROTOTYPED,
    ),
    LexiconEntry(
        term="Flow Port",
        replaces_drafting_term="MEP stub-out / trade handoff note",
        lineage="Koestler Janus boundary + Engelbart [1a17]",
        definition=(
            "A typed boundary interface carrying fluid, air, energy, or telemetry with "
            "exact rational elevation and conservation invariants."
        ),
        stage=GraduationStage.PROTOTYPED,
    ),
    LexiconEntry(
        term="Skin & Skeleton",
        replaces_drafting_term="Wall type / roof layer stack",
        lineage="Physiological architecture + D'Arcy Thompson",
        definition=(
            "Co-developed structural load paths and unbroken selective thermal, moisture, "
            "and solar-aperture membranes."
        ),
        stage=GraduationStage.SPECULATIVE,
    ),
    LexiconEntry(
        term="Lungs",
        replaces_drafting_term="HVAC ductwork & mechanical plenum",
        lineage="Homeostatic physiology",
        definition=(
            "Low-velocity buoyant respiratory pathways uniting fresh-air tempering, "
            "enthalpy recovery, pressure gradients, and acoustic calm."
        ),
        stage=GraduationStage.SPECULATIVE,
    ),
    LexiconEntry(
        term="Vessels",
        replaces_drafting_term="Plumbing chase / wet wall",
        lineage="Circulatory & excretory physiology",
        definition=(
            "Coupled fluid inflow and downhill gravity-drainage networks co-unfolded with "
            "terrain slope and freeze-protected thermal zones."
        ),
        stage=GraduationStage.PROTOTYPED,
    ),
    LexiconEntry(
        term="Metabolism",
        replaces_drafting_term="Electrical panel / mechanical closet",
        lineage="Ecological energetics & homeostasis",
        definition=(
            "Unified solar capture, thermal-mass flywheel, energy storage, and short-run "
            "distribution balancing diurnal and seasonal loads."
        ),
        stage=GraduationStage.SPECULATIVE,
    ),
    LexiconEntry(
        term="Nervous System",
        replaces_drafting_term="BMS / thermostat & switches",
        lineage="Cybernetics + Engelbart H-LAM/T",
        definition=(
            "Distributed sensing, local telemetry, and closed-loop actuation with human "
            "observability and direct manual override."
        ),
        stage=GraduationStage.SPECULATIVE,
    ),
    LexiconEntry(
        term="Cavity",
        replaces_drafting_term="Room / corridor",
        lineage="Bodies living in bodies + Engelbart [1a17]",
        definition=(
            "A protected interior microclimate shaped around human ergonomics, daylight "
            "reach, acoustic poise, and frictionless daily activity flows."
        ),
        stage=GraduationStage.PROTOTYPED,
    ),
)


def entries_by_stage(stage: GraduationStage) -> list[LexiconEntry]:
    """Filter the living lexicon by Graduation Bridge maturity stage.

    Args:
        stage: Target :class:`GraduationStage` value.

    Returns:
        List of matching :class:`LexiconEntry` records.
    """
    return [entry for entry in LIVING_LEXICON if entry.stage is stage]
