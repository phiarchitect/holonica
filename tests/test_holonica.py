"""Baseline verification tests for ``phiarchitect.holonica``."""

from __future__ import annotations

import json
from fractions import Fraction

import pytest

import phiarchitect.holonica as pkg
from phiarchitect.holonica import (
    LIVING_LEXICON,
    ORGAN_ATLAS,
    FlowDirection,
    FlowPort,
    GraduationStage,
    Holon,
    OrganSystem,
    entries_by_stage,
    get_organ,
    unfold_hillside_organism,
)


def test_version_and_atlas() -> None:
    """Package exposes semantic version and all seven physiological organ systems."""
    assert pkg.__version__ == "0.1.0"
    assert len(ORGAN_ATLAS) == 7
    assert get_organ("vessels").primary_medium == "fluid"
    assert get_organ(OrganSystem.NERVOUS).primary_medium == "information"


def test_unfold_hillside_organism_is_homeostatic_whole() -> None:
    """Canonical hillside seed unfolds all seven organs with valid exact-rational drains."""
    organism = unfold_hillside_organism(
        base_radius_m=Fraction(15, 2),
        slope_ratio=Fraction(1, 4),
    )
    report = organism.audit()
    assert report["is_homeostatic_whole"] is True
    assert report["missing_organs"] == []
    assert report["gravity_drain_violations"] == []
    assert report["holon_count"] == 7


def test_gravity_drain_violation_detected() -> None:
    """Uphill gravity drainage is rejected deterministically using exact rationals."""
    bad_vessels = Holon(
        name="broken-vascular-core",
        organ=OrganSystem.VESSELS,
        role="Test fixture with uphill drain",
        ports=(
            FlowPort(
                name="sink-in",
                medium="greywater",
                direction=FlowDirection.INFLOW,
                elevation_m=Fraction(0, 1),
                requires_gravity_drain=True,
            ),
            FlowPort(
                name="uphill-out",
                medium="greywater",
                direction=FlowDirection.OUTFLOW,
                elevation_m=Fraction(1, 2),
                requires_gravity_drain=True,
            ),
        ),
    )
    violations = bad_vessels.validate_gravity_drains()
    assert len(violations) == 1
    assert "greywater" in violations[0]
    assert bad_vessels.audit()["is_homeostatic_whole"] is False


def test_unfold_rejects_invalid_geometry_parameters() -> None:
    """Unfolding rejects non-positive radius or negative slope."""
    with pytest.raises(ValueError):
        unfold_hillside_organism(base_radius_m=Fraction(0, 1))
    with pytest.raises(ValueError):
        unfold_hillside_organism(slope_ratio=Fraction(-1, 5))


def test_cli_atlas_seed_and_audit(capsys: pytest.CaptureFixture[str]) -> None:
    """CLI emits valid JSON for atlas, seed, and audit subcommands."""
    assert pkg.run(["atlas", "--json"]) == 0
    atlas = json.loads(capsys.readouterr().out)
    assert len(atlas) == 7

    assert pkg.run(["seed", "--radius", "8", "--slope", "1/4", "--json"]) == 0
    nodes = json.loads(capsys.readouterr().out)
    assert nodes[0]["name"] == "hillside-seed-organism"

    assert pkg.run(["audit", "--json"]) == 0
    audit = json.loads(capsys.readouterr().out)
    assert audit["is_homeostatic_whole"] is True

    assert pkg.run(["lexicon", "--json"]) == 0
    lexicon = json.loads(capsys.readouterr().out)
    assert len(lexicon) == len(LIVING_LEXICON)
    assert any(
        entry.term == "Regulating Seed"
        for entry in entries_by_stage(GraduationStage.GRADUATED_TO_FABRICA)
    )
