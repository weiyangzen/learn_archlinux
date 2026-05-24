# Research: sources/desktop/gtk/testsuite/gsk/path-special-cases.c

Source group: `group-010745-560d3b02eb11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/path-special-cases.c`
- **Purpose:** High-coverage regression suite for `GskPath` parsing, geometry queries, path builders, contour semantics, fill rules, measurement, curvature/tangents, and tricky degenerate cases.
- **Important symbols/config:** `test_rsvg_parse`, `test_foreach`, `test_path_segments`, `test_path_builder_add`, `test_rotated_arc`, `test_circle_basic`, `test_rounded_rect_*`, `test_large_coord_conics`; helper callbacks `collect_path`, `rotate_path_cb`, and `check_path_point`.
- **Dependencies:** GTK/GSK path APIs, Graphene math types, Cairo and Pango for path import tests.
- **Integration role:** Acts as the “spec by examples” for parser normalization and geometric behavior used by rendering and hit-testing.
- **Risks:** Many assertions use exact float equality (`==`) in some spots; can be brittle across implementation changes. Some parser expectations rely on canonical string behavior rather than semantic equivalence.
- **Study notes:** If path behavior changes, start with failing case IDs in `test_rsvg_parse`; then check builder normalization and `gsk_path_to_string()` roundtrip assumptions.

### `sources/desktop/gtk/testsuite/gsk/path-utils.c`
- **Purpose:** Test helper utilities to compare two paths operation-by-operation with tolerance and produce readable diffs.
- **Important symbols/config:** `PathOperation`, `collect_path_operation_cb`, `collect_path`, `path_operation_equal`, `assert_path_equal_func`.
- **Dependencies:** `gsk_path_foreach`, GLib `GArray`/`GString`, Graphene point comparisons.
- **Integration role:** Shared assertion backend for randomized path tests (`path.c`).
- **Risks:** Conic `weight` is not captured/compared, so conics with different weights may be treated equal. Diff printing has a likely guard typo (`if (op1)` before printing `op2`).
- **Study notes:** If false positives/negatives appear in path equivalence tests, inspect conic handling first.

### `sources/desktop/gtk/testsuite/gsk/path-utils.h`
- **Purpose:** Public test-helper header exposing path equality assertion wrappers.
- **Important symbols/config:** `assert_path_equal_func`, macros `assert_path_equal`, `assert_path_equal_with_epsilon`.
- **Dependencies:** `gsk/gsk.h`, GLib logging/function-name macros.
- **Integration role:** Convenience API for tests to get file/line-aware path comparison failures.
- **Risks:** Uses `FLOAT_EPSILON` macro from surrounding test environment; portability depends on that being defined.
- **Study notes:** Prefer epsilon-based macro in randomized tests.

### `sources/desktop/gtk/testsuite/gsk/path.c`
- **Purpose:** Property-style/randomized testing for path construction, parsing roundtrip, fill-rule behavior, rotational invariance, segment splitting, and path measurement roundtrip.
- **Important symbols/config:** `create_random_degenerate_path`, `create_random_path`, `add_standard_contour`, `test_parse`, `test_in_fill_union`, `test_split`, `test_roundtrip`, `test_segment`, `test_distance`.
- **Dependencies:** `path-utils.h`, GSK path builder/measure APIs, GLib random test helpers.
- **Integration role:** Stress-tests invariants that deterministic tests may miss, especially on complex/degenerate geometry.
- **Risks:** Random tests can be flaky around tolerance boundaries; coverage is broad but non-deterministic by shape distribution.
- **Study notes:** Re-run with verbose mode and fixed random seeds when isolating failures.

### `sources/desktop/gtk/testsuite/gsk/rect.c`
- **Purpose:** Validates `gsk_rect_subtract` correctness and compares it against a brute-force reference (`my_rect_subtract`).
- **Important symbols/config:** `gsk_rect_init_random_int`, `test_subtract`, `my_rect_subtract`, `test_my_subtract`, `N_RUNS 100`.
- **Dependencies:** `gskrectprivate.h`, Graphene rect operations, GLib random test API.
- **Integration role:** Guards private rectangle set-difference logic used by rendering/clipping internals.
- **Risks:** Only 100 random runs per test; may miss corner cases. Floating area comparisons use epsilon but still assume stable arithmetic.
- **Study notes:** `my_rect_subtract` is a useful oracle for debugging regressions in optimized subtract logic.

### `sources/desktop/gtk/testsuite/gsk/replay-node.c`
- **Purpose:** Rebuilds a `GskRenderNode` tree into `GtkSnapshot` commands node-by-node, covering many node types.
- **Important symbols/config:** `replay_node` dispatcher plus `replay_*_node` handlers for container/color/gradient/clip/blend/mask/fill/stroke/shader/arithmetic/etc.
- **Dependencies:** Extensive private GSK/GTK headers, Cairo, DMABUF test helper (`udmabuf_texture_from_texture`).
- **Integration role:** Test infrastructure for rendering equivalence/replay pipelines.
- **Risks:** Heavy dependence on private APIs and struct internals (`node->bounds`), “Hack” assumption for contiguous shadow entries, duplicate include, deprecated shader path, and assert-on-unknown-node behavior that can break when new node types are added.
- **Study notes:** Any new render node type requires adding a replay handler and switch case to avoid `g_assert_not_reached()`.

### `sources/desktop/gtk/testsuite/gsk/rounded-rect.c`
- **Purpose:** Tests rounded-rectangle geometry APIs: containment, intersection, representability, serialization-like string diagnostics, and dihedral transforms.
- **Important symbols/config:** `test_contains_rect`, `test_intersects_rect`, `test_intersect_with_rect`, `test_intersect`, `test_rounded_rect_dihedral`, `test_rect_dihedral`; macros `ROUNDED_RECT_INIT*`.
- **Dependencies:** `gskroundedrectprivate.h`, `gskrectprivate.h`, Graphene rect/point types, `GdkDihedral`.
- **Integration role:** Validates correctness of rounded-rect math used across clipping, border rendering, and hit testing.
- **Risks:** Some expected outcomes are acknowledged as questionable (`FIXME: should be empty`), indicating known semantic debt.
- **Study notes:** Intersection tests encode many edge-case expectations; use them as behavioral contract when changing corner-radius math.

### `sources/desktop/gtk/testsuite/gsk/scaling.c`
- **Purpose:** Renderer/format matrix tests for texture scaling correctness (linear and trilinear/mipmap), using analytically computable stipple averages.
- **Important symbols/config:** renderer table (`vulkan`, `gl`), `create_stipple_texture`, `test_linear_filtering`, `test_mipmaps`, `add_format_test`, `create_renderers`.
- **Dependencies:** Private memory-format API, GL fp16 helpers, GDK test texture utilities, GPU renderers.
- **Integration role:** Cross-backend validation that sampling/filtering matches expected color math across `GdkMemoryFormat`s.
- **Risks:** Backend availability is environment-dependent; tests may skip silently when renderer realization fails. Precision assumptions are tuned and can be fragile if format rules change.
- **Study notes:** The `adjust_color/adjust_alpha` logic is key to making expected averages representable in target formats.

### `sources/desktop/gtk/testsuite/gsk/serialize.c`
- **Purpose:** Verifies render-node binary serialization is stable under deserialize→serialize roundtrip.
- **Important symbols/config:** global `file`, `test_serialize_roundtrip`, `diff_bytes`.
- **Dependencies:** external `../testutils.h` (`diff_bytes`), `gsk_render_node_{de,}serialize`, GLib file I/O.
- **Integration role:** Golden-file style regression check for node serialization format consistency.
- **Risks:** `argv[1]` is used without argument-count validation; malformed invocation can crash.
- **Study notes:** Failure output is byte-diff based, useful for pinpointing serialization drift.

### `sources/desktop/gtk/testsuite/gsk/shader.c`
- **Purpose:** Tests deprecated `GskGLShader` pipeline: shader introspection, uniform typing/lookup, arg packing/unpacking, shader node creation, and compile error reporting.
- **Important symbols/config:** shader sources `shader0`/`shader1`, `test_create_simple`, `test_create_data`, `test_format_args`, `test_compile`; wrapped in `G_GNUC_BEGIN/END_IGNORE_DEPRECATIONS`.
- **Dependencies:** GTK/GSK shader APIs, graphene vectors, renderer/surface creation.
- **Integration role:** Locks behavior of legacy shader APIs still exercised by compatibility paths.
- **Risks:** Deprecated API surface can diverge across backends; compile test expects backend-specific error behavior (`GskGLRenderer` vs not supported).
- **Study notes:** Uniform ordering/offset assumptions are explicit and strict; parser changes can break many assertions.

### `sources/desktop/gtk/testsuite/gsk/transform.c`
- **Purpose:** Comprehensive transform math suite for categories, conversions, inversion, parsing/printing, bounds/point mapping, dihedral decomposition, fine categories, and singular inversion handling.
- **Important symbols/config:** `EPSILON`, fuzzy-matrix assertion macros, transform generator `apply_test_transform`, `check_conversions`, many `test_*` functions (`to_2d`, `to_affine`, `to_dihedral`, `fine-category`, `invert-singular`, etc.).
- **Dependencies:** GTK/GSK transform APIs, private transform header, Graphene matrices/quads, `GdkDihedral`.
- **Integration role:** Core correctness contract for transform logic relied on by rendering, culling, and sampling decisions.
- **Risks:** Some exact float comparisons remain; category expectations depend on simplification behavior and could become brittle with algorithmic refactors.
- **Study notes:** Distinguishes coarse category (`GskTransformCategory`) vs fine category (`GskFineTransformCategory`), which matters for renderer optimization decisions.

