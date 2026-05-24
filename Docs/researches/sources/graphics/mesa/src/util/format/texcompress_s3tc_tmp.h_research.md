# Research: sources/graphics/mesa/src/util/format/texcompress_s3tc_tmp.h

Source group: `group-021779-a4616e560350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/util/format/format_utils.h`

- **Purpose:** Inline low-level numeric conversion helpers for pixel channel representations (UNORM/SNORM, signed/unsigned integer, float, half).
- **Important symbols/config:**
  - `EXTEND_NORMALIZED_INT` macro for bit-depth upscaling by replication/linear extension.
  - Conversion family: `_mesa_unorm_to_float`, `_mesa_float_to_unorm`, `_mesa_snorm_to_float`, `_mesa_float_to_snorm`, and cross-bit-depth helpers like `_mesa_unorm_to_unorm`.
  - Clamping/rounding behavior is explicit, using even-rounding helpers.
- **Dependencies:** `util/half_float.h`, `util/rounding.h`, plus utility macros/functions (`u_uintN_max`, `u_intN_max`, `CLAMP`, `MIN2`, `assert`).
- **Integration role:** Shared utility layer used by generated/manual pack/unpack code paths to enforce consistent quantization and saturation semantics.
- **Risks / gotchas:**
  - A few signatures/returns are easy to misuse (`_mesa_float_to_signed` returns `unsigned` but computes signed range).
  - `_mesa_half_to_unsigned` path appears suspicious (`_mesa_float_to_half(src)` on a half input); worth verifying in upstream call sites/tests.
  - Bit-width assumptions rely on callers passing sane `src_bits/dst_bits`.
- **Study notes:** Focus on rounding policy (round-to-even), negative SNORM handling, and how up/down bit-depth conversion avoids overflow with 64-bit fallback.

---

## FILE: `sources/graphics/mesa/src/util/format/meson.build`

- **Purpose:** Build orchestration for `util/format` sources and generated format metadata/code.
- **Important symbols/config:**
  - `files_mesa_format` lists core C sources for format handling and compressed codecs.
  - `custom_target` generators:
    - `u_format_gen.h` (`--enums`)
    - `u_format_pack.h` (`--header`)
    - `u_format_table.c` (full table/code)
  - `idep_mesautilformat = declare_dependency(sources: u_format_gen_h)`.
- **Dependencies:** Python generator stack (`u_format_table.py`, `u_format.yaml`, `u_format_pack.py`, `u_format_parse.py`) via `prog_python`.
- **Integration role:** Connects declarative format spec (`u_format.yaml`) to compiled runtime tables/APIs.
- **Risks / gotchas:**
  - Generator drift can silently change ABI/behavior.
  - Build reproducibility depends on deterministic Python scripts and input ordering.
- **Study notes:** To understand format behavior, inspect generated `u_format_*` artifacts alongside this build glue.

---

## FILE: `sources/graphics/mesa/src/util/format/texcompress_bptc_tmp.h`

- **Purpose:** Template-style shared implementation of BPTC/BC6H/BC7 block decode and basic encode routines (UNORM + float/signed-float variants).
- **Important symbols/config:**
  - Core mode/bit-layout tables: `bptc_unorm_modes`, `bptc_float_modes`, `partition_table1/2`, `anchor_indices`.
  - Bitstream primitives: `extract_bits`, `write_bits`, `bit_writer`.
  - Decode pipeline:
    - UNORM: `fetch_rgba_unorm_from_block`, `decompress_rgba_unorm[_block]`
    - Float/FP16: `fetch_rgb_float_from_block`, `decompress_rgb_float[_block]`, `decompress_rgb_fp16[_block]`
  - Encode helpers:
    - UNORM block compression: endpoint estimation/index writing and `compress_rgba_unorm[_block]`
    - Float block compression: `compress_rgb_float[_block]`
- **Dependencies:** `util/bitscan.h`, `util/format_srgb.h`, `util/half_float.h`, `util/u_math.h`, plus `ffs`, `util_sign_extend`, `FP16_ONE`, `MIN2`.
- **Integration role:** Included by multiple translation units to materialize concrete BPTC codec entrypoints without duplicating logic.
- **Risks / gotchas:**
  - Very bit-offset-sensitive; small mistakes break whole-block decode.
  - Many reserved/anchor special cases; correctness depends on spec-faithful tables.
  - Compression is heuristic/fast, not necessarily optimal quality.
- **Study notes:** Start with mode selection and endpoint extraction, then trace index-bit handling (anchor bit-count reduction) and interpolation weights.

---

## FILE: `sources/graphics/mesa/src/util/format/texcompress_etc_tmp.h`

- **Purpose:** ETC1 block decoder template used by Mesa/Gallium wrappers.
- **Important symbols/config:**
  - `struct TAG(etc1_block)` caches parsed block fields.
  - Base color decode helpers for differential/individual modes.
  - `TAG(etc1_modifier_tables)` and per-texel modifier application.
  - Main API in snippet: `etc1_unpack_rgba8888`.
- **Dependencies:** Macro-templated identifiers/types (`TAG(...)`, `UINT8_TYPE`) supplied by includer; uses `MIN2`, `uint32_t`.
- **Integration role:** Reusable include-time implementation for different naming/type contexts, avoiding duplicate ETC1 logic.
- **Risks / gotchas:**
  - Template macros must be defined correctly by includers.
  - Bit ordering in `pixel_indices` extraction is easy to misread.
- **Study notes:** Understand ETC1 two-subblock model (`flipped`), then verify index reconstruction (`idx`) and modifier table selection.

---

## FILE: `sources/graphics/mesa/src/util/format/texcompress_s3tc_tmp.h`

- **Purpose:** Shared S3TC/DXT decode + software encode implementation (DXT1/3/5).
- **Important symbols/config:**
  - Decode primitives: `dxt135_decode_imageblock`, `fetch_2d_texel_*`.
  - Encode pipeline:
    - Color endpoint search/refine: `encodedxtcolorblockfaster`, `fancybasecolorsearch`, `storedxtencodedblock`
    - DXT5 alpha encoding: `encodedxt5alpha`, `writedxt5encodedalphablock`
    - Top-level encoders: `tx_compress_dxt1/3/5`, `tx_compress_dxtn`
  - Heuristic weights: `REDWEIGHT`, `GREENWEIGHT`, `BLUEWEIGHT`, alpha cutoff `ALPHACUT`.
- **Dependencies:** `util/glheader.h` types/constants/macros (GL enums, `GLubyte`, `UNREACHABLE`, etc.).
- **Integration role:** CPU fallback/reference compressor/decompressor path for S3TC family in util format stack.
- **Risks / gotchas:**
  - Heuristic encoder quality can vary; not rate-distortion optimal.
  - Many legacy branches and edge-case paths increase maintenance risk.
  - Potential endian/packing assumptions are called out in comments.
- **Study notes:** For reliability work, prioritize decoder correctness first; for quality/perf work, focus on endpoint selection and alpha-mode choice logic.

---

## FILE: `sources/graphics/mesa/src/util/format/u_format.c`

- **Purpose:** Runtime format utility implementation: format queries, swizzle utilities, rect copy, generic format translation, and unpack-table initialization.
- **Important symbols/config:**
  - Core data movement: `util_copy_rect`, `util_format_read_4*`, `util_format_write_4*`.
  - Format property predicates (`util_format_is_*`, alpha/luminance/intensity checks, etc.).
  - Conversion engine: `util_format_translate` / `util_format_translate_3d` with specialized paths (ZS, 8unorm, sint, uint, float).
  - Compatibility fast-path: `util_is_format_compatible` -> raw memcpy.
  - Arch dispatch: `util_format_unpack_table_init` selects NEON unpackers when available.
  - Misc helpers: swizzle composition/apply, RGB<->BGR mapping, tilesize selection.
- **Dependencies:** `u_format.h` API/types, generated format descriptions/pack/unpack tables, `c11/threads.h` (`call_once`), arch detection/perf trace utilities.
- **Integration role:** Central glue used across Gallium/Mesa whenever pixels are copied, unpacked, repacked, or format-converted on CPU.
- **Risks / gotchas:**
  - Conversion paths allocate temp buffers; OOM returns false in some branches.
  - Correctness depends on pack/unpack function pointer availability for each format.
  - Block-compressed/ZS formats have special logic; mismatched assumptions can cause subtle corruption.
- **Study notes:** Trace `util_format_translate` by branch type; it is the key control flow for software format conversion behavior.

---

## FILE: `sources/graphics/mesa/src/util/format/u_format.h`

- **Purpose:** Public core header defining format metadata model, pack/unpack interfaces, query helpers, and inline utilities.
- **Important symbols/config:**
  - Fundamental enums/structs:
    - `util_format_layout`, `util_format_type`, `util_format_colorspace`
    - `util_format_description`, `util_format_pack_description`, `util_format_unpack_description`
  - Function contracts for descriptor lookup and pack/unpack dispatch.
  - Extensive inline queries (`util_format_is_*`, block geometry/stride helpers, colorspace/channel helpers).
  - Conversion helpers (srgb/linear mapping, depth/stencil extraction, luminance/intensity to red mapping).
- **Dependencies:** `u_formats.h` for `enum pipe_format`, debug/assert utilities, `c99_compat.h`.
- **Integration role:** Shared ABI contract for all util-format implementations and callers; generated tables conform to this schema.
- **Risks / gotchas:**
  - Many helpers assume valid `pipe_format`; some rely on assertions rather than hard runtime checks.
  - Subtle differences between “channels stored” vs swizzled output can confuse callers.
- **Study notes:** Treat this file as the canonical format data model; read it before diving into generated tables or codec-specific code.

