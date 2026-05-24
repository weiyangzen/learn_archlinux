# Research: sources/graphics/mesa/src/gallium/auxiliary/translate/translate_generic.c

Source group: `group-021000-9c9cf40ab0cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate.c`
- Purpose: Backend selector and minimal public entry points for translate objects.
- Important symbols/config:
  - `translate_create(const struct translate_key *key)`: prefers SSE2 on `DETECT_ARCH_X86 || DETECT_ARCH_X86_64`, falls back to generic.
  - `translate_is_output_format_supported(...)`: currently delegates to generic support table.
- Dependencies: `util/detect.h` (arch detection), `pipe/p_state.h` (formats/types), internal `translate_sse2_create`/`translate_generic_create`.
- Integration role: Dispatch layer used by Gallium/draw paths to obtain a concrete translator implementation without exposing backend details.
- Risks: Capability check is split between compile-time arch gate and runtime checks inside SSE create; callers must handle `NULL` from creation path.
- Study notes: This file is intentionally thin; real behavior is in `translate_generic.c` and `translate_sse.c`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate.h`
- Purpose: Core API and key schema for vertex attribute fetch/convert/store translation.
- Important symbols/config:
  - `TRANSLATE_MAX_ATTRIBS = PIPE_MAX_ATTRIBS + 6` to accommodate extra fixed-function outputs.
  - `struct translate_element`: input/output formats, buffer selection, offsets, instancing divisor, element type (`NORMAL` vs `INSTANCE_ID`).
  - `struct translate_key`: canonical description of one translation program.
  - `struct translate`: vtable (`set_buffer`, `run`, `run_elts`, `run_elts16`, `run_elts8`, `release`).
  - Helpers: `translate_keysize`, `translate_key_compare`, `translate_key_sanitize`.
- Dependencies: `util/compiler.h` (`UTIL_CDECL`), `util/format/u_formats.h`, `pipe/p_state.h`.
- Integration role: Contract between draw/CSO code and concrete translators (generic/SSE2), and basis for cache keys.
- Risks: Key comparison/hashing depends on correct trailing-byte handling; if key tail is not sanitized, cache misses or nondeterministic compares are possible.
- Study notes: `INSTANCE_ID` is treated as a pseudo-attribute source, not a normal vertex buffer stream.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate_cache.c`
- Purpose: CSO-hash-backed cache of `translate` objects keyed by `translate_key`.
- Important symbols/config:
  - `translate_cache_create/destroy`.
  - `translate_cache_find`: lookup by constructed hash key, create-and-insert on miss.
  - `translate_hash_key_size`: variable-size key based on `nr_elements`.
- Dependencies: `u_memory` allocators, `cso_cache/cso_hash.h`, `cso_cache/cso_cache.h`, translate API.
- Integration role: Avoids repeated JIT/generic translator construction for identical vertex layout conversions.
- Risks:
  - On creation failure, code still calls `cso_hash_insert(..., translate)` with potentially `NULL`; behavior depends on hash semantics and may cache failure states badly.
  - Lookup uses template size `sizeof(*key)` while hash key uses trimmed size; correctness relies on `cso_hash` compare behavior and sanitized key memory.
- Study notes: Lifecycle cleanup is explicit via `state->release(state)` over all cached entries.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate_cache.h`
- Purpose: Public cache interface for translate object reuse.
- Important symbols/config:
  - Opaque `struct translate_cache`.
  - `translate_cache_create`, `translate_cache_destroy`, `translate_cache_find`.
- Dependencies: Requires CSO module by design (documented in header comments).
- Integration role: Convenience API for higher-level draw/state code to deduplicate translation programs.
- Risks: API hides failure detail; caller only sees returned `struct translate *`, so nullability must be handled conservatively.
- Study notes: Header documents “find-or-create” semantics clearly; it is not a pure read-only cache query.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate_generic.c`
- Purpose: Portable software translator for vertex attribute fetching, conversion, packing, and emission.
- Important symbols/config:
  - `struct translate_generic`: embeds base `struct translate` plus per-attribute execution metadata.
  - `ATTRIB(...)` macro family generates many float/int emitters for specific `PIPE_FORMAT_*`.
  - `get_emit_func(...)`: large format-to-emitter dispatch table.
  - Execution path: `generic_run_one` + `generic_run`/`generic_run_elts*`.
  - Fast path: `copy_size >= 0` uses `memcpy`; otherwise uses `fetch` + `emit`.
  - `is_legal_int_format_combo`: enforces integer sign/precision safety.
  - `translate_generic_is_output_format_supported`: explicit allowlist.
- Dependencies: `util_format_description`/`unpack` helpers, half-float conversion, endian helpers, clamp/math macros.
- Integration role: Universal fallback and format-support authority used by `translate.c`; also used on non-x86 or unsupported SSE conversions.
- Risks:
  - Instancing path comments note missing per-array clamp for divisor-derived index.
  - Strong reliance on correct format tables; unsupported output formats assert in `get_emit_func`.
  - In the provided excerpt, `emit_B10G10R10A2_*`/`emit_R10G10B10A2_*` appear to invert src/dst parameters (read from `ptr`, write to `attrib`), inconsistent with other emitters and call sites; if this reflects real code, it is a critical packing bug.
- Study notes: Design intentionally separates unpack (to float[4]) from emit (to target format), with memcpy bypass when exact binary copy is legal.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/translate/translate_sse.c`
- Purpose: x86/x86_64 JIT translator using runtime-generated SSE/SSE2 code for high-throughput vertex conversion.
- Important symbols/config:
  - `struct translate_sse`: holds generated functions (`linear_func`, `elt_func`, `elt16_func`, `elt8_func`), constants, buffer/variant maps, instancing state.
  - `translate_sse2_create`: runtime CPU-capability gate (`has_sse`), builds all four execution variants.
  - `build_vertex_emit`: assembler codegen core for loop/body/prologue/epilogue across ABIs.
  - `translate_attr_convert`: conversion strategy tree (float/int normalization, swizzles, packed formats, memcpy-style moves).
  - Buffer-variant model: deduplicates `(buffer_index, instance_divisor)` addressing patterns.
- Dependencies: `rtasm_x86sse` codegen backend, CPU caps detection, util format metadata, x86 ABI/cap macros.
- Integration role: Performance backend selected by `translate_create`; exposes same virtual API as generic implementation.
- Risks:
  - Complex handwritten JIT logic has high maintenance risk (ABI handling, register allocation, instruction-path coverage).
  - Some conversions intentionally lose precision (e.g., 64-bit float to 32-bit, large ints to float).
  - Instancing comments also acknowledge missing per-array clamp for divisor indexing.
  - Coverage is selective; unsupported conversion patterns force fallback or creation failure.
- Study notes: Key optimization is generating specialized loops per key/index width, including direct memcpy paths and SIMD pack/unpack for common formats.

