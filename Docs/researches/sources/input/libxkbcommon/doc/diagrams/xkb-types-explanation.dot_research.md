# Research: sources/input/libxkbcommon/doc/diagrams/xkb-types-explanation.dot

Source group: `group-022729-498df81b4c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/doc/diagrams/xkb-configuration.dot`

**Purpose**
- Graphviz diagram of the high-level XKB configuration pipeline: user-facing `RMLVO` input is resolved into component-level `KcCGST`, then assembled into a complete keymap.

**Important Symbols / Configuration**
- Pipeline nodes:
  - `RMLVO` (Rules, Model, Layout, Variant, Options)
  - `RMLVO_resolution` (rules-based resolution step)
  - `KcCGST` (Keycodes, Compat, Geometry, Symbols, Types)
  - `KcCGST_resolution` (component assembly)
  - `Keymap` (final server config)
- Embedded layout database table with ports: `rules`, `keycodes`, `compat`, `geometry`, `symbols`, `types`.
- Documentation links via `href="@ref ..."` indicate this diagram is tightly coupled to Doxygen/Sphinx-like cross-references.
- Visual semantics:
  - Blue bold edges = main transformation flow.
  - Dim grey edges = data dependency links to/from database entries.
  - `constraint=false` on side edges avoids disturbing main rank flow.

**Dependencies**
- Graphviz DOT/HTML-like labels.
- Doc reference anchors (`@ref RMLVO-intro`, `config-*` pages).
- XKB domain model terminology.

**Integration Role**
- Serves as conceptual map for docs: explains how user config maps to internal keymap components and where files in the layout DB participate.

**Risks**
- `geometry` is shown in DB but excluded from active side-dependency edges, which may confuse readers about whether geometry is used.
- If `@ref` anchors are renamed, diagram links silently degrade.
- Terminology density (`RMLVO`, `KcCGST`) is high; onboarding risk without nearby legend.

**Study Notes**
- Read this diagram as two layers: linear process path + side-loaded DB sources.
- Key learning: resolution happens twice (RMLVO-to-components, then components-to-keymap), not in one step.

---

## FILE: `sources/input/libxkbcommon/doc/diagrams/xkb-keymap-components.dot`

**Purpose**
- Diagram showing how database sections feed the server and how the server exports a complete `xkb_keymap` to clients.

**Important Symbols / Configuration**
- Entities: `database`, `server`, `client`.
- Database ports mapped to XKB sections:
  - `xkb_keycodes`, `xkb_compat`, `xkb_symbols`, `xkb_types`
  - plus `rules` for `RMLVO` input to server.
- Server→client edge label explicitly defines complete keymap composition as a sum of four sections (no geometry in that composition string).

**Dependencies**
- Graphviz DOT with HTML table labels and per-edge `labelhref`.
- Doc anchors like `the-xkb_keymap-block`, `the-xkb_symbols-section`, `RMLVO-intro`.

**Integration Role**
- Bridges conceptual runtime split:
  - Server resolves/owns configuration.
  - Client receives compiled full keymap, not loose section files.
- Complements `xkb-configuration.dot` by focusing on producer/consumer boundaries.

**Risks**
- Geometry appears in DB table but is not connected; may imply deprecation/optionality without explicit note.
- Hardcoded composition text can drift from implementation if format changes.

**Study Notes**
- Useful for understanding API expectations: clients should treat keymap as consolidated artifact.
- Compare with previous diagram to align “resolution pipeline” vs “deployment topology.”

---

## FILE: `sources/input/libxkbcommon/doc/diagrams/xkb-types-explanation.dot`

**Purpose**
- Detailed flow diagram for key type processing: modifiers filtering, level selection, consumed modifiers, symbol lookup, and final keysym transformations.

**Important Symbols / Configuration**
- Input/state nodes:
  - `active_modifiers`
  - `key_type` table fields: `modifiers`, `map`, `preserve`
  - `symbols_table`
- Processing steps:
  - `modifiers_filter` → `filtered_modifiers`
  - `level_match` → `shift_level`
  - `symbols_table_lookup` → `keysym_pre_transformation`
  - `consume_modifiers` → `consumed_modifiers`
  - `keysyms_transformations` → `keysym_post_transformation`
- Critical semantic split:
  - One branch chooses level/symbol.
  - Parallel branch computes consumed modifiers, then feeds transformations.

**Dependencies**
- Graphviz DOT + HTML table node.
- API/doc anchors (`xkb_state_mod_index_is_active`, `key-type-map`, `consumed-modifiers`, `keysym-transformations`).

**Integration Role**
- Explains core keyboard interpretation algorithm details underpinning runtime key event translation.
- Connects static key type definitions with dynamic state (`active_modifiers`) and output keysym behavior.

**Risks**
- Non-trivial logic may be oversimplified visually (exact matching/defaulting nuances, transformation ordering).
- Commented-out block referencing `xkb_compat` hints at possible doc evolution or unresolved narrative.
- If consume/preserve semantics are misunderstood, downstream shortcut handling bugs are likely.

**Study Notes**
- Treat `key_type` as policy object controlling both level selection and modifier consumption.
- Important mental model: “raw keysym” is not final output; transformations depend on consumed modifiers and post-lookup rules.

