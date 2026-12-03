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
from .unfold import unfold_hillside_organism

__version__ = "0.1.0"

__all__ = [
    "DEFAULT_HABITAT_ENVELOPE",
    "ORGAN_ATLAS",
    "FlowDirection",
    "FlowPort",
    "GeometricAnchor",
    "HomeostaticEnvelope",
    "Holon",
    "OrganSpec",
    "OrganSystem",
    "__version__",
    "get_organ",
    "main",
    "run",
    "unfold_hillside_organism",
]
