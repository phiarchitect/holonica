:navigation: header
:order: 20

=====
Usage
=====

Explore the seven-organ atlas, unfold an exact-rational hillside seed organism, or audit its physiological completeness and gravity drainage invariants on Python 3.13:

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
