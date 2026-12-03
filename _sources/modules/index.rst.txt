:navigation: header
:order: 90

=======
Modules
=======

API summary for ``phiarchitect.holonica``:

- :mod:`phiarchitect.holonica` — Public package interface exporting ``__version__``, organ systems, holon primitives, unfolding seeds, and CLI runner.
- :mod:`phiarchitect.holonica.anatomy` — Seven-organ physiological taxonomy (:class:`~phiarchitect.holonica.anatomy.OrganSystem`, :class:`~phiarchitect.holonica.anatomy.OrganSpec`, :class:`~phiarchitect.holonica.anatomy.HomeostaticEnvelope`, :data:`~phiarchitect.holonica.anatomy.ORGAN_ATLAS`).
- :mod:`phiarchitect.holonica.holon` — Recursive holarchic composition (:class:`~phiarchitect.holonica.holon.Holon`, :class:`~phiarchitect.holonica.holon.GeometricAnchor`, :class:`~phiarchitect.holonica.holon.FlowPort`, :class:`~phiarchitect.holonica.holon.FlowDirection`).
- :mod:`phiarchitect.holonica.lexicon` — Evolving living-architecture lexicon (:data:`~phiarchitect.holonica.lexicon.LIVING_LEXICON`, :class:`~phiarchitect.holonica.lexicon.LexiconEntry`, :class:`~phiarchitect.holonica.lexicon.GraduationStage`, :func:`~phiarchitect.holonica.lexicon.entries_by_stage`).
- :mod:`phiarchitect.holonica.unfold` — Exact-rational straightedge-and-compass seed unfolding (:func:`~phiarchitect.holonica.unfold.unfold_hillside_organism`).
- :mod:`phiarchitect.holonica.app` — Command-line parser (:func:`~phiarchitect.holonica.app.build_parser`), runner (:func:`~phiarchitect.holonica.app.run`), and entry point (:func:`~phiarchitect.holonica.app.main`).
