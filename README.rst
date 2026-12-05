.. image:: docsrc/_static/medallion.svg
   :alt: Holonica — Seven-Holon Living Architecture Medallion
   :width: 128px
   :align: right

phi ARCHITECT • holonica
========================

**Visit the Online Documentation:** https://phiarchitect.github.io/holonica/

**Experimental, speculative, sci-fi-inflected living architecture — "bodies living in bodies," homeostatic organ systems, holarchic composition, and straightedge-and-compass algorithmic unfolding.**

Mission
-------

Buildings have long been evolving toward organisms: they breathe air, move fluids in and out, harvest and store energy, sense their own microclimates, and shelter living human bodies inside steady internal environments. ``phiarchitect/holonica`` takes that trajectory seriously from first principles — unconstrained by conventional framing schedules, sheet-metal ductwork, or isolated trade silos.

Rooted in Arthur Koestler's concept of the **holon** (a self-contained whole that is simultaneously part of a larger whole), Douglas Engelbart's Neo-Whorfian vision of automated symbol manipulation (``photon-platform/engelbart``), and exact constructive geometry (``geometor``), ``holonica`` treats a building as a **compositional, homeostatic organism** unfolded algorithmically from a regulating straightedge-and-compass seed.

Sibling Ventures
----------------

- **``phiarchitect/holonica`` (this repository)** — Experimental living architecture: *"bodies living in bodies,"* seven physiological organ systems, holarchic composition, and straightedge-and-compass unfolding.
- **``phiarchitect/fabrica``** — Grounded AI architecture integrated into modern construction trades, codes, IngeTrazo BIM/IFC, and FreeCAD fabrication — the **graduation target** for mature concepts proven here.

Repository Contents
-------------------

- ``src/phiarchitect/holonica/`` — Core Python 3.13 physiological organ atlas, holarchic composition engine, exact-rational unfolding seed, and CLI.
- ``docsrc/`` — Sphinx Foundation documentation site compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``tests/`` & ``demos/`` — Automated verification suite and runnable autonomous hillside organism demo.

Local Build & Verification
--------------------------

.. code-block:: bash

   PYTHONPATH=src pytest tests
   ruff check src tests demos
   publish build --repo /home/phi/PROJECTS/phiarchitect/holonica --jobs 4 --json
