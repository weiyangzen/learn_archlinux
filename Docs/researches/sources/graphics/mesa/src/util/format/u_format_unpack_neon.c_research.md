# Research: sources/graphics/mesa/src/util/format/u_format_unpack_neon.c

Source group: `group-021781-f3dd64b36ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/format/u_format_rgtc.c`
- **Purpose:** Implements RGTC/BC4/BC5 pack, unpack, and fetch paths for UNORM/SNORM, to both `rgba_8unorm` and float RGBA views.
- **Important symbols/config:** `util_format_rgtc1_*`, `util_format_rgtc2_*`, helper-style `util_format_rxtc2_*` (channel-offset variants), block constants (`4x4`, `8` or `16` bytes), channel defaults (`G/B=0`, `A=1/255`).
- **Dependencies:** `util/rgtc.h` (`util_format_*_fetch_texel_rgtc`, `util_format_*_encode_rgtc_ubyte`), `u_math` (`MIN2`, float/byte conversion), format API headers.
- **Integration role:** Backend codec implementation that function tables bind to for RGTC formats; supports both whole-rect unpack/pack and single-texel fetch.
- **Risks:** Several SNORM `*_8unorm` entrypoints are stubs that only `fprintf`; pack paths iterate full 4x4 without edge guards (caller must provide block-valid source for partial edges); lots of pointer/stride arithmetic can hide OOB bugs.
- **Study notes:** Compare with BC5 conventions (second channel selection via `chan2off`); check which stubs are reachable through generated tables before relying on software fallback completeness.

### `sources/graphics/mesa/src/util/format/u_format_rgtc.h`
- **Purpose:** Declares RGTC public util-format entrypoints used by generated tables and callers.
- **Important symbols/config:** Full API matrix for RGTC1/2 × UNORM/SNORM × fetch/pack/unpack and float/8-bit variants.
- **Dependencies:** `c99_compat.h` (`restrict`, fixed-width types via includes chain).
- **Integration role:** Contract boundary between generated dispatch (`u_format_table.py` outputs) and RGTC codec implementation.
- **Risks:** Header advertises functions that are runtime stubs in `.c`; API looks complete even where behavior is placeholder.
- **Study notes:** `rxtc` names expose reusable “two-channel with configurable second offset” internals, not separate format families.

### `sources/graphics/mesa/src/util/format/u_format_s3tc.c`
- **Purpose:** Implements S3TC/DXT1/3/5 (linear and sRGB) fetch/unpack/pack logic and bridges to low-level compressor/decompressor functions.
- **Important symbols/config:** Global function pointers `util_format_dxt*_fetch`, `util_format_dxtn_pack`; shared helpers `util_format_dxtn_*` with `srgb` boolean and block-size parameter.
- **Dependencies:** `texcompress_s3tc_tmp.h` (core block codec), `format_srgb.h` (gamma conversions), `u_math.h` and format headers.
- **Integration role:** Central software path for S3TC formats used by pack/unpack/fetch dispatch tables and tests.
- **Risks:** Float unpack helper iterates fixed 4x4 without per-edge clipping; correctness depends on block-aligned access assumptions. sRGB conversion is explicit and per-channel, so misuse of linear/sRGB entrypoint can silently double-convert.
- **Study notes:** Pattern mirrors RGTC style: thin format-specific wrappers over generic helper plus block size + color transform flags.

### `sources/graphics/mesa/src/util/format/u_format_s3tc.h`
- **Purpose:** Declares S3TC/DXT format APIs and function-pointer types used by codec and dispatch layers.
- **Important symbols/config:** `enum util_format_dxtn` values (GL-style constants), `util_format_dxtn_fetch_t`, `util_format_dxtn_pack_t`, extern fetch/pack function pointers.
- **Dependencies:** `util/compiler.h`, `c99_compat.h`, C++ extern guards.
- **Integration role:** Public interface for S3TC software paths and shared codec indirection.
- **Risks:** Function-pointer indirection means bad initialization would break all fetch/pack calls; header alone doesn’t enforce that backing symbols are non-null.
- **Study notes:** Distinguishes linear vs sRGB APIs at symbol level, which is important for table generation and caller selection.

### `sources/graphics/mesa/src/util/format/u_format_table.py`
- **Purpose:** Generator script for format enums, descriptions, function tables, aliases, and helper inline utilities from parsed format definitions.
- **Important symbols/config:** `has_access()` gating, `collect_*_formats()` ordering, `write_format_table()` multiphase emit, `write_type_conv_helpers()`, plane helpers for YUV/planar formats.
- **Dependencies:** `u_format_parse`, `u_format_pack`, parsed format YAML inputs, multi-stream output via `sys.stdout/sys.stdout2/sys.stdout3`.
- **Integration role:** Produces authoritative dispatch/metadata code used across util-format runtime; ties specific implementation symbols (e.g., RGTC/S3TC/YUV) into tables.
- **Risks:** Access gating can silently omit implementations from tables; ordering depends on collection logic and input ordering; generated symbol names must match handwritten source exactly.
- **Study notes:** Key to understanding why some functions are called directly vs via table pointers; review generated outputs when adding new format layouts.

### `sources/graphics/mesa/src/util/format/u_format_tests.c`
- **Purpose:** Defines a large static corpus of format conversion test vectors (packed bytes + expected unpacked RGBA) across many format classes.
- **Important symbols/config:** `PACKED_*` and `UNPACKED_*` macros, endian-specific packing macros, `util_format_test_cases[]`, `util_format_nr_test_cases`.
- **Dependencies:** `u_format_tests.h`, `util/detect.h`, `u_memory.h`, math constants (`NAN`, `INFINITY`) with compiler guards.
- **Integration role:** Baseline regression oracle for software pack/unpack/fetch behavior across normalized/scaled/sRGB/depth/stencil/compressed/YUV formats.
- **Risks:** Manual expected values are high-maintenance; architecture/compiler conditionals disable some edge tests (denormals/NaN behavior), reducing uniform coverage.
- **Study notes:** Includes explicit compressed (DXT) golden blocks and many channel-order corner cases; useful for validating table-wired implementations.

### `sources/graphics/mesa/src/util/format/u_format_tests.h`
- **Purpose:** Declares format test case structure and exported test dataset metadata.
- **Important symbols/config:** `UTIL_FORMAT_MAX_*` bounds, `struct util_format_test_case` (`mask`, `packed`, `unpacked`), extern array/count.
- **Dependencies:** `util/compiler.h`, `util/format/u_formats.h`.
- **Integration role:** Shared contract for tests consuming static vectors from `u_format_tests.c`.
- **Risks:** Fixed maxima must track largest tested block footprints (e.g., ASTC 12x12); mismatch would truncate or misdescribe data.
- **Study notes:** `mask` explicitly models “X”/ignored bits, enabling robust comparison for formats with undefined channels.

### `sources/graphics/mesa/src/util/format/u_format_unpack_neon.c`
- **Purpose:** Provides ARM NEON-accelerated unpack description for selected formats (currently `B8G8R8A8_UNORM`).
- **Important symbols/config:** Build guards for ARM/AArch64 + NEON availability, `#pragma GCC target("fpu=neon")` on ARM32, runtime `has_neon` check, NEON swizzle loop (`vld4q_u8`/`vst4q_u8`).
- **Dependencies:** `arm_neon.h`, `u_format_pack.h` (description struct), `u_cpu_detect.h`, generic fallback unpack function.
- **Integration role:** Optional fast-path lookup via `util_format_unpack_description_neon(format)` that can override scalar unpack for supported formats.
- **Risks:** Very narrow coverage (single format); correctness depends on fallback tail path and runtime feature detection; compile-time guard complexity can hide path on some toolchains.
- **Study notes:** Good template for adding SIMD paths for additional common formats.

### `sources/graphics/mesa/src/util/format/u_format_yuv.c`
- **Purpose:** Implements packed 4:2:2 YUV and subsampled RGB-like format conversions: unpack/pack/fetch in float and 8-bit RGBA forms.
- **Important symbols/config:** Families `u8y8v8y8`, `v8y8u8y8`, `y8u8y8v8`, `y8v8y8u8`, plus `r8g8_b8g8` and `g8r8_g8b8`; two-pixel processing with shared chroma; odd-width tail handling.
- **Dependencies:** `u_format_yuv.h` inline RGB<->YUV helpers, endian helpers (`util_cpu_to_le32`, `util_le32_to_cpu`), debug/assert utilities.
- **Integration role:** Software conversion backend for YUV/422-related `pipe_format`s used via generated util-format dispatch.
- **Risks:** Many near-duplicate functions increase maintenance/error risk; correctness depends on precise byte-lane interpretation and endian conversion on every load/store.
- **Study notes:** Consistent pattern: decode 32-bit macro-pixel -> convert two RGBA pixels; pack path averages chroma from neighboring pixels.

### `sources/graphics/mesa/src/util/format/u_format_yuv.h`
- **Purpose:** Declares YUV conversion utilities and format-specific pack/unpack/fetch APIs; includes inline scalar conversion formulas.
- **Important symbols/config:** Inline helpers `util_format_{rgb,yuv}_{float,8unorm}_to_*`, BT.601-style constants, saturation/clamp behavior, full prototype matrix for 422 formats.
- **Dependencies:** `util/compiler.h`, `util/u_math.h`, `c99_compat.h`.
- **Integration role:** Shared conversion primitives for `u_format_yuv.c` and public declarations for table-bound function symbols.
- **Risks:** Float and integer conversion formulas are approximate/legacy and may differ slightly; comment notes precision/consistency TODO.
- **Study notes:** Integer path uses common fixed-point coefficients and explicit clamping; float path applies offset/range scaling (`16/128`, `219` range) before RGB reconstruction.

