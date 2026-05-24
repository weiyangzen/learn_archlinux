# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-gpu-paint-fragment-glsl.hh

Source group: `group-013964-e109b92fe984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `hb-ft.cc`
- **Purpose:** Full HarfBuzz↔FreeType bridge: builds `hb_face_t`/`hb_font_t` from `FT_Face`, installs font funcs, maps glyphs/metrics/extents/draw/paint through FreeType.
- **Important symbols/config:** `hb_ft_font_t` (state: `load_flags`, `symbol`, `transform`, cache, mutex), `_hb_ft_hb_font_check_changed`, `hb_ft_font_set_funcs`, `hb_ft_face_create_*`, `hb_ft_font_create_*`; many feature gates (`HAVE_FREETYPE`, `HB_NO_VAR`, `HB_NO_DRAW`, `HB_NO_PAINT`, version checks >=2.13 for COLR APIs).
- **Dependencies:** Core HB internals (`hb-cache`, `hb-font`, `hb-draw`, `hb-paint`, OT tables), FreeType modules/APIs (`FT_Load_Glyph`, `FT_Get_Advance`, var coords, SFNT table access).
- **Integration role:** Primary backend when shaping/rendering with FreeType-origin fonts; also provides file/blob loaders via private FT library and hooks into HB’s callback-based font funcs.
- **Risks / study notes:** Explicitly not thread-safe at API level (FreeType); lifecycle is subtle (face/library/blob ownership via `generic`/user data); transform/scale path has edge-case handling (negative scale, bitmap fallback); COLR glyph extents intentionally unavailable via FT path.

## `hb-ft.h`
- **Purpose:** Public API declarations for FreeType integration.
- **Important symbols/config:** `hb_ft_face_create*`, `hb_ft_font_create*`, `hb_ft_font_set/get_load_flags`, `hb_ft_font_changed`, `hb_ft_hb_font_changed`, `hb_ft_font_set_funcs`, `hb_ft_face_create_from_file_or_fail`, `hb_ft_face_create_from_blob_or_fail`.
- **Dependencies:** `hb.h`, FreeType headers (`ft2build.h`, `FT_FREETYPE_H`).
- **Integration role:** Stable boundary for clients embedding HarfBuzz with FreeType-managed font objects.
- **Risks / study notes:** Header warns about non-thread-safety and size/lifetime requirements; misuse typically causes stale metrics or dangling `FT_Face`.

## `hb-gdi.cc`
- **Purpose:** Minimal GDI integration: read SFNT tables from `HFONT` into HB blobs.
- **Important symbols/config:** `_hb_gdi_reference_table`, `hb_gdi_face_create`.
- **Dependencies:** Win32 GDI (`GetDC`, `SelectObject`, `GetFontData`, `ReleaseDC`), HB blob/face APIs.
- **Integration role:** Lets HB shape using Windows GDI font handles without FreeType.
- **Risks / study notes:** Runtime table fetch can fail (`GDI_ERROR`); relies on process/global GDI state and selected font validity.

## `hb-gdi.h`
- **Purpose:** Public declaration for GDI face creation.
- **Important symbols/config:** `hb_gdi_face_create(HFONT)`.
- **Dependencies:** `hb.h`, `<windows.h>`.
- **Integration role:** Tiny platform-specific entrypoint for Windows stacks using GDI.
- **Risks / study notes:** No lifecycle callback in API; caller must manage `HFONT` lifetime externally.

## `hb-geometry.hh`
- **Purpose:** Internal geometry/math primitives for extents, affine transforms, bounds, decomposed transforms.
- **Important symbols/config:** `hb_extents_t`, `hb_transform_t`, `hb_bounds_t`, `hb_transform_decomposed_t`, `HB_TRANSFORM_IDENTITY`.
- **Dependencies:** `hb.hh`, `hb-algs.hh`, `<cmath>`.
- **Integration role:** Reused utility layer for drawing/paint/glyph geometry operations.
- **Risks / study notes:** Uses float math + rounding/clamping to `hb_position_t`; precision and sign conventions (`xneg/yneg`) matter for extents conversion.

## `hb-glib.cc`
- **Purpose:** GLib integration for Unicode funcs + script conversion + optional `GBytes`→`hb_blob_t`.
- **Important symbols/config:** `hb_glib_script_to_script`, `hb_glib_script_from_script`, `hb_glib_get_unicode_funcs`, `hb_glib_blob_create` (GLib>=2.31.10).
- **Dependencies:** GLib Unicode APIs (`g_unichar_*`, `g_unicode_script_*`, `GBytes`), HB lazy loader machinery.
- **Integration role:** Drops GLib Unicode database into HB callback table.
- **Risks / study notes:** Behavior tracks GLib Unicode data/version; lazy singleton lifecycle via `hb_atexit`.

## `hb-glib.h`
- **Purpose:** Public GLib integration header.
- **Important symbols/config:** script conversion funcs, `hb_glib_get_unicode_funcs`, version-gated `hb_glib_blob_create`.
- **Dependencies:** `hb.h`, `<glib.h>`.
- **Integration role:** Public integration point for GLib-based apps.
- **Risks / study notes:** API surface changes by GLib version macro.

## `hb-gobject-structs.cc`
- **Purpose:** Registers boxed `GType`s for HarfBuzz objects/value structs.
- **Important symbols/config:** macros `HB_DEFINE_OBJECT_TYPE`, `HB_DEFINE_VALUE_TYPE`; generated `hb_gobject_*_get_type`.
- **Dependencies:** GLib/GObject type system, HB ref/destroy funcs.
- **Integration role:** Enables introspection/bindings (not shaping logic).
- **Risks / study notes:** Value-type copy is shallow struct copy; safe only for POD-like HB structs here.

## `hb-gobject-structs.h`
- **Purpose:** Declarations/macros for all HB GObject boxed type getters.
- **Important symbols/config:** `HB_GOBJECT_TYPE_*` for blob/buffer/font/etc and value structs.
- **Dependencies:** `hb.h`, `<glib-object.h>`, include guard requiring `hb-gobject.h`.
- **Integration role:** Public type metadata for GI consumers.
- **Risks / study notes:** Include discipline enforced via `HB_GOBJECT_H_IN`.

## `hb-gobject.h`
- **Purpose:** Umbrella header for HarfBuzz GObject integration.
- **Important symbols/config:** includes `hb-gobject-enums.h`, `hb-gobject-structs.h`.
- **Dependencies:** `hb.h` + GObject integration headers.
- **Integration role:** Single include target for bindings/runtime type info.
- **Risks / study notes:** No runtime logic; mostly API organization.

## `hb-gpu-cu2qu.hh`
- **Purpose:** Cubic→quadratic approximation helper for GPU path encoding.
- **Important symbols/config:** `HB_GPU_CU2QU_TOLERANCE` (default `0.5`), `HB_GPU_CU2QU_MAX_DEPTH` (`10`), recursive `hb_gpu_cubic_to_quadratics`.
- **Dependencies:** `hb-gpu-draw.hh`, `<cmath>`.
- **Integration role:** Used by draw accumulator to normalize outlines into quadratic segments for Slug-style renderer.
- **Risks / study notes:** Recursion depth/tolerance trade quality vs cost; degenerate/near-parallel handling can fall back to lines.

## `hb-gpu-draw-fragment-glsl.hh`
- **Purpose:** C-string embedded GLSL snippet exposing `hb_gpu_draw`.
- **Important symbols/config:** `hb_gpu_draw(renderCoord,glyphLoc_)` computes `pixelsPerEm=1/fwidth` then `_hb_gpu_slug`.
- **Dependencies:** shared fragment helper `_hb_gpu_slug`.
- **Integration role:** Runtime shader-source assembly path.
- **Risks / study notes:** Must prepend shared fragment source; derivative ops require fragment-stage derivative support.

## `hb-gpu-draw-fragment-hlsl.hh`
- **Purpose/role:** HLSL string variant of draw wrapper.
- **Important symbols/config:** same signature semantics in HLSL types.
- **Dependencies:** shared HLSL fragment helpers.
- **Risks / study notes:** Requires caller-provided shader resource declarations matching shared helpers.

## `hb-gpu-draw-fragment-msl.hh`
- **Purpose/role:** Metal string variant of draw wrapper.
- **Important symbols/config:** takes atlas pointer arg in `_hb_gpu_slug`.
- **Dependencies:** shared MSL helpers.
- **Risks / study notes:** Atlas pointer type/layout must match encoder output packing.

## `hb-gpu-draw-fragment-wgsl.hh`
- **Purpose/role:** WGSL string variant of draw wrapper.
- **Important symbols/config:** storage-buffer atlas pointer parameter.
- **Dependencies:** shared WGSL helpers.
- **Risks / study notes:** WGSL validation is strict around derivatives/control flow; wrapper keeps derivative call simple.

## `hb-gpu-draw-fragment.glsl`
- **Purpose:** File-form GLSL wrapper (non-string) equivalent to `.hh` embedded source.
- **Important symbols/config:** `hb_gpu_draw` only.
- **Dependencies/integration:** Meant for toolchains preferring standalone shader files.
- **Risks / study notes:** Must be concatenated with shared `hb-gpu-fragment.glsl`.

## `hb-gpu-draw-fragment.hlsl`
- Same role as GLSL file variant, for HLSL; thin wrapper to `_hb_gpu_slug`, depends on shared HLSL helper prelude.

## `hb-gpu-draw-fragment.msl`
- Same role as GLSL file variant, for MSL; includes atlas pointer argument and forwards to `_hb_gpu_slug`.

## `hb-gpu-draw-fragment.wgsl`
- Same role as GLSL file variant, for WGSL; computes `pixelsPerEm` then calls shared slug helper with atlas pointer.

## `hb-gpu-draw.cc`
- **Purpose:** Core GPU glyph-outline encoder: accumulates draw ops, converts cubics, bins/sorts curves, packs atlas texels, exposes draw/encode/shader-source APIs.
- **Important symbols/config:** `hb_gpu_draw_t` methods (`acc_*`, `hb_gpu_draw_encode`, `hb_gpu_draw_get_funcs`, `hb_gpu_draw_shader_source`), `HB_GPU_UNITS_PER_EM` quantization assumptions, banding (max 16).
- **Dependencies:** `hb-gpu.h`, `hb-gpu-draw.hh`, `hb-gpu-cu2qu.hh`, HB vector/blob/object utilities.
- **Integration role:** Producer side of GPU renderer data consumed by `_hb_gpu_slug` shader family.
- **Risks / study notes:** Many overflow/fit guards; encode fails if data exceeds `uint16`-offset model or `int16` quantization bounds; careful contour packing/shared endpoints logic is critical for shader decoder correctness.

## `hb-gpu-draw.hh`
- **Purpose:** Internal struct/type definitions for GPU draw encoder state/scratch.
- **Important symbols/config:** `HB_GPU_UNITS_PER_EM 4`, `hb_gpu_curve_t`, `hb_gpu_encode_scratch_t`, `hb_gpu_draw_t` fields.
- **Dependencies:** `hb-gpu.h`, object/vector internals.
- **Integration role:** Shared contract between encoder implementation and helpers (cu2qu, shaders).
- **Risks / study notes:** `HB_GPU_UNITS_PER_EM` must match shader constants; changing it requires synchronized CPU+GPU updates.

## `hb-gpu-fragment-glsl.hh`
- **Purpose:** Embedded GLSL shared fragment implementation for coverage (`_hb_gpu_slug`), ppem, debug counts, stem darkening.
- **Important symbols/config:** `HB_GPU_UNITS_PER_EM`, optional `HB_GPU_ATLAS_2D`, optional `HB_GPU_NO_MSAA`, Slug-based root solving and band traversal.
- **Dependencies:** atlas texel format from encoder; derivatives (`fwidth`).
- **Integration role:** Core runtime for draw/paint fragment wrappers.
- **Risks / study notes:** Tight coupling to encoded blob layout and offset bias (`+32768`); derivative usage and MSAA branch behavior are portability-sensitive.

## `hb-gpu-fragment-hlsl.hh`
- **Purpose/role:** Embedded HLSL equivalent of shared fragment logic.
- **Important symbols/config:** expects `StructuredBuffer<int4> hb_gpu_atlas`.
- **Dependencies:** same encoded layout/algorithms.
- **Risks / study notes:** Language-port parity with GLSL must be maintained; small divergence can create cross-backend raster mismatch.

## `hb-gpu-fragment-msl.hh`
- **Purpose/role:** Embedded MSL equivalent of shared fragment logic.
- **Important symbols/config:** atlas as `device const short4*`.
- **Dependencies:** same CPU encoding contract.
- **Risks / study notes:** Type conversions (`short4`→`int4`) and Metal derivative semantics can affect edge behavior.

## `hb-gpu-fragment-wgsl.hh`
- **Purpose/role:** Embedded WGSL equivalent; includes WGSL-specific derivative-uniformity workaround in `_hb_gpu_slug`.
- **Important symbols/config:** inlined ppem from `pixelsPerEm` to avoid forbidden nested `fwidth` in non-uniform control flow.
- **Dependencies:** WebGPU WGSL validation rules + same blob layout.
- **Risks / study notes:** WGSL constraints are stricter than GLSL/HLSL/MSL; this backend is likely first to fail on control-flow mistakes.

## `hb-gpu-fragment.glsl`
- **Purpose:** Standalone GLSL shared fragment file (non-string) mirroring `.hh`.
- **Integration/dependencies:** Same as embedded GLSL helper; intended for external shader pipeline consumption.
- **Risks / study notes:** Must stay in lockstep with `.hh` string version to avoid runtime/source mismatch.

## `hb-gpu-fragment.hlsl`
- Standalone HLSL shared fragment logic equivalent to `.hh`; same decoding/coverage/stem-darken contract and same cross-backend parity risk.

## `hb-gpu-fragment.msl`
- Standalone MSL shared fragment logic equivalent to `.hh`; same atlas/layout coupling and parity requirements.

## `hb-gpu-fragment.wgsl`
- Standalone WGSL shared fragment logic equivalent to `.hh`; retains WGSL-specific derivative workaround and same layout coupling.

## `hb-gpu-paint-fragment-glsl.hh`
- **Purpose:** Embedded GLSL COLRv1-like paint op-stream interpreter over GPU atlas data.
- **Important symbols/config:** gradient helpers (`_hb_gpu_sample_linear/radial/sweep`), stop eval/extend modes, `_hb_gpu_composite`, `_hb_gpu_slug_clipped`, `_hb_gpu_layer_coverage`, `HB_GPU_PAINT_GROUP_DEPTH 4`.
- **Dependencies:** shared fragment helpers + draw helper (`hb_gpu_draw`/`_hb_gpu_slug`) + paint op blob format.
- **Integration role:** Paint renderer fragment path for multi-layer/gradient/composited glyphs.
- **Risks / study notes:** Deeply format-coupled to op-stream packing (`payload` hi/lo, flag bits 0x100/0x200); composite modes partially approximated to nearest supported Porter-Duff, so visual fidelity differs for unsupported COLRv1 modes.

## `hb-gpu-paint-fragment-hlsl.hh`
- **Purpose/role:** HLSL embedded paint interpreter equivalent to GLSL version.
- **Important symbols/config:** same opcodes, gradient sampling, group stack depth, clipped slug coverage strategy.
- **Dependencies:** HLSL shared/draw helpers and same atlas op format.
- **Risks / study notes:** Cross-language parity with GLSL path is critical; any opcode/composite mismatch produces backend-specific color rendering differences.

