# Research: sources/desktop/gtk/testsuite/gsk/gskrendernodeattach.h

Source group: `group-010744-469ef50a7cb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/testsuite/gsk/atlasallocator.c`
- **Purpose:** Unit/stress tests for `GskAtlasAllocator` allocation/deallocation behavior and capacity limits.
- **Important symbols/config:** `gsk_atlas_allocator_new/allocate/get_area/deallocate/free`, sentinel `G_MAXSIZE`, randomized sizes via `g_test_rand_int_range`, long fuzz-like run (`RUNS=65536`).
- **Dependencies:** GTK test harness, internal allocator API (`gskatlasallocatorprivate.h`), Cairo rectangle structs.
- **Integration role:** Validates GPU atlas packing invariants used by GSK internals; included as `internal_tests` in Meson with allocator source linked directly.
- **Risks:** Uses randomness without fixed seed; assertions on `area->x/y == 0` are marked implementation detail and can break on allocator strategy changes.
- **Study notes:** `full-run` tracks occupancy/fragmentation over random add/remove cycles and is the best signal for regression under churn.

## FILE: `sources/desktop/gtk/testsuite/gsk/boundingbox.c`
- **Purpose:** Verifies `GskBoundingBox` conversion and containment semantics with float tolerance.
- **Important symbols/config:** `gsk_bounding_box_init_from_rect`, `gsk_bounding_box_to_rect`, `gsk_bounding_box_contains_point`, `graphene_point_near(..., 0.001)`.
- **Dependencies:** GTK test framework, private bounding box header, Graphene math types.
- **Integration role:** Guards precision-sensitive math used by rendering/path geometry.
- **Risks:** Tolerance-based checks can hide small regressions; randomized rectangles may miss adversarial edge cases.
- **Study notes:** Comment explicitly explains why exact equality is not expected; this is a precision-contract test, not exact-serialization test.

## FILE: `sources/desktop/gtk/testsuite/gsk/compare-render.c`
- **Purpose:** Core render-node differential harness comparing transformed test render output to reference textures.
- **Important symbols/config:** `TestSetup` table (`plain/flip/repeat/rotate/mask/replay/clip/colorflip/opaque/serialize`), optional setup/free hooks, `KEEP_BOUNDS` flag, output controls `--output` and `TEST_OUTPUT_SUBDIR`.
- **Dependencies:** GTK/GSK rendering APIs, `reftest_compare_textures`, external `replay_node`, node deserialize/serialize, texture save helpers.
- **Integration role:** Backing executable for large Meson-generated matrix of renderer x testname x variant compare tests.
- **Risks:** Relies on floating/renderer behavior and random clip generation (`OVERRIDE_CLIP` available); diff images are generated on failure but comparison strictness can expose backend drift.
- **Study notes:** `run_single_test` is the key flow: build variant node/reference, render both, compare, emit artifacts (`.node/.ref.png/.out.png/.diff.png`) for triage.

## FILE: `sources/desktop/gtk/testsuite/gsk/curve-intersect.c`
- **Purpose:** Extensive deterministic tests for curve/line intersection solver across normal, endpoint, overlap, and max-intersection cases.
- **Important symbols/config:** `gsk_curve_intersect`, `GskPathIntersection` kinds (`NORMAL/START/END`), explicit expected `t` parameters and coordinates, max arrays sized for up to 9 intersections.
- **Dependencies:** Internal curve API (`gskcurveprivate.h`), bounding box checks via `gsk_curve_get_tight_bounds`, Graphene points.
- **Integration role:** Validates numeric robustness of geometric kernel used by path stroking/filling/intersection features.
- **Risks:** Tight epsilon checks may be sensitive to algorithmic/numeric changes; some assertions call bbox functions without asserting return value.
- **Study notes:** Includes historical regression scenario (`horizontal-line`) tied to stroker artifacts, useful when debugging real rendering bugs.

## FILE: `sources/desktop/gtk/testsuite/gsk/curve-special-cases.c`
- **Purpose:** Tests edge-case curve behavior: tangents, crossing classification, conic arc/circle semantics, length decomposition, cusp detection.
- **Important symbols/config:** `parse_curve` via `gsk_path_parse` + `gsk_path_foreach`, `gsk_curve_get_crossing`, `gsk_curve_get_closest_point`, `gsk_curve_get_cusps`.
- **Dependencies:** GTK test framework, internal curve API, path parser.
- **Integration role:** Complements randomized/general curve tests with curated pathological inputs.
- **Risks:** Some tolerances intentionally loose for hard curves; parser/path interpretation changes can shift expectations.
- **Study notes:** `test_circle` is a compact contract for conic-encoded quarter-circle geometry (endpoints, tangents, arc length, closest-point).

## FILE: `sources/desktop/gtk/testsuite/gsk/curve.c`
- **Purpose:** Broad randomized property tests for curve evaluation, tangents, decomposition, splitting, derivatives, and length.
- **Important symbols/config:** Random op generation across `LINE/QUAD/CUBIC/CONIC`; `MIN_PROGRESS` guard for subdivision checks; decomposition callback invariants.
- **Dependencies:** Internal `gskcurveprivate.h`, path builder/decompose APIs, Graphene vector math.
- **Integration role:** Main stochastic confidence suite for curve core behavior, marked `flaky` in Meson.
- **Risks:** Randomized tests can be non-deterministic/flaky; tolerance choices may mask subtle precision regressions.
- **Study notes:** `test_curve_decompose` validates both parameter monotonicity and geometric closeness to tolerance, giving strong coverage of flattening logic.

## FILE: `sources/desktop/gtk/testsuite/gsk/gskrendernodeattach.c`
- **Purpose:** Rebuilds render-node trees while attaching `GSK_SUBSURFACE_NODE`s to concrete `GdkSubsurface` instances on a target surface.
- **Important symbols/config:** Recursive `node_attach`, exhaustive `switch` on `GSK_RENDER_NODE_TYPE`, subsurface index policy (`idx=-1` create, `idx>=0` reattach existing order), public entry `gsk_render_node_attach`.
- **Dependencies:** Many private node headers, GDK surface/subsurface internals, GTK/GSK node constructors.
- **Integration role:** Utility used by offload tests to materialize attachable trees for subsurface/offload analysis.
- **Risks:** Large switch must track new node types or hit `g_assert_not_reached`; manual reconstruction can drift from constructor semantics.
- **Study notes:** Subsurface handling is the special part; most other cases are structural clone-with-recursion patterns.

## FILE: `sources/desktop/gtk/testsuite/gsk/gskrendernodeattach.h`
- **Purpose:** Declares `gsk_render_node_attach` helper.
- **Important symbols/config:** Single API signature taking `const GskRenderNode*` and `GdkSurface*`.
- **Dependencies:** `gsk/gsk.h`.
- **Integration role:** Shared by `offload.c` and the attach implementation.
- **Risks:** Minimal; ABI surface is tiny and test-local.
- **Study notes:** Straightforward shim header for tests.

## FILE: `sources/desktop/gtk/testsuite/gsk/half-float.c`
- **Purpose:** Validates fp16 conversion routines (vector and array forms, optimized and `_c` fallback implementations).
- **Important symbols/config:** `float_to_half4/half_to_float4`, `_c` variants, bulk `float_to_half/half_to_float`, constants `FP16_ZERO/ONE/MINUS_ONE`.
- **Dependencies:** Internal GL fp16 private header (`gsk/gl/fp16private.h`), GTK test RNG.
- **Integration role:** Ensures CPU-side half-float encode/decode correctness for rendering pipelines.
- **Risks:** `random_representable_float` excludes NaN/Inf; special-case handling for those values is not covered here.
- **Study notes:** Unaligned-offset bulk tests are important for SIMD/path implementations that process non-aligned buffers.

## FILE: `sources/desktop/gtk/testsuite/gsk/meson.build`
- **Purpose:** Defines GSK testsuite build/test matrix, including executables and thousands of parameterized test invocations.
- **Important symbols/config:** `compare_render_tests`, renderer list (`cairo/gl/broadway/vulkan` conditionals), `variants` map, `compare_xfails`, suites (`failing`, `needs-udmabuf`, renderer-specific), `internal_tests`.
- **Dependencies:** Meson features, `libgtk_dep/libgtk_static_dep`, test helper libs/sources.
- **Integration role:** Central orchestration of what is built, how run, and where expected failures/slow tests are classified.
- **Risks:** Large hand-maintained lists can drift; xfail metadata can hide regressions if stale; environment-sensitive tests gated by platform/features.
- **Study notes:** Best entry point for understanding coverage scope and CI behavior across backends.

## FILE: `sources/desktop/gtk/testsuite/gsk/misc.c`
- **Purpose:** Grab-bag tests for render-node `GValue` handling, border uniformity, gradient opacity logic, container disjointness, renderer realize/unrealize lifecycle.
- **Important symbols/config:** `gsk_value_*` APIs, `gsk_border_node_get_uniform(_color)`, `gsk_conic_gradient_node_get_angle`, `gsk_gradient_is_opaque`, backend-conditional GL/Vulkan tests.
- **Dependencies:** Multiple private headers for internal predicates; GTK/GDK display/surface lifecycle.
- **Integration role:** Covers small but important API contracts not exercised by large reftests.
- **Risks:** Renderer tests depend on platform/backend availability and skip paths; private API usage may require updates on internals churn.
- **Study notes:** Good file for understanding semantic helper predicates used in optimization paths (opaque/disjoint/uniform).

## FILE: `sources/desktop/gtk/testsuite/gsk/node-parser.c`
- **Purpose:** Validates `.node` parsing + serialization roundtrip and expected parser error output against fixture files.
- **Important symbols/config:** `.ref.node` fallback logic, optional `.errors` comparison, `deserialize_error_func` formats location and enum names, `--generate` mode.
- **Dependencies:** GTK parser/serializer APIs, `../testutils.h` diff helper, GIO directory enumeration.
- **Integration role:** Parser conformance harness for node syntax fixtures and diagnostics stability.
- **Risks:** Exact textual diffs are sensitive to formatting/order changes; enum/value name changes will break expected `.errors`.
- **Study notes:** Directory mode auto-discovers `.node` files excluding `.ref/.out` forms, then runs sorted for deterministic output order.

## FILE: `sources/desktop/gtk/testsuite/gsk/normalize.c`
- **Purpose:** Checks that equivalent nodes with inverted rectangle orientation normalize to identical rendered output.
- **Important symbols/config:** `test_normalize` renders both nodes with cairo renderer and compares via `reftest_compare_textures`.
- **Dependencies:** GSK cairo renderer, reftest compare helper.
- **Integration role:** Regression guard for rectangle normalization behavior in node constructors/rendering.
- **Risks:** Requires render backend availability; texture compare is strict and backend-dependent (but pinned to cairo).
- **Study notes:** Currently covers color and linear gradient normalization only.

## FILE: `sources/desktop/gtk/testsuite/gsk/not-diff.c`
- **Purpose:** Tests `gsk_render_node_can_diff` compatibility logic across node types and transform constraints.
- **Important symbols/config:** Basic positive cases (color/container/debug), transform negative cases (different transform or child type mismatch).
- **Dependencies:** Private `gskrendernodeprivate.h`.
- **Integration role:** Guards diff engine precondition checks used by incremental rendering/offload diff paths.
- **Risks:** Narrow case set; may miss new node-type compatibility rules.
- **Study notes:** Distinguishes “can diff structurally” from “nodes equal” semantics.

## FILE: `sources/desktop/gtk/testsuite/gsk/offload.c`
- **Purpose:** End-to-end offload behavior test harness: parse node, attach subsurfaces, collect offload state, compare against `.offload/.offload2/.diff` fixtures.
- **Important symbols/config:** Hard preconditions (`GDK_DEBUG=force-offload`, scale==1, subsurface support, `/dev/udmabuf`), optional `--generate=offload|offload2|diff`, Wayland color-protocol gating via `REQUIRE_COLOR_PROTOCOLS`.
- **Dependencies:** Many private GDK/GSK headers (`gskoffloadprivate`, parser private, diff), helper `gsk_render_node_attach`, `testutils` diff.
- **Integration role:** Validates offload planner state transitions and diff-region behavior under realistic surface/subsurface setup.
- **Risks:** Highly environment-specific; frequent skip(77) paths; strict textual state comparison can be brittle to non-semantic format changes.
- **Study notes:** `collect_offload_info` output schema is effectively a golden-file API for these tests.

## FILE: `sources/desktop/gtk/testsuite/gsk/opaque.c`
- **Purpose:** Fixture-driven tests for `gsk_render_node_get_opaque_rect` correctness.
- **Important symbols/config:** Expected opaque rect encoded in file-leading `/* x y w h */`; absence of parseable header means expected non-opaque.
- **Dependencies:** Node deserializer, Graphene rect equality, GIO traversal.
- **Integration role:** Bulk validates opacity inference logic across many `.node` fixtures.
- **Risks:** Exact rect equality with floats may be brittle if computation changes; parser errors are reported via test messages and fail.
- **Study notes:** TAP mode handling returns `0` even when test failures occurred (intentional behavior to satisfy harness expectations).

## FILE: `sources/desktop/gtk/testsuite/gsk/path-intersect.c`
- **Purpose:** Comprehensive path intersection/self-intersection suite across lines, boxes, contours, overlaps, circles, rounded rects, mixed segments.
- **Important symbols/config:** `collect_cb` captures up to 20 intersections (`GskPathPoint` + kind), many tests assert contour index/segment index/parametric `t`.
- **Dependencies:** Public GSK path parse/builder/intersection APIs, Graphene point comparisons.
- **Integration role:** High-value regression coverage for path boolean/intersection internals used by stroking/filling and geometry ops.
- **Risks:** Heavy reliance on exact ordering/`t` values may break with algorithm reorderings even if geometrically equivalent.
- **Study notes:** Includes geometric oracle helper `circle_intersect` to validate circle-circle intersection locations independently.

## FILE: `sources/desktop/gtk/testsuite/gsk/path-private.c`
- **Purpose:** Tests private contour specialization behavior (circle/rounded-rect/rect recognition), winding correctness, and zero-length path handling.
- **Important symbols/config:** `convert_to_standard_contour` via foreach rebuild, checks contour type names (`GskCircleContour`, etc.), `GSK_PATH_ZERO_LENGTH` flag, stroke bounds on degenerate paths.
- **Dependencies:** Private path/contour headers, path builder/parser APIs, stroke APIs.
- **Integration role:** Protects optimized contour representations and their semantic equivalence with generic contour forms.
- **Risks:** Type-name string checks are brittle to internal renaming; private API coupling means frequent maintenance with refactors.
- **Study notes:** Winding tests compare original, reversed, and converted contours to ensure orientation semantics remain stable across representations.

