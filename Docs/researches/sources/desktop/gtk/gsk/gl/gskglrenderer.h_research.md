# Research: sources/desktop/gtk/gsk/gl/gskglrenderer.h

Source group: `group-010499-ae0d9de80da5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gl/fp16.c`

- **Purpose:** Dispatch layer for float32↔float16 conversion APIs. Provides scalar C implementations and selects F16C-accelerated paths when available.
- **Important symbols/configuration:** `HAVE_F16C`; public entry points `float_to_half4`, `half_to_float4`, `float_to_half`, `half_to_float`; scalar backends `*_c`; accelerated backends `*_f16c`.
- **CPU feature selection:**
  - MSVC path uses runtime CPUID check (`have_f16c_msvc()`) with one-time init via `g_once_init_enter/leave`.
  - GCC/Clang ELF path uses `ifunc` resolvers (`resolve_*`) + `__builtin_cpu_supports("f16c")`.
  - Non-F16C builds alias/forward directly to scalar functions (special-case wrappers on Darwin/MSVC where aliases are not used).
- **Dependencies:** `config.h`, `fp16private.h`, GLib (`gboolean`, `gsize`, one-time init helpers), compiler attributes (`ifunc`, `alias`, `no_sanitize_address`).
- **Integration role:** Central ABI-stable conversion surface used by GL code; callers use generic names and get best available implementation transparently.
- **Risks:** Platform/compiler complexity in dispatch code (`ifunc`/alias support differences), and subtle runtime-feature detection bugs can silently force slow path or call unsupported instructions.

## `sources/desktop/gtk/gsk/gl/fp16i.c`

- **Purpose:** SIMD/F16C implementations of conversion routines for better throughput on supported x86 CPUs.
- **Important symbols/configuration:** Compiled only under `HAVE_F16C`; intrinsics-based functions `float_to_half4_f16c`, `half_to_float4_f16c`, `float_to_half_f16c`, `half_to_float_f16c`; alignment helper `ALIGNED`.
- **Core behavior:** Uses `_mm_cvtps_ph` and `_mm_cvtph_ps` for packed conversion; processes prefix scalarly until 16-byte alignment, then vector chunks, then scalar tail.
- **Dependencies:** `<immintrin.h>`, GLib pointer macros/types, scalar fallbacks `*_c` from `fp16.c`.
- **Integration role:** Performance backend selected by dispatch in `fp16.c`; not typically called directly by higher layers.
- **Risks:** 
  - Vector loop condition `j + 4 < n` skips exact-4 remainder vectorization (performance inefficiency).
  - Uses aligned store `_mm_store_ps` in some paths, so alignment assumptions must hold where used.
  - x86/F16C-specific code path increases portability/test matrix burden.

## `sources/desktop/gtk/gsk/gl/fp16private.h`

- **Purpose:** Private fp16 contract: constants, inline scalar bit-conversion primitives, and declarations for scalar/SIMD/public conversion functions.
- **Important symbols/configuration:** `FP16_ZERO`, `FP16_ONE`, `FP16_MINUS_ONE`; `half_to_float_one`, `float_to_half_one`; declarations for `*_c`, `*_f16c`, and dispatched `*` APIs.
- **Conversion model:** Bit-manipulation implementation assumes IEEE-754 layout; comment notes “without infinity”; overflow path saturates to `0x7FFF`.
- **Dependencies:** GLib (`guint`, `guint16`, `G_BEGIN_DECLS`), compiler inline semantics.
- **Integration role:** Shared internal API boundary between dispatch (`fp16.c`) and SIMD backend (`fp16i.c`); likely included by other GL internals needing constants/inlines.
- **Risks:** Type-punning via pointer casts (`*(guint*)&x`, `*(float*)&x`) can violate strict-aliasing rules on some compilers/settings; behavior assumes float format/endianness expectations.

## `sources/desktop/gtk/gsk/gl/gskglrenderer.h`

- **Purpose:** Public-facing include shim for GL renderer header usage discipline.
- **Important symbols/configuration:** Compile-time warning if included directly (outside GI scanner); advises including `<gsk/gsk.h>` instead.
- **Dependencies:** `<gsk/gsk.h>`, preprocessor/pragma warning support.
- **Integration role:** Enforces public API include pattern and reduces reliance on private header paths.
- **Risks:** Minimal runtime risk; primary concern is build-noise/portability of warning pragmas across toolchains.
- **Study notes:** This file is policy-oriented, not functional logic; useful for understanding GTK header hygiene and API surface boundaries.

