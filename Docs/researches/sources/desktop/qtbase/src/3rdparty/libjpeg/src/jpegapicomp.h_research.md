# Research: sources/desktop/qtbase/src/3rdparty/libjpeg/src/jpegapicomp.h

Source group: `group-014001-e9465014b4d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jidctint.c`

- **Purpose**
  - Integer, high-accuracy inverse DCT implementation for lossy decode (`DCT_ISLOW_SUPPORTED`), including dequantization.
  - Implements standard 8x8 IDCT plus many direct scaled-IDCT variants (output sizes 3x3..16x16, plus 5/6/7/9..16 in this file).

- **Important symbols/config**
  - `_jpeg_idct_islow()` is the core 8x8 path.
  - Scaled entry points: `_jpeg_idct_7x7`, `_jpeg_idct_6x6`, `_jpeg_idct_5x5`, `_jpeg_idct_3x3`, `_jpeg_idct_9x9` ... `_jpeg_idct_16x16`.
  - Compile-time controls: `DCT_ISLOW_SUPPORTED`, `IDCT_SCALING_SUPPORTED`, `DCTSIZE == 8`, `BITS_IN_JSAMPLE`, `CONST_BITS`, `PASS1_BITS`.
  - Numeric macros: `DEQUANTIZE`, `MULTIPLY`, precomputed `FIX_*` constants, `RIGHT_SHIFT/DESCALE`, `IDCT_range_limit()` clipping.

- **Dependencies**
  - Internal headers: `jinclude.h`, `jpeglib.h`, `jdct.h`.
  - Relies on internal integer math conventions/macros from `jpegint.h` (`RIGHT_SHIFT`, `LEFT_SHIFT`, `SHIFT_TEMPS`, `RANGE_MASK`).

- **Integration role**
  - Decoder’s inverse-DCT method table points to these functions per component/scale.
  - Central to output scaling without separate resample step for supported NxN outputs.

- **Risks**
  - Very sensitive to overflow/precision assumptions (`BITS_IN_JSAMPLE + CONST_BITS + PASS1_BITS <= 26`).
  - Any macro/config mismatch (shift semantics, `DCTSIZE`, constant precision) can cause subtle artifacts.
  - Large, hand-optimized arithmetic code is hard to audit/modify safely.

- **Study notes**
  - Read `_jpeg_idct_islow()` first (two-pass column/row pattern + zero-AC shortcuts), then compare one reduced and one enlarged routine to see scaling pattern reuse.
  - Track where “fudge factors” are added before final descale in scaled variants.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jidctred.c`

- **Purpose**
  - Reduced-output IDCT for 4x4, 2x2, and 1x1 from an 8x8 block (`IDCT_SCALING_SUPPORTED`).

- **Important symbols/config**
  - Entry points: `_jpeg_idct_4x4`, `_jpeg_idct_2x2`, `_jpeg_idct_1x1`.
  - Reuses `CONST_BITS/PASS1_BITS`, `DEQUANTIZE`, `MULTIPLY`, fixed constants tuned for reduced kernels.
  - Aggressive column skipping and AC-zero shortcuts because some frequencies are irrelevant at low output sizes.

- **Dependencies**
  - Same internal stack as `jidctint.c`: `jinclude.h`, `jpeglib.h`, `jdct.h`, plus shift/range macros.

- **Integration role**
  - Fast-path decode when requested IDCT scale is 1/2, 1/4, or 1/8-ish mappings.
  - Complements `jidctint.c` scaled routines; chosen by IDCT manager based on decompressor scale.

- **Risks**
  - Easy to introduce off-by-one/rounding bias due to custom descale exponents (`+1`, `+2` terms).
  - Skipping columns relies on exact understanding of which coefficients affect reduced outputs.

- **Study notes**
  - Compare each reduced kernel against full 8x8 even/odd decomposition to see what was algebraically eliminated.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jinclude.h`

- **Purpose**
  - Internal include hub for system headers/config and portability wrappers; not for external apps.

- **Important symbols/config**
  - Includes `jconfig.h`, `jconfigint.h`, defines `JCONFIG_INCLUDED`.
  - Cross-platform wrappers: `SNPRINTF`, `GETENV_S`, `PUTENV_S`.
  - Feature guards: `NO_GETENV`, `NO_PUTENV`, `_MSC_VER`, `_WIN32`.

- **Dependencies**
  - Standard C headers (`stddef.h`, `stdlib.h`, `stdio.h`, `string.h`, `errno.h` where needed).

- **Integration role**
  - Normalizes libc/environment APIs so core modules (for example `jmemmgr.c`) can use one interface.

- **Risks**
  - Environment helper semantics differ subtly from native APIs; callers must handle return codes correctly.
  - `PUTENV_S` fallback returns `errno` after `setenv`, which may be stale if not checked carefully.

- **Study notes**
  - Track where `GETENV_S` is used (`JPEGMEM` handling) to understand runtime memory tuning path.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jlossls.h`

- **Purpose**
  - Shared internal declarations for lossless JPEG compressor/decompressor modules.

- **Important symbols/config**
  - `JDIFF`-based buffer allocation macro `ALLOC_DARRAY`.
  - Predictor macros `PREDICTOR1..7` (JPEG lossless Table H.1 formulas).
  - Lossless engine structs:
    - `jpeg_lossless_compressor` with per-component `predict_difference[]`.
    - `jpeg_lossless_decompressor` with per-component `predict_undifference[]`.
  - Conditional compile gates: `C_LOSSLESS_SUPPORTED`, `D_LOSSLESS_SUPPORTED`.

- **Dependencies**
  - `jpeglib.h`, `jsamplecomp.h`, memory manager via `cinfo->mem`.

- **Integration role**
  - Defines the “DCT interface replacement” used in lossless mode while keeping pipeline shape compatible with lossy framework.

- **Risks**
  - Predictor arithmetic uses signed intermediates; wrong shift/sign assumptions can break reversibility.
  - Lossless paths are often less-tested than baseline lossy in downstream consumers.

- **Study notes**
  - Map predictor macros to actual encode/decode method implementations to verify symmetry.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jmemmgr.c`

- **Purpose**
  - Core, system-independent memory manager: pool allocator + virtual array manager + backing-store windowing control.

- **Important symbols/config**
  - Manager struct `my_memory_mgr` with pool lists, virtual array lists, accounting.
  - Allocators: `alloc_small`, `alloc_large`, `alloc_sarray`, `alloc_barray`.
  - Virtual arrays: `request_virt_*`, `realize_virt_arrays`, `access_virt_*`, backing-store I/O helpers.
  - Lifecycle: `free_pool`, `self_destruct`, `jinit_memory_mgr`.
  - Alignment and sizing controls: `ALIGN_SIZE`, `MAX_ALLOC_CHUNK`, `round_up_pow2()`, `first_pool_slop/extra_pool_slop`.
  - Runtime override via `JPEGMEM` env var.

- **Dependencies**
  - `jmemsys.h` system hooks (`jpeg_get_small/large`, `jpeg_mem_available`, `jpeg_open_backing_store`, init/term).
  - Error/reporting macros from core headers (`ERREXIT*`).
  - Precision-sensitive sample sizing for 8/12/16-bit paths.

- **Integration role**
  - Fundamental allocator for nearly all codec modules; also enables large-image operation with virtual arrays/backing store.

- **Risks**
  - High complexity around overflow, alignment, and chunk calculations.
  - Virtual array access contract (`maxaccess`, write/read ordering, pre-zero behavior) is strict; misuse triggers hard errors.
  - Backing-store correctness depends on platform-specific `jmemsys` implementation quality.

- **Study notes**
  - Best reading order: `jinit_memory_mgr` -> allocators -> virtual array request/realize/access -> teardown.
  - Focus on `first_undef_row`, `dirty`, and `cur_start_row` state transitions.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jmemnobs.c`

- **Purpose**
  - Minimal system-dependent memory backend: malloc/free only, no backing store.

- **Important symbols/config**
  - Implements required `jmemsys` hooks directly with `MALLOC`/`free`.
  - `jpeg_mem_available()` enforces `max_memory_to_use` if set, else returns requested max.
  - `jpeg_open_backing_store()` always errors (`JERR_NO_BACKING_STORE`).
  - `jpeg_mem_init/term` are trivial.

- **Dependencies**
  - `jinclude.h`, `jpeglib.h`, `jmemsys.h`.

- **Integration role**
  - Default simple backend for environments with enough RAM/VM or where temp-file backing isn’t desired.

- **Risks**
  - If memory estimate is optimistic and virtual arrays need spill, decode/encode fails hard due to no backing store.
  - Behavior depends on callers setting realistic `max_memory_to_use`.

- **Study notes**
  - Pair this with `jmemmgr.c` to understand where “system-independent” logic expects optional spill support.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jmemsys.h`

- **Purpose**
  - Contract between `jmemmgr.c` (portable core) and platform-specific memory/backing-store layer.

- **Important symbols/config**
  - Required hooks: `jpeg_get/free_small`, `jpeg_get/free_large`, `jpeg_mem_available`, `jpeg_open_backing_store`, `jpeg_mem_init/term`.
  - `MAX_ALLOC_CHUNK` default and assumptions.
  - `backing_store_info` interface (read/write/close function pointers + temp file fields).

- **Dependencies**
  - Uses core types (`j_common_ptr`, `FILE`, etc.) from main headers.

- **Integration role**
  - Single abstraction boundary allowing multiple memory backends without changing core allocator logic.

- **Risks**
  - Misimplemented hooks can corrupt virtual arrays silently.
  - Overestimating available memory can cause late failures; underestimating only hurts performance.

- **Study notes**
  - Treat as an ABI-like internal interface: custom ports must satisfy invariants expected by `jmemmgr.c`.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jmorecfg.h`

- **Purpose**
  - Core internal configuration/types/options header for libjpeg-turbo build behavior.

- **Important symbols/config**
  - Fundamental types: `JSAMPLE`, `J12SAMPLE`, `J16SAMPLE`, `JCOEF`, `JDIMENSION`, `INT16/INT32`, `boolean`.
  - Compile-time feature flags: lossy/lossless/progressive/IDCT scaling/etc.
  - Color component layout constants and extended pixel-format maps.
  - Performance knobs: `MULTIPLIER`, `FAST_FLOAT`.
  - Linkage macros: `METHODDEF`, `LOCAL`, `GLOBAL`, `EXTERN`, `JMETHOD`.

- **Dependencies**
  - Guards for conflicts with X11/Windows/Qt headers (`XMD_H`, `_BASETSD_H*`, `QGLOBAL_H`).

- **Integration role**
  - Governs which modules are compiled and how types/ABI-visible symbols behave across the entire library.

- **Risks**
  - Changing flags/types can break ABI, SIMD assumptions, regression expectations, or interoperability.
  - Some options are intentionally “legacy” and unsafe to tweak in modern builds (RGB_* macros).

- **Study notes**
  - For behavior questions, check this file first: many “why is module X present?” answers are here.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jpeg_nbits.h`

- **Purpose**
  - Chooses implementation for “number of bits needed to represent value” helper used in entropy coding paths.

- **Important symbols/config**
  - `JPEG_NBITS(x)` and `JPEG_NBITS_NONZERO(x)` macros.
  - Selects CLZ/BSR intrinsic path (`USE_CLZ_INTRINSIC`) on Arm (and related MSVC targets) unless Thumb-v1 constraints.
  - Fallback uses external 64K lookup table `jpeg_nbits_table`.

- **Dependencies**
  - Compiler/arch predefined macros (`__GNUC__`, `__arm__`, `_M_ARM64`, etc.).
  - Intrinsics: `__builtin_clz` or `_CountLeadingZeros`.

- **Integration role**
  - Micro-optimization and memory-footprint tradeoff in Huffman/arithmetic-related bit length calculations.

- **Risks**
  - Intrinsic behavior requires nonzero input for `*_NONZERO`; macro wrappers handle zero separately.
  - Architecture/compiler detection mistakes could pick suboptimal or unsupported path.

- **Study notes**
  - Useful place to understand the 64KB table-vs-intrinsic tradeoff rationale.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jpegapicomp.h`

- **Purpose**
  - Internal compatibility macro shim across libjpeg API versions (`JPEG_LIB_VERSION >= 70` vs older).

- **Important symbols/config**
  - Field alias macros for scaled DCT sizes and image dimensions (`_DCT_*`, `_jpeg_width/_jpeg_height`).
  - Error code compatibility alias (`JERR_ARITH_NOTIMPL`).

- **Dependencies**
  - `JPEG_LIB_VERSION` and struct field naming differences in public API headers.

- **Integration role**
  - Lets internal/shared code compile against multiple libjpeg ABI generations with one source path.

- **Risks**
  - Subtle bugs if a caller assumes direct field names and bypasses these aliases in compatibility code.

- **Study notes**
  - Keep in mind when backporting/upstreaming patches across libjpeg version lines.

---

## `sources/desktop/qtbase/src/3rdparty/libjpeg/src/jpegint.h`

- **Purpose**
  - Main internal interface header for codec modules: shared types, module structs, function prototypes, utility macros.

- **Important symbols/config**
  - Internal data/state: `JDIFF*` types, `J_BUF_MODE`, compressor/decompressor global state constants (`CSTATE_*`, `DSTATE_*`).
  - Core arithmetic/types: `JLONG`, `JUINTPTR`, `LEFT_SHIFT`, `RIGHT_SHIFT`, `SHIFT_TEMPS`.
  - Defines internal module vtables/structs for master control, coef, entropy, IDCT, upsampler, colorspace, etc.
  - Declares all `jinit_*` module entry points and common helpers (`jzero_far`, copy routines).

- **Dependencies**
  - Sits atop `jpeglib` types and compile flags from `jmorecfg.h`.
  - Used by almost every internal `.c` file.

- **Integration role**
  - Central “wiring contract” for the modular pipeline in both compression and decompression (lossy and lossless).

- **Risks**
  - Structural layout changes can ripple widely; this is effectively internal ABI.
  - Shift/macro semantics are correctness-critical across DCT/entropy/math code.

- **Study notes**
  - For architecture comprehension, use this as the map, then open each `jinit_*` module implementation in call order from API entry points.

