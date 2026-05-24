# Research: sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-state-known-failure.c

Source group: `group-011669-664954e0e4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/tests/cogl/unit/meson.build`
- **Purpose:** Defines Cogl unit-test targets and registers per-driver test invocations.
- **Important symbols/config:**
  - `all_variants = ['gl3', 'gles2']`, `any_variant = ['any']`.
  - `cogl_unit_tests` table drives executable creation + expected pass/fail.
  - Test env vars: `G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, `G_ENABLE_DIAGNOSTIC=0`, `GSETTINGS_SCHEMA_DIR`, plus per-run `COGL_DRIVER` and `COGL_DEBUG=winsys`.
  - `should_fail: not should_pass` marks known-failure tests.
- **Dependencies:** `cogl_test_utils` source, `cogl_includepath`, `libmutter_test_dep`, Meson `test()` harness.
- **Integration role:** Central matrix runner for unit tests across rendering backends; ties C sources into CI suites `cogl` / `cogl/unit`.
- **Risks:** Shared `environment()` object is reused/mutated in loops; correctness relies on Meson environment copy semantics at `test()` call time.
- **Study notes:** Good entrypoint for understanding which Cogl internals are considered backend-sensitive vs backend-agnostic.

## `sources/desktop/mutter/src/tests/cogl/unit/test-bitmask.c`
- **Purpose:** Validates internal `CoglBitmask` API behavior, including set/clear, boolean ops, range ops, iteration, and popcount queries.
- **Important symbols/config:**
  - `verify_bits(...)` varargs helper checks membership, `_cogl_bitmask_popcount`, `_cogl_bitmask_popcount_upto`, `_cogl_bitmask_get`.
  - `check_bitmask_api()` exercises lifecycle: `_init`, `_set`, `_clear_all`, `_set_bits`, `_xor_bits`, `_set_range`, `_destroy`.
  - Tests both small and “long” masks (`range 400`, `range 500`).
- **Dependencies:** Private/internal API from `cogl-bitmask.h`, GLib assertions/varargs helpers, `COGL_TEST_SUITE_MINIMAL`.
- **Integration role:** Guards correctness of a foundational internal data structure used by pipeline/state tracking.
- **Risks:** Uses `alloca` and varargs sentinel `-1`; malformed callsites would be unsafe (acceptable in test code).
- **Study notes:** The “dummy bit” sweep (`-1` to `<256` step 40) intentionally hits inline-vs-heap storage transitions.

## `sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-cache.c`
- **Purpose:** Tests pipeline cache pruning/GC heuristics under churn.
- **Important symbols/config:**
  - `create_pipelines()` builds unique fragment snippets and draws each to force cache population.
  - Inspects private hash tables: `cogl_pipeline_cache_get_fragment_hash`, `..._get_combined_hash`.
  - Asserts exact sizes and `expected_min_size` before/after pipeline destruction/recreation.
- **Dependencies:** Private headers (`cogl-context-private.h`, `cogl-pipeline-cache-private.h`, `cogl-pipeline-hash-table.h`), framebuffer draw/check helpers.
- **Integration role:** Verifies memory/perf behavior of shader/pipeline cache eviction policy.
- **Risks:** Highly coupled to internal GC policy constants; may fail on legitimate heuristic changes.
- **Study notes:** Explicitly models “in-use pipelines survive GC” then “unused half pruned” behavior.

## `sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-glsl.c`
- **Purpose:** Confirms OpenGL blend-enable state caching toggles correctly based on effective pipeline blending.
- **Important symbols/config:**
  - Checks `test_ctx->gl_blend_enable_cache` transitions after opaque draw, transparent draw, and explicit no-op blend string (`RGBA=ADD(SRC_COLOR, 0)`).
  - Uses `_cogl_framebuffer_flush_journal()` to force state emission before assertions.
- **Dependencies:** Private context/framebuffer headers, pipeline color/blend APIs.
- **Integration role:** Protects GL state-cache correctness (avoids stale blend state and redundant state changes).
- **Risks:** Backend-specific assumptions; sensitive to journal/flush behavior changes.
- **Study notes:** Good minimal example of “draw + flush + assert internal cached GL state”.

## `sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-state-known-failure.c`
- **Purpose:** Regression test for uniform-state ancestry pruning (currently marked expected-fail in Meson table).
- **Important symbols/config:**
  - Repeated copy/mutate loop (`20` iterations) with `cogl_pipeline_set_uniform_1i`.
  - Walks `pipeline->parent` chain and asserts length `<= 2`.
- **Dependencies:** Private `CoglPipeline` struct access via `cogl-pipeline-private.h`; uniform APIs.
- **Integration role:** Detects ancestry bloat in immutable-pipeline copy-on-write model.
- **Risks:** Expected-failure status can hide regressions/improvements if not periodically re-evaluated.
- **Study notes:** Tracks structural optimization, not rendering output.

## `sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-state.c`
- **Purpose:** Verifies redundant ancestry is pruned when repeatedly changing the same state (`blend constant`) across copies.
- **Important symbols/config:**
  - Copy/mutate loop with varying red channel; then parent-chain length assertion `<= 2`.
- **Dependencies:** Pipeline private/state headers, color API.
- **Integration role:** Complements known-failure uniform test with a passing state-pruning case.
- **Risks:** Direct parent-chain inspection ties test to internal representation.
- **Study notes:** Demonstrates intended copy-on-write compaction invariant for pipeline graphs.

## `sources/desktop/mutter/src/tests/cogl/unit/test-pipeline-vertend-glsl.c`
- **Purpose:** Checks GLSL vertex-end shader-state reuse/splitting based on point-size semantics.
- **Important symbols/config:**
  - Four pipelines: default `0`, explicit `1`, explicit `2`, copied-and-reset `0`.
  - Retrieves `CoglPipelineVertendShaderState*` via private API and compares pointer identity.
  - Expected relations: `state[1] == state[2]`, `state[0] == state[3]`, and when GLSL present `state[0] != state[1]`.
- **Dependencies:** Private driver header `cogl-pipeline-vertend-glsl-private.h`, framebuffer draw/finish.
- **Integration role:** Guards shader keying/caching rules for point-size handling in GLSL backend.
- **Risks:** Pointer-identity assertions are implementation-coupled; backend differences (non-GLSL) require nullable path handling.
- **Study notes:** Useful for understanding shader variant boundaries: toggle is zero vs non-zero point size, not exact non-zero value.

