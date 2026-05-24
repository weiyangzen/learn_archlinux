# Research: sources/graphics/mesa/src/mesa/state_tracker/tests/st_format.c

Source group: `group-021636-bcc43917e294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/tests/meson.build`

- **Purpose**: Registers a Mesa state-tracker test target (`st_format_test`) in Meson.
- **Key configuration/symbols**:
  - Guard: `if not with_platform_windows` skips this test on Windows.
  - Test name/suite: `test('st_format_test', ..., suite : ['st_mesa'])`.
  - Source: `st_format.c`.
  - Include dirs: `inc_include`, `inc_src`, `inc_mesa`, `inc_gallium`, `inc_gallium_aux`.
  - Link libs: `libmesa`, `libglapi`, `libgallium`.
  - Deps: `idep_gtest`, `idep_mesautil`.
- **Dependencies/integration role**:
  - Integrates this check into Mesa’s `st_mesa` test suite and links both Mesa + Gallium layers, matching the cross-layer mapping logic tested in `st_format.c`.
- **Risks/limitations**:
  - Windows exclusion can hide platform-specific mapping regressions.
  - Build coupling to multiple internal libs means test breakage can come from ABI/build graph changes, not only logic bugs.
- **Study notes**:
  - This file is purely build wiring; behavioral guarantees come from `st_format.c`.
  - Good entry point for understanding where state-tracker format conformance checks are scheduled in CI.

### FILE: `sources/graphics/mesa/src/mesa/state_tracker/tests/st_format.c`

- **Purpose**: Validates Mesa↔Gallium format mapping consistency across all Mesa formats (`1..MESA_FORMAT_COUNT-1`).
- **Important symbols/logic**:
  - Stubbed support callback:
    - `is_format_supported(...) { return true; }` forces permissive capability checks.
  - Local test context objects:
    - `pipe_screen`, `pipe_context`, `st_context`.
    - Compression feature flags all set `true` (`has_etc1/2`, `has_astc_*`, `has_s3tc/rgtc/latc/bptc`).
  - Main checks:
    - `assert(!st_compressed_format_fallback(st, i))`.
    - Round-trip:
      - `pf = st_mesa_format_to_pipe_format(st, i)`.
      - if mapped, verify `st_pipe_format_to_mesa_format(pf) == i`.
    - Array-layout agreement sanity check:
      - Mesa: `_mesa_get_format_layout(mf) == MESA_FORMAT_LAYOUT_ARRAY`.
      - Gallium: `desc->is_array && !desc->is_bitmask`.
      - Fails only on `gallium_array && !mesa_array` (one-way check), with explicit comment about known UINT/SINT asymmetries.
- **Dependencies**:
  - Mesa internals: `st_format.h`, `st_context.h`, `_mesa_get_format_name`, `_mesa_get_format_layout`.
  - Gallium/util format metadata: `pipe/p_*`, `util/format/u_format.h`, `util_format_description`, `util_format_short_name`.
  - Standard/assertion/error reporting: `assert`, `fprintf`.
- **Integration role**:
  - Acts as a cross-subsystem contract test between Mesa format enums/layout semantics and Gallium pipe format mappings.
  - Catches regressions where format conversion tables drift out of sync.
- **Risks/limitations**:
  - Artificially permissive environment (`is_format_supported` always true + all compression features enabled) may not reflect real driver capability matrices.
  - One-way array check intentionally tolerates mismatches; can miss some inconsistency classes.
  - `assert`-based check behavior depends on build assert settings.
- **Study notes**:
  - This is a fast, deterministic logic test (no hardware dependency implied by current stubs).
  - To extend coverage, vary feature flags and capability callback behavior to simulate realistic driver constraints.

