:navigation: footer
:order: 10
:nav_title: Usage
:excerpt: Python 3.13 CLI commands and verification gates to inspect the seven-organ atlas, lexicon, and exact-rational hillside seed unfolding.
:card_image: _static/diagrams/hillside_unfold.svg

=====
Usage
=====

.. rubric:: Unfold a Seed. Audit Every Organ.

Run the CLI and verification gates on Python 3.13:

.. code-block:: bash

   PYTHONPATH=src python3 -m phiarchitect.holonica atlas
   PYTHONPATH=src python3 -m phiarchitect.holonica lexicon
   PYTHONPATH=src python3 -m phiarchitect.holonica seed --radius 15/2 --slope 1/4
   PYTHONPATH=src python3 -m phiarchitect.holonica audit --json
   PYTHONPATH=src python3 demos/demo.py

Verification gates:

.. code-block:: bash

   PYTHONPATH=src pytest tests
   ruff check src tests demos
   publish build --repo /home/phi/PROJECTS/phiarchitect/holonica --jobs 4 --json
