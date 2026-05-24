# Research: sources/graphics/mesa/src/util/tests/format/u_format_compatible_test.c

Source group: `group-021793-db374128c195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/tests/format/meson.build`

**Purpose**
- Registers three util-format test executables (`srgb`, `u_format_test`, `u_format_compatible_test`) and adds them to Meson test suite `format`.

**Important symbols/config**
- `foreach t : [...]`: single pattern for build+test registration.
- `dependencies : idep_mesautil`: links each test against Mesa util internal dependency bundle.
- `should_fail : meson.get_external_property('xfail', '').contains(t)`: dynamic xfail toggle from external Meson property.

**Dependencies**
- Meson test/executable primitives.
- External property injection (likely CI or distro build config) for expected failures.

**Integration role**
- Central wiring point: without this file, C tests won’t be built/run in `format` suite.
- `xfail` allows known-failing tests to remain visible without failing entire CI.

**Risks**
- String `contains(t)` can overmatch if naming overlaps (less likely here due to distinct names).
- Misconfigured `xfail` can hide regressions by turning real failures into expected ones.

**Study notes**
- Check where `xfail` is supplied in project/CI arguments to understand current expected-failure policy.

---

## FILE: `sources/graphics/mesa/src/util/tests/format/srgb.c`

**Purpose**
- Validates sRGB/linear format conversion invariants across all `pipe_format` values.

**Important symbols/config**
- Iterates `format = 0 .. PIPE_FORMAT_COUNT-1`.
- `util_format_is_srgb(format)`: branch between sRGB and non-sRGB behavior.
- `util_format_linear(format)` and `util_format_srgb(linear)`: round-trip checks.
- `util_format_name(...)`: emits human-readable failure diagnostics.

**Dependencies**
- `util/format/u_format.h`, `util/format/u_formats.h`.
- Enum universe defined by `PIPE_FORMAT_COUNT`.

**Integration role**
- Guards correctness of format metadata conversion helpers used by texture/sampler/storage paths.

**Risks**
- Assumes every sRGB format has a linear counterpart and exact round-trip mapping.
- Early-exit on first failure gives fast signal but limited aggregate diagnostics.

**Study notes**
- If this test fails, inspect format table/codegen entries for linear/sRGB pair definitions first.

---

## FILE: `sources/graphics/mesa/src/util/tests/format/u_format_compatible_test.c`

**Purpose**
- Enumerates and prints all format pairs considered compatible by `util_is_format_compatible`.

**Important symbols/config**
- Double loop over `src_format` and `dst_format` from `1` to `PIPE_FORMAT_COUNT-1`.
- `util_format_description(...)` fetches descriptors.
- `util_is_format_compatible(src_desc, dst_desc)` drives output.
- Prints `"SRC -> DST"` for compatible pairs.

**Dependencies**
- `util/format/u_format.h` APIs and format descriptor metadata.

**Integration role**
- Acts as visibility/debug tool for compatibility matrix behavior.

**Risks**
- `test_all()` always returns `true`; test currently does not fail on suspicious results.
- Large output volume can obscure meaningful CI logs.

**Study notes**
- Treat as observational unless paired with output diffing/golden checks in higher-level tooling.

---

## FILE: `sources/graphics/mesa/src/util/tests/format/u_format_test.c`

**Purpose**
- Comprehensive validation of util-format pack/unpack/fetch routines and key metadata flags for every format.

**Important symbols/config**
- Core driver: `test_all()` loops all formats, queries `util_format_description`.
- Function families under test:
  - RGBA: `fetch_rgba`, `unpack_rgba(_8unorm)`, `pack_rgba_float`, `pack_rgba_8unorm`
  - Depth/stencil: `unpack/pack_z_float`, `unpack/pack_z_32unorm`, `unpack/pack_s_8uint`
- Metadata checks:
  - `test_format_norm_flags` validates `is_unorm/is_snorm` for selected known formats and consistency fallback.
  - `test_format_subsampling` validates subsampling enum and required naming suffix (`_420_`, etc.) for YUV/subsampled/planar layouts.
- Test dispatch macros:
  - `TEST_ONE_PACK_FUNC`, `TEST_ONE_UNPACK_FUNC`, `TEST_ONE_UNPACK_RECT_FUNC`, `TEST_FORMAT_METADATA`.
- Tolerance/exception policy:
  - `compare_float` uses `FLT_EPSILON`.
  - Multiple intentional skips/ignores: S3TC non-canonical packing, NaN cases, unorm8 representability bounds.

**Dependencies**
- Format API: `util/format/u_format.h`
- Test vectors: `util/format/u_format_tests.h` (`util_format_test_cases`, count)
- S3TC helpers: `util/format/u_format_s3tc.h`
- Math/float helpers: `util/half_float.h`, `util/u_math.h`

**Integration role**
- Primary regression net for generated/manual format conversion code and metadata tables.
- Validates both functional conversion and descriptor correctness used broadly across drivers.

**Risks**
- Many “ignore/skip” branches reduce strictness in known-problem domains (S3TC, NaN, quantization edge cases).
- `FLT_EPSILON` absolute comparison may be too strict or too loose depending on format path scale/distribution.
- `u_format_compatible_test`-style issue does not apply here; this file does fail on mismatches, but first-level diagnostics are value dumps only (no deeper cause localization).

**Study notes**
- For failures, classify first by path (`pack_*`, `unpack_*`, metadata) and by layout/colorspace.
- Check whether failure is in masked bits (`test->mask`) versus actual payload bytes; masked mismatches are intentionally ignored.


