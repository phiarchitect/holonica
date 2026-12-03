"""Public package interface for ``phiarchitect.holonica``."""

from __future__ import annotations

from .anatomy import (
    DEFAULT_HABITAT_ENVELOPE,
    ORGAN_ATLAS,
    HomeostaticEnvelope,
    OrganSpec,
    OrganSystem,
    get_organ,
)
from .app import main, run
from .holon import FlowDirection, FlowPort, GeometricAnchor, Holon
from .lexicon import LIVING_LEXICON, GraduationStage, LexiconEntry, entries_by_stage
from .unfold import unfold_hillside_organism

__version__ = "0.1.0"

__all__ = [
    "DEFAULT_HABITAT_ENVELOPE",
    "LIVING_LEXICON",
    "ORGAN_ATLAS",
    "FlowDirection",
    "FlowPort",
    "GeometricAnchor",
    "GraduationStage",
    "HomeostaticEnvelope",
    "Holon",
    "LexiconEntry",
    "OrganSpec",
    "OrganSystem",
    "__version__",
    "entries_by_stage",
    "get_organ",
    "main",
    "run",
    "unfold_hillside_organism",
]
