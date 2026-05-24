# Research: sources/graphics/mesa/src/mesa/main/texcompress_bptc.c

Source group: `group-021619-f23d057e4553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/syncobj.c`
- Purpose: Implements GL sync object lifecycle and API entrypoints (`FenceSync`, `DeleteSync`, `ClientWaitSync`, `WaitSync`, `GetSynciv`) on top of Gallium fences.
- Important symbols/config: `gl_sync_object` refcounting via `_mesa_get_and_ref_sync` / `_mesa_unref_sync_object`; `DeletePending` invalidates handle immediately; per-object `mutex`; shared registry `ctx->Shared->SyncObjects`; deferred flush toggle in `_mesa_fence_sync` (`PIPE_FLUSH_DEFERRED` only when shared refcount is 1).
- Dependencies: `pipe_context` / `pipe_screen` fence ops (`fence_reference`, `fence_finish`, `fence_server_sync`), Mesa shared-state mutex/set utilities, GL error helpers.
- Integration role: Bridges GL_ARB_sync semantics to driver fences, including no-error variants and spec-driven validation/return codes.
- Risks: Lifetime races are mitigated by refcount+shared mutex but correctness depends on all wait/delete paths balancing refs; no-error wrappers assume valid input; behavior intentionally treats missing fence as signaled.
- Study notes: `__client_wait_sync` does non-blocking poll first, then optional timed wait; `delete_sync` does double unref because it grabbed a protective reference.

## FILE: `sources/graphics/mesa/src/mesa/main/syncobj.h`
- Purpose: Public interface for sync object helpers used by Mesa core/driver paths.
- Important symbols/config: Declarations for init/free hooks, `_mesa_fence_sync`, ref/unref helpers.
- Dependencies: `gl_context`, `GLsync`, `gl_sync_object` forward decls.
- Integration role: Defines the minimal contract consumed by API dispatch and backend waiting paths.
- Risks: Header enforces no invariants itself; misuse of `incRefCount` flag in callers can cause UAF-style races.
- Study notes: Keep paired with `mtypes` definition of `gl_sync_object` when auditing lifecycle changes.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress.c`
- Purpose: Central compressed-texture utility layer: enum↔base-format mapping, advertised format list generation, enum↔`mesa_format` conversion, generic fetch/decompress helpers.
- Important symbols/config: `_mesa_get_compressed_formats` has major GL vs GLES policy branches; `_mesa_astc_ldrhdr_glenum_to_format` picks HDR/LDR ASTC based on extension; `_mesa_get_compressed_fetch_func` dispatches by `MESA_FORMAT_LAYOUT_*`.
- Dependencies: Extension/query helpers (`_mesa_is_gles*`, `_mesa_has_*`), per-codec modules (`*_fxt1`, `*_rgtc`, `*_s3tc`, `*_etc`, `*_bptc`), format metadata helpers.
- Integration role: Canonical source for compressed-format capability exposure and cross-module format translation used during texture upload/query/decode.
- Risks: Long switch tables are drift-prone when adding new enums; spec divergence logic is subtle (desktop “general-purpose” vs GLES “complete list” expectations).
- Study notes: For regressions, first check `_mesa_get_compressed_formats` gating and enum conversion symmetry (`glenum_to` vs `to_glenum`).

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress.h`
- Purpose: Declarations for shared compressed-texture helpers and fetch-function type.
- Important symbols/config: `compressed_fetch_func` ABI (`map,rowStride,i,j,texel`), conversion/list/decompress APIs.
- Dependencies: `mesa_format`, `gl_context`, GL types.
- Integration role: Common include for codec modules and callers that need format translation/decompression.
- Risks: Function pointer signature must stay consistent across all codec implementations.
- Study notes: `_mesa_compressed_image_address` declared here but implemented elsewhere; useful cross-reference point.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_bptc.c`
- Purpose: BPTC codec support: texel fetch, upload-time compression paths, and block unpacking.
- Important symbols/config: `_mesa_get_bptc_fetch_func`; `_mesa_texstore_bptc_*` convert source data into canonical RGBA8 or RGB float before compression; `_mesa_unpack_bptc` switches between fp16 and unorm decode.
- Dependencies: `util/format/texcompress_bptc_tmp.h` block primitives, `_mesa_texstore` conversion pipeline, image addressing helpers.
- Integration role: Provides BPTC-specific implementation plugged into generic dispatcher in `texcompress.c`.
- Risks: Extra temporary allocations on upload can be costly; rowstride/format conversion correctness is critical; signed-vs-unsigned float path split must match destination format.
- Study notes: Fetch path computes 4x4 block offsets manually (`*16` bytes/block), mirroring other block codecs.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_bptc.h`
- Purpose: BPTC module API surface.
- Important symbols/config: Texstore entrypoints for RGBA unorm and RGB signed/unsigned float; fetch and unpack declarations.
- Dependencies: `texstore.h`, `texcompress.h`, GL types.
- Integration role: Header contract used by central compression layer and texture-store setup code.
- Risks: Minimal; mismatch between declared texstore funcs and registered format handlers would break uploads.
- Study notes: Includes `uint8_t` unpack interface for direct image decode paths.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_cpal.c`
- Purpose: Implements GL_OES paletted compressed texture expansion into ordinary `TexImage2D` uploads.
- Important symbols/config: Static `formats[]` table maps palette-compressed enums to `(format,type,palette_size,entry_size)`; `_mesa_cpal_compressed_size` computes expected packed size across mip levels; `_mesa_cpal_compressed_teximage2d` expands each mip and forwards to `_mesa_TexImage2D`.
- Dependencies: Pixelstore state (`_mesa_PixelStorei`), current context unpack alignment, teximage entrypoint.
- Integration role: Compatibility shim for paletted formats without native hardware path.
- Risks: Comment notes this software expansion blocks direct hardware support; temporary allocations per mip; unpack alignment state mutation must be restored.
- Study notes: 4-bit indices are unpacked two texels per byte with odd-tail handling.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_cpal.h`
- Purpose: Public declarations for paletted-compressed helpers.
- Important symbols/config: APIs for size computation and conversion/upload.
- Dependencies: GL scalar types, `size_t`.
- Integration role: Called by compressed texture upload validation/execution paths.
- Risks: Caller must pass validated internal format range expected by implementation.
- Study notes: Focused, legacy-extension-only interface.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_etc.c`
- Purpose: ETC1/ETC2/EAC decode/fetch implementation and format dispatch.
- Important symbols/config: Rich ETC2 block parser (`etc2_block` with mode flags); per-format unpackers (`etc2_unpack_*`); `_mesa_unpack_etc2_format` runtime dispatcher; texstore stubs for ETC* mostly `assert(0)` because formats are treated as compressed-input-only here.
- Dependencies: Template include `texcompress_etc_tmp.h` for ETC1 core pieces; `util_format_srgb` for linearization; texture-store interface.
- Integration role: Software decode path for sampling/fallback/conversion and per-texel fetchers used by generic decompression.
- Risks: Complex bitfield parsing and mode branching (T/H/planar/differential/individual) is bug-prone; signed channel expansion logic is subtle; many loops handle non-multiple-of-4 dimensions and must stay bounds-safe.
- Study notes: `bgra` toggle in sRGB unpack paths performs channel swap for specific destination layouts.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_etc.h`
- Purpose: ETC module declarations.
- Important symbols/config: Texstore prototypes, ETC1 and ETC2 unpack entrypoints, fetch function selector.
- Dependencies: `texcompress.h`, `texstore.h`, GL integer types.
- Integration role: Connects ETC implementation to texture-store and generic compression plumbing.
- Risks: Header name guard (`TEXCOMPRESS_ETC1_H`) is legacy naming but functional.
- Study notes: Distinguishes ETC1-only helper from generic ETC2 format unpack.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_fxt1.c`
- Purpose: FXT1 upload compression and texel fetch support.
- Important symbols/config: `_mesa_texstore_fxt1` converts to RGBA8 if needed, then calls `util_format_fxt1_*_pack_rgba_8unorm`; fetchers compute 8x4 block address math.
- Dependencies: `u_format_fxt1` utility codec functions, image row-stride helpers, generic `_mesa_texstore`.
- Integration role: Legacy codec module selected by format layout dispatch.
- Risks: Temporary full-image conversion allocation; coordinate-to-block math must match codec block geometry (8x4).
- Study notes: Source stride treated in bytes of `uint8_t`; compression path handles both RGB and RGBA FXT1 variants.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_fxt1.h`
- Purpose: FXT1 module API declarations.
- Important symbols/config: Texstore and fetch-function getter.
- Dependencies: `texstore.h`, GL headers.
- Integration role: Used by central `texcompress` dispatch.
- Risks: None beyond registration consistency.
- Study notes: Minimal legacy codec header.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_rgtc.c`
- Purpose: RGTC/LATC compression, fetch, and unpack implementation.
- Important symbols/config: Four texstore entrypoints for UNORM/SNORM R and RG; block encoding uses `util_format_*_encode_rgtc_ubyte`; fetchers map to luminance/luminance-alpha semantics for LATC aliases; `_mesa_unpack_rgtc` dispatches to util unpackers.
- Dependencies: `util/rgtc.h`, `u_format_rgtc.h`, generic `_mesa_texstore` conversion pipeline.
- Integration role: Handles both EXT_texture_compression_rgtc and LATC-compatible formats in one codec module.
- Risks: Manual 4x4 block loops and `dstRowDiff` calculations are sensitive to stride assumptions; signedness handling must align with chosen temporary format.
- Study notes: For RGTC2, red/green channels are encoded as two consecutive 8-byte blocks.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_rgtc.h`
- Purpose: RGTC/LATC module declarations.
- Important symbols/config: Texstore entrypoints, fetch selector, unpack function.
- Dependencies: `texstore.h`, GL types, `mesa_format` via included headers.
- Integration role: Public contract for registration and decode plumbing.
- Risks: API is straightforward; main risk is divergence from implementation if formats are extended.
- Study notes: Includes LATC via shared fetch/unpack interfaces.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_s3tc.c`
- Purpose: S3TC/DXT upload compression, fetchers (including sRGB linearization), and unpack routines.
- Important symbols/config: `_mesa_texstore_{rgb_dxt1,rgba_dxt1,rgba_dxt3,rgba_dxt5}` with strict source fast-path checks; `tx_compress_dxt*` encoder calls; `_mesa_get_dxt_fetch_func` and `_mesa_unpack_s3tc`.
- Dependencies: `texcompress_s3tc_tmp.h` low-level fetch helpers, `u_format_s3tc` unpackers, `util_format_srgb`.
- Integration role: Core S3TC implementation used for both linear and sRGB compressed texture formats.
- Risks: Quality/perf tradeoffs depend on software compressor; fallback conversion allocates temp images; packed-row assumptions in fast path can be brittle with unusual pixelstore states.
- Study notes: Unpack path intentionally treats sRGB formats as RGB because destination is another sRGB layout.

## FILE: `sources/graphics/mesa/src/mesa/main/texcompress_s3tc.h`
- Purpose: S3TC module API declarations.
- Important symbols/config: DXT texstore functions, fetch selector, unpack entrypoint.
- Dependencies: `texstore.h`, `texcompress.h`.
- Integration role: Included by central compression machinery.
- Risks: None intrinsic; correctness depends on matching `mesa_format` registrations.
- Study notes: Covers both linear and sRGB DXT variants through shared interfaces.

## FILE: `sources/graphics/mesa/src/mesa/main/texenv.c`
- Purpose: Fixed-function texture environment state setters/getters (`glTexEnv*`, `glMultiTexEnv*`, `glGetTexEnv*`).
- Important symbols/config: `set_env_mode`, combiner setup helpers (`set_combiner_mode/source/operand/scale`), indexed worker `_mesa_texenvfv_indexed`; extension/compat gating for NV/ATI/DOT3 features; `GL_POINT_SPRITE` `GL_COORD_REPLACE` handled here.
- Dependencies: Context state structs (`gl_fixedfunc_texture_unit`, `gl_texture_unit`), extension flags, `FLUSH_VERTICES` invalidation bits, enum-to-string error reporting.
- Integration role: Mutates fixed-function fragment pipeline state and triggers state-change flushing for downstream program/state recomputation.
- Risks: Legacy API complexity with many extension-specific enums; unit-range rule follows practical behavior (ignores non-fixed-function units) which differs from strict spec wording.
- Study notes: `GL_TEXTURE_ENV_COLOR` stores unclamped and clamped versions; getters choose based on fragment-color clamping mode.

## FILE: `sources/graphics/mesa/src/mesa/main/texenvprogram.h`
- Purpose: Declares fixed-function fragment program retrieval/build hook.
- Important symbols/config: `_mesa_get_fixed_func_fragment_program(struct gl_context*)`.
- Dependencies: `gl_context`, `gl_program` type (forward declared externally).
- Integration role: Bridge between texenv/ff state and generated fragment program pipeline.
- Risks: Header-only; behavior/risk lives in implementation elsewhere.
- Study notes: Useful anchor when tracing how texenv state becomes executable shader-like program state.

## FILE: `sources/graphics/mesa/src/mesa/main/texgen.c`
- Purpose: Fixed-function texture coordinate generation state management (`glTexGen*`, `glMultiTexGen*`, getters).
- Important symbols/config: `get_texgen` resolves per-unit/per-coordinate state with GLES1 special case (`GL_TEXTURE_GEN_STR_OES`); `texgenfv` handles mode/object-plane/eye-plane updates and mode-bit derivation; eye-plane transforms by inverse modelview.
- Dependencies: Texture unit fixed-function state, matrix analysis/transform helpers, API error/flush machinery, extension checks (NV reflection/normal maps).
- Integration role: Updates texcoord generation state consumed by fixed-function vertex processing/program generation.
- Risks: Multiple API variants convert/scalarize params; compatibility gating differs between desktop compat and GLES; wrong matrix dirtiness handling would corrupt eye-plane behavior.
- Study notes: State changes flush `_NEW_TEXTURE_STATE` and sometimes `_NEW_FF_VERT_PROGRAM`, signaling dependency on generated FF vertex program.

