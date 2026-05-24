# Research: sources/graphics/mesa/src/util/format/u_format_zs.c

Source group: `group-021782-014ce5f3dbbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/format/u_format_zs.c`

- **Purpose:** Implements depth/stencil (`Z/S`) pixel format conversion routines used by Mesa util format layer, including pack/unpack between raw memory and canonical representations (`float` depth, `uint32_t` normalized depth, `uint8_t` stencil).
- **Important symbols/configuration:**
  - Core scalar converters: `z32_unorm_to_z16_unorm`, `z16_unorm_to_z32_unorm`, `z32_unorm_to_z24_unorm`, `z24_unorm_to_z32_unorm`, plus float/unorm converters.
  - Format-specific entry points follow naming: `util_format_<format>_(unpack|pack)_(z_float|z_32unorm|s_8uint|z24|separate...)`.
  - Uses `CLAMP(...)` and `UNREACHABLE(...)` from util headers.
- **Dependencies:** `u_format_zs.h` for API contract, `util/u_math.h` for math/macros, libc `memcpy`, fixed-width integer types.
- **Integration role:** Backend implementation for format conversion hooks referenced by Mesa/Gallium format machinery; handles both pure depth formats and interleaved depth+stencil layouts (`z24_s8`, `s8_z24`, `z32f_s8x24`, etc.).
- **Risks / gotchas:**
  - Several float→unorm paths do not clamp input; out-of-range/NaN may convert with truncation/wrap semantics.
  - Heavy pointer reinterpreting (`uint8_t*` to `uint16_t*`/`uint32_t*`/`float*`) assumes proper alignment and compatible aliasing expectations from callers.
  - Endianness-sensitive bit packing in 24-bit paths; behavior depends on agreed memory layout.
  - `z16_unorm_s8_uint_*` functions are intentionally unimplemented and call `UNREACHABLE` (runtime hard failure if accidentally used).
  - `util_format_z24_unorm_packed_pack_z_32unorm` appears inconsistent (`uint16_t *dst` while writing 3-byte packed values), worth auditing as potential bug.
- **Study notes:** Best read as a matrix of `(source type, destination type)` conversions per format family; compare `z24_unorm_s8_uint_*` vs `s8_uint_z24_unorm_*` to understand byte-lane conventions.

## `sources/graphics/mesa/src/util/format/u_format_zs.h`

- **Purpose:** Public declarations for depth/stencil format conversion helpers implemented in `u_format_zs.c`.
- **Important symbols/configuration:**
  - Declares the full conversion surface area for Z16/Z24/Z32, mixed Z+S formats, and alias helpers (`x24s8`, `s8x24`, `x32_s8x24`).
  - Uses `restrict` on row pointers and explicit row stride/size (`width`, `height`) contract.
  - C/C++ compatibility via `extern "C"`.
- **Dependencies:** `util/compiler.h`, `c99_compat.h` for portability/compiler annotations and C99 types.
- **Integration role:** ABI/header boundary consumed by other util/format code and generated format dispatch logic.
- **Risks / gotchas:**
  - Prototype typo: last declaration uses `dst_sride` (spelling) instead of `dst_stride`; harmless at ABI level but easy to propagate confusion.
  - Header exposes functions that are unimplemented at runtime (`z16_unorm_s8_uint_*` -> `UNREACHABLE` in C file), so call-site filtering is required.
- **Study notes:** Naming is systematic and maps directly to data layout semantics; this header is a good index before diving into implementation details.

## `sources/graphics/mesa/src/util/format/u_formats.h`

- **Purpose:** Core shared format definitions for Gallium/Mesa util layer (swizzle enums, channel masks, generic color union).
- **Important symbols/configuration:**
  - `enum pipe_swizzle` (`X/Y/Z/W/0/1/NONE`) drives component remapping rules.
  - Channel masks include color and depth/stencil bits: `PIPE_MASK_Z`, `PIPE_MASK_S`, `PIPE_MASK_ZS`, `PIPE_MASK_RGBAZS`.
  - `union pipe_color_union` offers typed views (`float`, `int`, `uint`) for 4-component values.
- **Dependencies:** `util/detect.h`, generated format metadata in `util/format/u_format_gen.h`.
- **Integration role:** Foundational types/macros used across format description, swizzle logic, and conversion code (including Z/S utilities).
- **Risks / gotchas:**
  - `pipe_color_union` relies on union type-punning conventions; behavior is compiler/platform-sensitive if misused outside expected patterns.
  - Mask constants are low-level protocol; incorrect mixing of RGBA vs Z/S masks can cause subtle channel handling bugs.
- **Study notes:** Treat this header as the semantic vocabulary layer; `u_format_zs.c` is one concrete implementation consumer of these broader format conventions.

