# Research: sources/graphics/wayland/doc/book/images/content-updates/simple-desynchronized.drawio

Source group: `group-022245-96af9ae8916c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/doc/book/images/content-updates/content-updates.drawio`

- **Purpose:** Master diagram for the Wayland “content updates” model, combining rules plus multiple walkthroughs (simple desync/sync, complex synchronized subsurface cases, sync→desync transitions).
- **Important symbols/configuration:**  
  `mxfile` version `29.0.3`; one large diagram (`name="complex gitflow"`).  
  Rule block defines CU/SCU/DCU behavior, DAG formation, candidate selection, constraint gating, atomic apply, and sync→desync conversion rules.  
  Visual legend maps shapes/colors: orange surface-state boxes, green/blue numbered CUs, red dashed constraint badges (`B`, also `F`/`T` in legend), open-arrow dependency edges, magenta dashed polygons for candidate DAG/grouped scope.
- **Dependencies:** Draw.io XML schema (`mxGraphModel`, `mxCell`), Draw.io renderer compatibility, and documentation image export tooling (outside this file).
- **Integration role:** Canonical source artifact for book figures and conceptual correctness of the content-update scheduling/application algorithm.
- **Risks:** Very dense single-canvas file, hard to diff/review; many opaque auto-generated IDs; typo noise in prose (`constrain`, `atomitcally`) can propagate to published docs; semantic mistakes are easy during manual shape edits.
- **Study notes:** Start from the embedded “Rules (0–9)” block, then trace scenario panels in order; use the legend group near the top-right to decode color/symbol meaning before reading dependencies.

## `sources/graphics/wayland/doc/book/images/content-updates/simple-desynchronized.drawio`

- **Purpose:** Step-by-step 6-state sequence of the simple desynchronized path.
- **Important symbols/configuration:**  
  `mxfile` version `29.0.3`, `pages="6"` (`state 1` … `state 6`).  
  Introduces DCU `1`, then constrained CU `2` (`B`), then dependent CU `3` (`3 -> 2`), then final collapse/application where T1 shows `2, 3`.
- **Dependencies:** Same Draw.io XML object model and renderer; shared symbol language from the master diagram.
- **Integration role:** Focused teaching artifact for one execution path; likely used where the large master diagram would be too complex.
- **Risks:** No inline explanatory prose in this file; interpretation depends on external legend/rules; page-level state sequencing can be broken by accidental page reorder.
- **Study notes:** Read by page order and track only T1 queue evolution plus constraint clearing; compare with the matching “Simple Desynchronized Case” panel in `content-updates.drawio`.

## `sources/graphics/wayland/doc/book/images/content-updates/simple-synchronized.drawio`

- **Purpose:** 5-state sequence for synchronized behavior and later apply of a reachable DAG.
- **Important symbols/configuration:**  
  `mxfile` version `29.0.3`, `pages="5"` (`state 1` … `state 5`).  
  Shows SCU chain/dependencies (`2 -> 1`, `3 -> 2`) and T1 DCU `4` depending into that chain (`4 -> 3`), then applied/condensed state labels (`1`, `2,3`, `4`).
- **Dependencies:** Draw.io schema/renderer; shared semantics with master rules.
- **Integration role:** Companion to simple-desync sequence; isolates synchronized dependency formation without subsurface complexity.
- **Risks:** Meaning of green vs blue nodes is implicit; if colors/styles drift, SCU/DCU distinction may become ambiguous in published docs.
- **Study notes:** Treat this as the minimal example for “dependency on previous queue CU” and “dependency on child last SCU when unreachable.”

## `sources/graphics/wayland/doc/book/images/content-updates/sync-subsurf-case1.drawio`

- **Purpose:** 5-state walkthrough of “Complex Synchronized Subsurface Case 1.”
- **Important symbols/configuration:**  
  `mxfile` version `26.1.1` (older than other files), `pages="5"`.  
  Multi-node DAG with numbered CUs (`1..8`), constraints (`B`) on specific nodes, and two key desync candidates (`1` and `6`) evolving across states toward final applied grouping.
- **Dependencies:** Draw.io XML + renderer; version mismatch (`26.1.1` vs `29.0.3`) may affect styling fidelity when edited in newer clients.
- **Integration role:** Detailed subsurface-specific scenario backing the larger conceptual doc set.
- **Risks:** Cross-version editing/render drift; repeated dense grouped geometry with minimal textual annotation; easy to break dependency arrows while moving grouped objects.
- **Study notes:** Analyze state deltas, not absolute geometry: identify constrained node first, then see which candidate DAG becomes constraint-free and therefore applicable.

