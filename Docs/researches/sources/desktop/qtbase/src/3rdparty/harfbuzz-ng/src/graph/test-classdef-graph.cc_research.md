# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/test-classdef-graph.cc

Source group: `group-013993-aba8e84f6fe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/classdef-graph.hh`
- **Purpose:** Graph-aware wrappers for OpenType `ClassDef` tables (formats 1/2), plus utilities to serialize/attach new class definitions and estimate ClassDef/Coverage growth during subtable splitting.
- **Important symbols/configuration:** `ClassDefFormat1::sanitize`, `ClassDefFormat2::sanitize`, `ClassDef::add_class_def`, `ClassDef::make_class_def`, `class_def_size_estimator_t`; compile gate `HB_NO_BEYOND_64K` excludes format 3/4 handling.
- **Dependencies:** `graph.hh`, `hb-ot-layout-common.hh`, HarfBuzz containers (`hb_set_t`, `hb_hashmap_t`), serializer APIs.
- **Integration role:** Used by GPOS PairPos format-2 splitting logic to rebuild/resize `classDef1` and estimate whether resulting subtables exceed 16-bit offset limits.
- **Risks:** Size estimation depends on accurate per-class glyph/range accounting; ownership transfer of serialized buffers must stay aligned with `graph.add_buffer`; no beyond-64k ClassDef support.
- **Study notes:** Estimator incrementally tracks included classes/glyphs and picks min(format1, format2) for both ClassDef and Coverage, mirroring serializer behavior.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/coverage-graph.hh`
- **Purpose:** Graph-safe sanitize/clone/filter/rebuild utilities for Coverage tables.
- **Important symbols/configuration:** overloaded `graph::sanitize(...)` for coverage formats 1/2, `Coverage::clone_coverage`, `add_coverage`, `filter_coverage`, `make_coverage`, `sanitize`.
- **Dependencies:** `graph.hh`, OT Coverage definitions, iterator pipeline helpers (`hb_zip`, `hb_filter`, `hb_map_retains_sorting`).
- **Integration role:** Core helper used by split implementations (PairPos, MarkBasePos, Ligature) when slicing or shrinking subtables by index ranges.
- **Risks:** `max_size` heuristics (`coverage_size*2+100` etc.) can fail if underestimated; unsupported formats 3/4; mutating shared coverage without remap can duplicate unexpectedly upstream.
- **Study notes:** `filter_coverage` rewrites in place; `clone_coverage` allocates a new node and links it into parent at explicit offset position.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/graph.hh`
- **Purpose:** Central mutable graph model over serialized OpenType objects, with topology, parent tracking, dedup/duplication, subgraph isolation, distance-based ordering, and space assignment for overflow mitigation.
- **Important symbols/configuration:** `graph_t::vertex_t`, `ordering_`, `update_parents`, `update_distances`, `sort_shortest_distance`, `assign_spaces`, `isolate_subgraph`, `duplicate(...)`, `move_child`, `move_children`, `as_table/as_mutable_table`, `HB_REPACKER_MAX_VERTICES`, `HB_REPACKER_MAX_SPACES`.
- **Dependencies:** HarfBuzz core containers/iterators/priority queue/serialize object model.
- **Integration role:** Foundation for all repacker transforms; higher-level GSUB/GPOS split/promote code manipulates tables through this API.
- **Risks:** Correctness depends on parent edge bookkeeping consistency; virtual-edge semantics affect duplication safety; graph cycles or orphan nodes break sort/packing assumptions.
- **Study notes:** Ordering is reverse-serialization-oriented; distance metric includes object size and space penalties; mutation methods mark parent/distance/position caches invalid.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/gsubgpos-context.cc`
- **Purpose:** Runtime context initialization for GSUB/GPOS graph operations and helper node allocation.
- **Important symbols/configuration:** `gsubgpos_graph_context_t` ctor, `create_node`, `num_non_ext_subtables`.
- **Dependencies:** `gsubgpos-graph.hh`, `GSTAR` lookup discovery.
- **Integration role:** Entry point for table-specific transformations; discovers lookup list and lookup nodes once, then reused by split/extension code.
- **Risks:** Non-GSUB/GPOS tags leave context mostly inert; failure to register allocated buffer would leak without current fallback free.
- **Study notes:** `create_node` allocates zeroed memory and hands lifetime to graph buffer registry.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/gsubgpos-context.hh`
- **Purpose:** Declaration of shared mutable context passed through GSUB/GPOS graph rewrites.
- **Important symbols/configuration:** fields `table_tag`, `graph`, `lookup_list_index`, `lookups`, `subtable_to_extension`, `split_subtables`; `create_node`; `add_buffer`.
- **Dependencies:** `graph.hh`, `hb-ot-layout-gsubgpos.hh`.
- **Integration role:** Carries cross-operation caches/maps (existing extension wrappers, prior split results) to avoid duplicate work and keep graph updates coherent.
- **Risks:** Cache invalidation is manual; pointer values in `lookups` depend on node `head` stability and must be updated after reallocations (handled in lookup code).
- **Study notes:** `num_non_ext_subtables` is private internal metric, likely used by overflow policy logic elsewhere.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/gsubgpos-graph.hh`
- **Purpose:** GSUB/GPOS-specific graph table wrappers and lookup-level transformations: extension promotion and subtable splitting orchestration.
- **Important symbols/configuration:** `ExtensionFormat1<T>`, `Lookup::make_extension`, `Lookup::split_subtables_if_needed`, `add_sub_tables`, `create_extension_subtable`, `make_subtable_extension`, `LookupList<T>`, `GSTAR`.
- **Dependencies:** `graph.hh`, GSUB/GPOS OT headers, context, and subtype split helpers (`pairpos-graph.hh`, `markbasepos-graph.hh`, `ligature-graph.hh`).
- **Integration role:** High-level dispatcher selecting supported lookup types (GPOS Pair/MarkBase, GSUB Ligature), invoking subtype splitters, and rewriting lookup arrays/links.
- **Risks:** Reallocation of lookup node requires map pointer refresh; link position shifts must remain exact; unsupported lookup types silently bypass split.
- **Study notes:** Extension dedup via `subtable_to_extension` prevents multiple wrappers for same subtable.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/ligature-graph.hh`
- **Purpose:** Ligature substitution graph wrappers with split logic for GSUB LigatureSubst format 1.
- **Important symbols/configuration:** `LigatureSet`, `LigatureSubstFormat1::split_subtables`, `compute_split_points`, `clone_range`, `shrink`, virtual-link helpers (`add_virtual_link`, `clear_virtual_links`), `LigatureSubst`.
- **Dependencies:** `graph.hh`, GSUB ligature OT headers, coverage helper.
- **Integration role:** Handles overflow mitigation by slicing ligature sets/ligatures and rebuilding matching coverage while preserving dependencies via real+virtual links.
- **Risks:** Complex index math (ligature indices vs link positions) is error-prone; virtual link cleanup/re-attachment is critical to avoid unwanted coverage duplication/orphaning.
- **Study notes:** Split heuristic assumes coverage packs last for this format, so coverage-offset pressure drives split points.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/markbasepos-graph.hh`
- **Purpose:** MarkBase positioning (GPOS) graph wrappers and class-range split mechanics.
- **Important symbols/configuration:** `AnchorMatrix::shrink/clone`, `MarkArray::shrink/clone`, `MarkBasePosFormat1::split_subtables`, `get_class_info`, `clone_range`, `shrink`, `MarkBasePos`.
- **Dependencies:** `split-helpers.hh`, `coverage-graph.hh`, GPOS MarkBase OT headers.
- **Integration role:** Splits by mark class ranges, cloning/shrinking mark coverage, mark array, and base anchor matrix in lockstep.
- **Risks:** Class/index remapping across multiple matrices/arrays can desynchronize; reliance on mark-array link-position maps must match serialized layout exactly.
- **Study notes:** Uses per-class aggregation (`marks`, child indices) to estimate subgraph payload and decide split boundaries under 16-bit constraints.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/pairpos-graph.hh`
- **Purpose:** PairPos (GPOS) format 1/2 graph wrappers with overflow-driven subtable splitting.
- **Important symbols/configuration:** `PairPosFormat1::split_subtables/clone_range/shrink`, `PairPosFormat2::split_subtables/clone_range/shrink`, ClassDef/Coverage rebuild integration, device-table transfer helpers, `PairPos`.
- **Dependencies:** `split-helpers.hh`, `coverage-graph.hh`, `classdef-graph.hh`, GPOS PairPos headers.
- **Integration role:** Main splitter for PairPos lookups; format 2 logic is especially involved due to class defs and embedded device-table offsets in value records.
- **Risks:** Device-table link remapping across moved value records is fragile; split estimator combines several heuristics and must conservatively bound 16-bit overflow.
- **Study notes:** Format 2 path tracks max possible coverage/classdef sizes and subtracts largest terminal object when estimating packed footprint.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/serialize.hh`
- **Purpose:** Convert a transformed graph back into a packed HarfBuzz blob and detect offset overflows pre-serialization.
- **Important symbols/configuration:** `overflow_record_t`, `compute_offset`, `is_valid_offset`, `will_overflow`, `serialize_link`, `serialize(graph)`.
- **Dependencies:** `graph_t`, serializer/link APIs, OT integer offset types (`HBUINT16/24/32`, signed variants).
- **Integration role:** Final validation/output stage for repacking; used after graph ordering/space adjustments.
- **Risks:** Correct `whence`/bias handling is essential; overflow dedup hash map keyed by stack record pointers is subtle but intended via value hash/eq wrappers.
- **Study notes:** Virtual links (`width==0`) are non-serialized control edges only; object packing occurs in reverse topological order.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/split-helpers.hh`
- **Purpose:** Generic orchestrator that applies computed split points to any subtable-specific split context.
- **Important symbols/configuration:** `actuate_subtable_split<Context>` expecting `original_count`, `clone_range`, `shrink`.
- **Dependencies:** HarfBuzz vectors/error conventions.
- **Integration role:** Shared control flow used by PairPos/MarkBasePos/Ligature splitters to keep behavior consistent.
- **Risks:** Contract mismatch in any context implementation causes partial clones + error state; first split point is used as shrink boundary, so split point generation must be monotonic and valid.
- **Study notes:** Returns only newly created object IDs; original object remains as the shrunken first partition.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/graph/test-classdef-graph.cc`
- **Purpose:** Unit-style executable validating `class_def_size_estimator_t` against actual serializer output for ClassDef and Coverage sizes.
- **Important symbols/configuration:** `actual_class_def_size`, `actual_coverage_size`, `check_add_class_def_size`, tests for empty/consecutive/non-consecutive/multi-range and incremental add/reset behavior.
- **Dependencies:** `gsubgpos-context.hh`, `classdef-graph.hh`, HarfBuzz iter/serialize APIs.
- **Integration role:** Guards estimator correctness used by PairPos format-2 split heuristics.
- **Risks:** Uses fixed local `char buffer[100]` for expected-size serialization; current datasets fit, but larger test fixtures would need bigger buffers.
- **Study notes:** Explicitly tests re-adding same class and reset semantics, which are key for iterative split estimation loops.

