# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-common.hh

Source group: `group-013979-e72624b59cbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-vector.hh`
- Purpose: Internal generic dynamic array `hb_vector_t<Type, sorted>` used broadly in HarfBuzz core, with optional sorted semantics.
- Important symbols/configuration: `allocated` (<0 means error), `length`, `arrayZ`; growth via `alloc`; ownership model (`is_owned`, `steal`, `recycle_buffer`); error state toggling (`set_error/reset_error`); trait-based move/copy/construct paths (`realloc_vector`, `grow_vector`, `copy_array`).
- Dependencies: `hb.hh`, `hb-array.hh`, `hb-meta.hh`, `hb-null.hh`; relies on HarfBuzz allocators and type traits/macros.
- Integration role: Fundamental container underpinning many internal objects (including outline/buffer-like structures), balancing performance (trivial-type fast paths) and safety checks (overflow/error flags).
- Risks: Mixed ownership mode (`set_storage` foreign memory vs owned reallocation) is subtle; unchecked caller misuse can lead to lifetime bugs. Error signaling is non-exception-based and easy to ignore. `operator[]` returns `Crap/Null` sentinels on OOB, which can mask logic bugs.
- Study notes: Track callsites that depend on `in_error()` semantics; verify users of `set_storage` do not assume ownership.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-version.h`
- Purpose: Public version API and compile-time version constants.
- Important symbols/configuration: `HB_VERSION_MAJOR/MINOR/MICRO` = `14.2.0`; `HB_VERSION_ATLEAST`; runtime funcs `hb_version`, `hb_version_string`, `hb_version_atleast`.
- Dependencies: `hb-common.h`; guarded to require inclusion via `<hb.h>`.
- Integration role: Compile-time and runtime compatibility gating for embedders/plugins.
- Risks: Mismatch between compile-time headers and runtime linked library can still occur; consumers must use runtime checks when ABI compatibility matters.
- Study notes: Confirm packaging in this repo ships matching shared/static lib version.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-blob.hh`
- Purpose: WASM-native helper to free `blob_t` payload memory allocated in module space.
- Important symbols/configuration: `blob_free`; `module_free`; resets to `nullref` and length `0`.
- Dependencies: `hb-wasm-api.hh` macros (`HB_WASM_API`, `HB_PTR_PARAM`).
- Integration role: Lifecycle endpoint for blob buffers crossing host/WASM boundary.
- Risks: Safe nil-check exists; correctness depends on `blob->data` always being module-allocated when non-null.
- Study notes: Verify every API that sets `blob_t.data` uses matching allocator (`wasm_runtime_module_dup_data`/`module_malloc`).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-buffer.hh`
- Purpose: WASM bridge for buffer content transfer and basic buffer operations.
- Important symbols/configuration: `buffer_contents_realloc/free`, `buffer_copy_contents`, `buffer_set_contents`, direction/script getters, reverse helpers; ABI checks via `static_assert` on glyph struct sizes.
- Dependencies: `hb-wasm-api.hh`, `hb-buffer.hh`, wasm runtime memory helpers and address validation macros.
- Integration role: Main data marshaling path between host `hb_buffer_t` and WASM-side representations.
- Risks:  
  - `buffer_set_contents` may `memcpy` from null `info/pos` if validation fails (no explicit null guard before copy).  
  - `buffer_contents_realloc` can partially replace one of `info/pos` buffers if only one allocation succeeds, leaving asymmetry while returning false.
- Study notes: High-value target for fuzzing malformed pointers/lengths and allocation-failure injection.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-common.hh`
- Purpose: Small common WASM API shim for script-direction query.
- Important symbols/configuration: `script_get_horizontal_direction`.
- Dependencies: `hb-wasm-api.hh`, HarfBuzz script conversion/direction APIs.
- Integration role: Exposes minimal utility needed by WASM shapers without full host API surface.
- Risks: Low; pure conversion/query function.
- Study notes: Confirm enum/tag compatibility with `hb-wasm-api.h` `direction_t` and `script_t`.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-face.hh`
- Purpose: WASM bridge for face creation and table extraction.
- Important symbols/configuration: `face_create`, `face_copy_table`, `face_get_upem`.
- Dependencies: `hb-wasm-api.hh`, core `hb_blob/hb_face` APIs, module memory dup/free.
- Integration role: Entry point from raw font bytes (`blob_t`) to HarfBuzz `hb_face_t` in WASM workflow.
- Risks:  
  - `face_create` does not destroy temporary `hb_blob_t` after `hb_face_create` (likely leak).  
  - `face_copy_table` misses `hb_blob_destroy(hb_blob)` on early-return path when destination buffer is already large enough (leak).
- Study notes: Audit ownership contract of `hb_face_create` and add leak tests around repeated table copies.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-font.hh`
- Purpose: WASM bridge for font-level metrics/glyph queries, outlines, and variation coordinates.
- Important symbols/configuration: `font_create/get_face/get_scale/get_glyph/*advance`, `font_get_glyph_extents`, `font_copy_glyph_outline`, `glyph_outline_free`, `font_copy_coords`, `font_set_coords`; ABI `static_assert`s.
- Dependencies: `hb-wasm-api.hh`, `hb-outline.hh`, HarfBuzz font APIs, wasm memory APIs.
- Integration role: Provides most operational font functionality needed by WASM shaping code.
- Risks:  
  - `font_copy_glyph_outline` failure condition appears wrong: `(!outline->n_contours && !outline->contours)` treats valid zero-contour case as failure.  
  - Multiple realloc/copy paths rely on strict pointer validation discipline; bad host/module pointer handling can corrupt output.
- Study notes: Add tests for empty-outline glyphs and for coordinate copy/set with zero/large lengths.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-list.hh`
- Purpose: Registers exported native host functions for wasm-micro-runtime.
- Important symbols/configuration: `_hb_wasm_native_symbols[]`, `NATIVE_SYMBOL` macro, optional debug printers under `HB_DEBUG_WASM`.
- Dependencies: `hb-wasm-api.hh`; runtime expects mutable static symbol array and signature strings.
- Integration role: Central binding table between WASM module imports and host HarfBuzz implementations.
- Risks: Signature string drift vs actual C function prototype will fail at runtime; debug symbols must stay gated.
- Study notes: When adding APIs, update both this list and `hb-wasm-api.h/.hh` consistently.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api-shape.hh`
- Purpose: Host-side implementation of `shape_with` wrapper callable from WASM.
- Important symbols/configuration: Rejects `"wasm"` shaper string to avoid recursion; preconditions (`ensure_unicode`, direction validity, feature pointer validation); calls `hb_shape_full`.
- Dependencies: `hb-wasm-api.hh`, shaping core.
- Integration role: Safe bridge so WASM code can delegate shaping to host shapers selectively.
- Risks: Comment notes missing precondition coverage for `hb_shape_full` crash cases; pointer correctness depends on macro validation.
- Study notes: Map remaining `hb_shape_full` crash preconditions and enforce them here.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api.cc`
- Purpose: Compilation unit that wires in WASM API pieces when `HAVE_WASM` is enabled.
- Important symbols/configuration: Includes all `hb-wasm-api-*.hh`; defines global `_hb_wasm_ref_type_key`; `module_inst` helper macro scoped per TU.
- Dependencies: `hb.hh`, `hb-wasm-api.hh`, compile flag `HAVE_WASM`.
- Integration role: Aggregates exported API implementation and provides externref type-tag key storage.
- Risks: Build-time feature gating only; behavior depends on inclusion order/macros in included headers.
- Study notes: Ensure only one definition of `_hb_wasm_ref_type_key` across build.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api.h`
- Purpose: Public C-facing WASM API contract: types, structs, macros, function declarations, and shaper callback interface.
- Important symbols/configuration: pointer abstraction macros (`ptr_t`, `ptr_d`), scalar typedefs, enums (`direction_t`), data structs (`blob_t`, `buffer_contents_t`, `glyph_outline_t`, etc.), `shape_with` and required `shape_plan_*` interfaces.
- Dependencies: `stdint.h`; macro overrides expected by `hb-wasm-api.hh`.
- Integration role: Shared ABI schema between host HarfBuzz and WASM shaper modules.
- Risks: ABI/layout drift with internal HarfBuzz types would break interop (mitigated by `static_assert`s in `.hh` implementations).
- Study notes: Treat as protocol spec; changes require synchronized updates in symbol list and runtime marshaling code.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-api.hh`
- Purpose: Internal C++ adaptation layer that remaps `hb-wasm-api.h` into HarfBuzz internals and wasm-micro-runtime calling conventions.
- Important symbols/configuration: macro remaps for API/export/exec env; externref object tagging (`hb_wasm_ref_type_*`, `_hb_wasm_ref_type_key`); conversion/validation helpers (`HB_REF2OBJ`, `HB_OBJ2REF`, `HB_PTR_PARAM`, `HB_ARRAY_PARAM`, `HB_ARRAY_APP2NATIVE`).
- Dependencies: `hb.hh`, `<wasm_export.h>`, generated declarations from including `hb-wasm-api.h`.
- Integration role: Core safety boundary for translating app pointers/references to native objects and back.
- Risks: Type tagging via user-data key is critical; if absent/mis-set, object spoofing risk reduced by fallback to empty objects, but behavior may silently degrade.
- Study notes: Review thread-safety around externref/object conversions (also noted in `hb-wasm-shape.cc` comments).

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-wasm-shape.cc`
- Purpose: WASM shaper backend runtime integration (module loading, instantiation, shape plan cache, shape invocation).
- Important symbols/configuration: `_hb_wasm_init`, `hb_wasm_face_data_t`, `hb_wasm_shape_plan_t`, `acquire_shape_plan/release_shape_plan`, `_hb_wasm_shape`; optional module-reader support is compiled out via `HB_WASM_NO_MODULES`.
- Dependencies: `hb-shaper-impl.hh`, wasm-micro-runtime, `hb-wasm-api.hh`, `_hb_wasm_native_symbols` list.
- Integration role: Executes font-embedded WASM shaping logic and bridges it to HarfBuzz objects.
- Risks:  
  - Thread-safety explicitly marked unresolved in init/comments.  
  - Likely bug: after shaping call, frees `arguments[2]` (buffer ref) instead of feature blob pointer (`arguments[3]`) when `num_features>0`.  
  - Retry/plan cache logic is complex; failure paths can be fragile.
- Study notes: Prioritize audit/fix of feature-buffer free index, then run ASan/UBSan under WASM shaping tests.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-zlib.cc`
- Purpose: Gzip decompression helper returning HarfBuzz blob.
- Important symbols/configuration: `hb_blob_decompress_gzip`; guarded by `HAVE_ZLIB`; uses `inflateInit2(...,16+MAX_WBITS)` for gzip; bounded by `max_output_len`; dynamic output growth.
- Dependencies: `hb.hh`, `hb-zlib.hh`, zlib when enabled.
- Integration role: Utility for consuming compressed font-related payloads safely within output-size cap.
- Risks: Correctly fails on malformed streams/size growth limits; behavior is null-return heavy, so callers must differentiate “unsupported/no-zlib” vs “decode failure.”
- Study notes: Check callsites for strict null-handling and whether `max_output_len` is chosen defensively.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-zlib.hh`
- Purpose: Small gzip helpers and decompression declaration.
- Important symbols/configuration: `hb_blob_is_gzip` magic check; `hb_gzip_get_uncompressed_size` trailer parse; declaration of `hb_blob_decompress_gzip`.
- Dependencies: `hb-blob.hh`.
- Integration role: Lightweight preflight checks before full inflate path.
- Risks: Trailer size field is modulo 2^32 gzip convention, not authoritative for very large data; callers should still enforce caps (which `.cc` does).
- Study notes: Ensure no caller treats trailer size as trusted exact output.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb.h`
- Purpose: Public umbrella header for HarfBuzz C API.
- Important symbols/configuration: includes all major public headers and `hb-version.h`; enforces `HB_H_IN` inclusion discipline.
- Dependencies: Full public header set (`hb-blob.h`, `hb-buffer.h`, `hb-shape.h`, etc.).
- Integration role: Canonical single-include entry point for consumers.
- Risks: Minimal; mostly aggregation and include-order contract.
- Study notes: Useful map of externally supported API surface.

### FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb.hh`
- Purpose: Core internal master header for C++ implementation, compiler/platform config, diagnostics policy, internal utility includes.
- Important symbols/configuration: extensive warning pragmas; portability macros (`likely/unlikely`, `HB_INTERNAL`, `HB_ALWAYS_INLINE`, locale/env controls); allocator abstraction (`hb_malloc_impl` etc.); internal include graph (`hb-meta`, `hb-array`, `hb-vector`, `hb-object`).
- Dependencies: Public `hb.h` plus `hb-ot.h`, `hb-aat.h`, C/C++ std headers, platform headers.
- Integration role: Foundation for nearly all internal source; centralizes build behavior and low-level abstractions.
- Risks: Macro-heavy global effects can cause subtle cross-platform/compiler behavior changes; warning policies are strict and can break non-standard toolchains.
- Study notes: Any internal feature work should verify this header’s feature macros/visibility/allocator hooks first.

