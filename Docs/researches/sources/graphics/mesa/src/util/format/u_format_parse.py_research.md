# Research: sources/graphics/mesa/src/util/format/u_format_parse.py

Source group: `group-021780-028fb1434ced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/format/u_format.yaml`
- **Purpose:** Canonical Mesa/Gallium format registry; each YAML entry defines one `PIPE_FORMAT_*` with enough metadata to generate tables and conversion code.
- **Important symbols/config:** `name`, `layout`, `sublayout`, `block.{width,height,depth}`, `channels`, `swizzles`, `colorspace`, `subsampling`, endian-specific `little_endian`/`big_endian` channel+swizzle overrides, and aliases.
- **Dependencies:** Consumed by parser/generator scripts (notably `u_format_parse.py`, `u_format_pack.py`); coupled to `enum pipe_format` in `u_formats.h` (explicitly documented).
- **Integration role:** Source of truth across render targets, depth/stencil, YUV planar/subsampled, and compressed families (S3TC, RGTC/LATC, ETC, BPTC, ASTC, ATC, etc.).
- **Risks:** Enum drift vs YAML; endian alias/swizzle mistakes; special-case entries with “lying” block geometry (hardware-specific packed YUV) can confuse generic code paths.
- **Study notes:** Track by families + layout type (`plain`, `subsampled`, `planar2/3`, `other`, compressed layouts) rather than individual formats.

## `sources/graphics/mesa/src/util/format/u_format_bptc.c`
- **Purpose:** BPTC codec glue implementing Mesa format hooks for unpack/pack/fetch in UNORM/SRGB/HDR float variants.
- **Important symbols/config:** Function groups per format class: `bptc_rgba_unorm_*`, `bptc_srgba_*`, `bptc_rgb_float_*`, `bptc_rgb_ufloat_*`; core codec calls `compress_*`, `decompress_*`, `fetch_*_from_block`.
- **Dependencies:** `u_format_pack.h` row converters, `format_srgb.h`, `u_math.h`, and `texcompress_bptc_tmp.h` codec internals.
- **Integration role:** Bridges block codec outputs to Mesa’s generic row/rect format interfaces (8-unorm and float paths).
- **Risks:** Several heap allocations are unchecked (`malloc`); temporary buffers can be large (`width*height*4*...`); block-address math in fetch helpers is dense and easy to misuse.
- **Study notes:** Focus on conversion staging: compressed block <-> temporary RGBA8/float <-> util row converters.

## `sources/graphics/mesa/src/util/format/u_format_bptc.h`
- **Purpose:** Public declarations for BPTC format helper entrypoints.
- **Important symbols/config:** Prototypes for unpack/pack/fetch for four BPTC variants and two destination domains (`rgba_8unorm`, `rgba_float`).
- **Dependencies:** `util/compiler.h`, `c99_compat.h`, C++ extern guards.
- **Integration role:** Header contract used by format table/codegen wiring.
- **Risks:** API is large and repetitive; implementation/prototype drift is possible.
- **Study notes:** Function naming scheme directly encodes format + operation + destination type.

## `sources/graphics/mesa/src/util/format/u_format_etc.c`
- **Purpose:** ETC1 RGB8 decode-side implementation for Mesa format hooks.
- **Important symbols/config:** Includes `texcompress_etc_tmp.h` with macro specialization; provides unpack to `rgba_8unorm`/float and per-texel fetch; pack functions assert unsupported.
- **Dependencies:** `u_format_etc.h`, `u_math.h`, `u_debug.h`, template codec.
- **Integration role:** Enables ETC1 sampling/decompression paths where encode is not provided.
- **Risks:** `pack_*` are hard-fail (`assert(0)`); block stepping assumes 4x4/8-byte ETC1 layout and relies on caller correctness for extents/strides.
- **Study notes:** Good minimal example of a decode-only compressed format backend.

## `sources/graphics/mesa/src/util/format/u_format_etc.h`
- **Purpose:** ETC1 function declarations.
- **Important symbols/config:** Prototypes for unpack/pack/fetch in both `rgba_8unorm` and float.
- **Dependencies:** `c99_compat.h`.
- **Integration role:** Shared interface for ETC1 handlers in format dispatch.
- **Risks:** Header exposes pack APIs that current C file intentionally does not implement (asserts).
- **Study notes:** Keep in mind this is interface completeness, not encode capability completeness.

## `sources/graphics/mesa/src/util/format/u_format_fxt1.c`
- **Purpose:** Full FXT1 compressor/decompressor plus Mesa wrapper entrypoints.
- **Important symbols/config:** Core encoder pipeline (`fxt1_quantize_*`, `fxt1_encode`), decoder modes (`fxt1_decode_1*`), 8x4 block geometry, 128-bit block size, many quantization constants/macros.
- **Dependencies:** `u_format_pack.h`, `u_format.h`, `u_format_fxt1.h`, `format_srgb.h`, `u_math.h`.
- **Integration role:** Implements legacy FXT1 format support for block fetch, unpack to unorm/float, and pack from unorm/float.
- **Risks:** Very old, complex, macro-heavy code; silent early returns on allocation failure; multiple heuristic paths and magic constants; potential behavioral footguns in alpha handling and mode selection.
- **Study notes:** Read decode path first (`fxt1_decode_1` + mode handlers), then encoder heuristics; they are intentionally approximate and not optimized.

## `sources/graphics/mesa/src/util/format/u_format_fxt1.h`
- **Purpose:** Public API for FXT1 format helpers.
- **Important symbols/config:** Separate RGB vs RGBA entrypoints; both `*_8unorm` and float pack/unpack/fetch variants.
- **Dependencies:** `util/compiler.h`, `c99_compat.h`, extern C guards.
- **Integration role:** Declares functions used by format dispatch table.
- **Risks:** Large API surface increases maintenance burden.
- **Study notes:** Naming symmetry mirrors implementation groupings in `u_format_fxt1.c`.

## `sources/graphics/mesa/src/util/format/u_format_latc.c`
- **Purpose:** LATC1/LATC2 handlers built mostly on RGTC helpers, with luminance/alpha swizzle semantics.
- **Important symbols/config:** `latc1_*` and `latc2_*` for unorm/snorm; many operations delegate to `util_format_rgtc*`/`util_format_rxtc*`; manual float unpack/fetch paths replicate L to RGB.
- **Dependencies:** `u_format_rgtc.h`, `util/rgtc.h`, `u_math.h`, plus latc/rgtc headers.
- **Integration role:** Provides LATC compatibility via RGTC primitives and format-specific channel interpretation.
- **Risks:** Several snorm `*_8unorm` functions are stubs printing `__func__`; one float pointer expression in `latc2_snorm_unpack_rgba_float` is hard to read and error-prone due cast/arithmetic precedence.
- **Study notes:** Treat LATC here as “RGTC codec + channel remap policy”.

## `sources/graphics/mesa/src/util/format/u_format_latc.h`
- **Purpose:** LATC API declarations (latc1/latc2, unorm/snorm).
- **Important symbols/config:** Full matrix of fetch/unpack/pack for 8-unorm and float destinations.
- **Dependencies:** `c99_compat.h`.
- **Integration role:** Contract layer for LATC dispatch wiring.
- **Risks:** Declared APIs include paths that are currently placeholder/stubbed in C.
- **Study notes:** Compare header completeness with implementation maturity before assuming capability.

## `sources/graphics/mesa/src/util/format/u_format_other.c`
- **Purpose:** Handwritten converters for special non-generic formats not well covered by autogenerated plain-format packers.
- **Important symbols/config:** RGB shared-exponent (`r9g9b9e5`), packed float (`r11g11b10f`), D3D `R8G8Bx_SNORM` derivation, and padded `X6R10...A10` conversions; each has unpack/pack/fetch in float and/or 8-unorm forms.
- **Dependencies:** `u_math.h`, `format_rgb9e5.h`, `format_r11g11b10f.h`, byte/float helpers.
- **Integration role:** Fills gaps where codegen cannot or should not generate exact behavior.
- **Risks:** Direct cast loads/stores from byte pointers may be alignment-sensitive on strict architectures; `r8g8bx_derive` assumes valid normal-map inputs (domain concerns if data is out-of-range).
- **Study notes:** These are format-specific correctness paths; use as reference for adding future “other” formats.

## `sources/graphics/mesa/src/util/format/u_format_other.h`
- **Purpose:** Declarations for special-format helpers implemented in `u_format_other.c`.
- **Important symbols/config:** Prototypes grouped by format family (`r9g9b9e5`, `r11g11b10`, `r8g8bx`, `x6r10...a10`).
- **Dependencies:** `util/compiler.h`, `c99_compat.h`.
- **Integration role:** Export boundary for handwritten conversion routines.
- **Risks:** Any mismatch with generated/common naming conventions can break table hookups.
- **Study notes:** Header is a concise index of all non-autogenerated plain-format converters.

## `sources/graphics/mesa/src/util/format/u_format_pack.py`
- **Purpose:** Code generator that emits C pack/unpack/fetch functions for supported plain formats.
- **Important symbols/config:** `conversion_expr` (core type/colorspace conversion logic), `generate_*` emitters, endian handling via `print_channels`, support filters via `is_format_supported`/`is_format_hand_written`.
- **Dependencies:** `u_format_parse` model/constants; emits includes for math/sRGB/format utility headers.
- **Integration role:** Produces bulk of routine format conversion code, while excluding handwritten/special layouts.
- **Risks:** Generator complexity and many implicit assumptions (plain layout, supported float sizes, swizzle rules); output depends on caller-provided `sys.stdout2` side channel.
- **Study notes:** Start with `generate()` flow, then drill into `conversion_expr` to understand all conversion semantics.

## `sources/graphics/mesa/src/util/format/u_format_parse.py`
- **Purpose:** YAML parser and validator that converts `u_format.yaml` entries into structured `Format`/`Channel` objects for generators.
- **Important symbols/config:** strict `consume*` validators, `Channel`/`Format` classes, swizzle/type maps, endian handling, format classification helpers (`is_array`, `is_bitmask`, `is_compressed`, etc.), SRGB↔linear equivalence mapping.
- **Dependencies:** `yaml` (safe loader), `copy`, constants shared with generators.
- **Integration role:** Front-end normalization/validation layer for all format codegen scripts.
- **Risks:** Strict schema checks can fail hard on minor YAML deviations; big-endian bitmask channel/swizzle remap is explicitly acknowledged as historical/fragile behavior.
- **Study notes:** For debugging generation issues, inspect `Format.__init__` parsing and post-processing (aliases, channel shifts, endian transforms) first.

