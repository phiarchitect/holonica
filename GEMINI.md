# phi ARCHITECT • `holonica` (`phiarchitect/holonica`)

Experimental, speculative, sci-fi-inflected **living architecture** — *"bodies living in bodies,"* homeostatic organ systems, holarchic composition, and straightedge-and-compass algorithmic unfolding.

---

## 1. Repository Identity & Sibling Split

- **Organization**: `phiarchitect` (`phi ARCHITECT`)
- **Package**: `phiarchitect.holonica` (`src/phiarchitect/holonica/`)
- **Archetype**: `code` (Speculative living-architecture laboratory + exact-rational compositional engine)
- **Sibling Venture**: [`phiarchitect/fabrica`](file:///home/phi/PROJECTS/phiarchitect/fabrica/GEMINI.md) — grounded, buildable AI architecture integrated into today's standard construction trades, codes, IngeTrazo BIM/IFC, and FreeCAD fabrication.
- **Scope Boundary**: `holonica` is intentionally **free from conventional construction constraints** (standard lumber, sheet-metal ductwork, siloed CSI trades) so we can explore architectural organisms from first principles — physics, homeostasis, morphogenesis, and exact geometry. Mature ideas proven here graduate into `fabrica` over time.

---

## 2. Key Modules & Paths

- `src/phiarchitect/holonica/anatomy.py` — Canonical seven-organ physiological taxonomy (`OrganSystem`: `SKELETON`, `SKIN`, `LUNGS`, `VESSELS`, `METABOLISM`, `NERVOUS`, `CAVITIES`), `OrganSpec`, `HomeostaticEnvelope`, and `ORGAN_ATLAS`.
- `src/phiarchitect/holonica/holon.py` — Holarchic whole-part compositional engine (`Holon`, `GeometricAnchor`, `FlowPort`, `FlowDirection`), organ completeness checks, and exact-rational gravity drainage validation.
- `src/phiarchitect/holonica/unfold.py` — Straightedge-and-compass exact-rational seed unfolding (`unfold_hillside_organism`) anchored at Working Point `WP0`.
- `src/phiarchitect/holonica/app.py` — `holonica` CLI (`atlas`, `seed`, `audit`, `--json`).
- `docsrc/` — Sphinx Foundation documentation site, physiological anatomy atlas (`docsrc/anatomy/`), glossary, demos, and project log.
- `demos/demo.py` — Unfolds the canonical 7-organ autonomous hillside seed organism and audits its physiological completeness and gravity flows.

---

## 3. Architectural & Mathematical Guardrails

1. **Exact Symbolic & Rational Precision**:
   - Keep regulating seeds, anchors, slopes, and elevation checks exact (`fractions.Fraction`, escalating to `SymPy` / `geometor.model` when algebraic radicals enter) — zero `float` drift inside geometric seed definitions.
   - Every Python module begins with a module docstring followed immediately by `from __future__ import annotations`, built-in generic types, Google-style docstrings, and an explicit `__all__`.
2. **Co-Development Over Retrofitting**:
   - Never treat structure, envelope, air, water, energy, and sensing as disconnected layers bolted together afterward; every unfolding rule should co-develop anchors and flow ports from the same regulating seed.
3. **Strict Write Boundary**:
   - Do not modify `geometor/model`, `geometor/explorer`, `phi-WORKS/ingetrazo`, `photon-platform/publish`, or sibling `phiarchitect/fabrica` unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
PYTHONPATH=src pytest tests
ruff check src tests demos
publish build --repo /home/phi/PROJECTS/phiarchitect/holonica --jobs 4 --json
```
