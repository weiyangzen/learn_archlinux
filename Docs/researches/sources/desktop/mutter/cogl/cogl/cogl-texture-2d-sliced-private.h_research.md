# Research: sources/desktop/mutter/cogl/cogl/cogl-texture-2d-sliced-private.h

Source group: `group-011549-cabf038b3cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/cogl/cogl/cogl-spans.c`
- **Purpose:** Implements `CoglSpanIter` traversal over span arrays with repeat/mirrored-repeat wrapping and intersection clipping against a coverage interval.
- **Key symbols/config:** `_cogl_span_iter_begin`, `_cogl_span_iter_next`, `_cogl_span_iter_update`, `_cogl_span_iter_end`; supports only `COGL_PIPELINE_WRAP_MODE_REPEAT` and `..._MIRRORED_REPEAT`.
- **Dependencies:** `CoglSpan`/`CoglSpanIter` from `cogl-spans.h`, wrap mode enum from pipeline layer state, `floorf`, GLib assertions/warnings.
- **Integration role:** Core iterator used by texture slicing/meta-texture code to map virtual coords to concrete slice segments.
- **Risks:** Assumes valid `n_spans > 0`; unsupported wrap mode only warned; float boundary behavior can affect edge intersections.
- **Study notes:** Mirrored repeat flips both traversal direction and `iter->flipped`, which downstream code must honor when mapping coords.

### `sources/desktop/mutter/cogl/cogl/cogl-spans.h`
- **Purpose:** Declares span model (`CoglSpan`) and iterator state (`CoglSpanIter`) used for texture span traversal.
- **Key symbols/config:** `CoglSpan{start,size,waste}`, iterator fields for current index/position/intersection and mirror state.
- **Dependencies:** `CoglPipelineWrapMode` via `cogl-pipeline-layer-state.h`, GLib booleans.
- **Integration role:** Shared low-level contract between generic texture span walker and sliced texture/sub-texture implementations.
- **Risks:** Public struct fields mean callers can violate invariants; no encapsulation safety.
- **Study notes:** `waste` is first-class in span definition, enabling padded slice handling.

### `sources/desktop/mutter/cogl/cogl/cogl-sub-texture-private.h`
- **Purpose:** Private object layout for `CoglSubTexture`.
- **Key symbols/config:** `next_texture`, `full_texture`, `sub_x/sub_y` offset; chain-flattening concept documented.
- **Dependencies:** Inherits `CoglTexture`; GLib types.
- **Integration role:** Allows sub-region textures to behave as `CoglTexture` while delegating real storage to an underlying texture.
- **Risks:** Correctness depends on keeping `next_texture` and flattened `full_texture` lifecycle in sync.
- **Study notes:** Flattening avoids deep sub-texture chains during rendering.

### `sources/desktop/mutter/cogl/cogl/cogl-sub-texture.c`
- **Purpose:** Implements `CoglSubTexture` behavior by remapping coords and forwarding most operations to `full_texture`.
- **Key symbols/config:** `cogl_sub_texture_new`, mapping helpers `_map_quad/_unmap_quad`, vfunc overrides (`allocate`, `set_region`, `transform_*`, `foreach_sub_texture_in_region`, GL legacy flush hooks).
- **Dependencies:** Texture core API, texture driver plumbing, GL texture helpers, `CoglTexture2D` type checks.
- **Integration role:** Meta-texture adapter for atlas/subregion usage while still fitting `CoglTextureClass` virtual interface.
- **Risks:**  
  - Potential bug: in `_cogl_sub_texture_set_region`, `full_height` is read via `cogl_texture_get_width(...)` instead of height.  
  - Quad transform rejects coords outside `[0,1]`, forcing software repeat paths.
- **Study notes:** For non-2D full textures, it delegates region iteration and unmaps coords in callback to present subtexture-space virtual coords.

### `sources/desktop/mutter/cogl/cogl/cogl-sub-texture.h`
- **Purpose:** Public API/type macros for creating sub-textures from parent textures.
- **Key symbols/config:** `cogl_sub_texture_new`, GType macros, inclusion guards requiring `<cogl/cogl.h>`.
- **Dependencies:** Public Cogl type system and context/texture API.
- **Integration role:** User-facing entry to create logical texture views for atlasing/subregions.
- **Risks:** Docs note it is not a low-level hardware texture; misuse in APIs expecting raw low-level texture may fail unless resolved through texture interface.
- **Study notes:** Constructor contract enforces sub-rectangle within parent bounds.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d-private.h`
- **Purpose:** Private structure and internal helpers for low-level 2D textures.
- **Key symbols/config:** `CoglTexture2D` fields (`internal_format`, mipmap flags, GL object/target/filter/wrap cache, EGL external hook), `_cogl_texture_2d_create_base`, copy/mipmap invalidation helpers.
- **Dependencies:** Texture base class, pipeline private, GL enums/types.
- **Integration role:** Backend state carrier for driver-specific allocation/copy/mipmap operations.
- **Risks:** GL-specific fields in common struct couple abstraction to GL backend.
- **Study notes:** `egl_image_external` user data/destroy callback suggests external image import lifecycle path.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d-sliced-private.h`
- **Purpose:** Private layout for sliced meta-texture.
- **Key symbols/config:** span arrays (`slice_x_spans`, `slice_y_spans`), `slice_textures` grid, `max_waste`, `internal_format`.
- **Dependencies:** bitmap/pipeline/texture private headers, GLib `GArray`.
- **Integration role:** Holds decomposition from virtual texture to multiple `CoglTexture2D` slices.
- **Risks:** Multiple dynamic arrays require careful disposal/error unwinding.
- **Study notes:** `max_waste` drives slicing aggressiveness.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d-sliced.c`
- **Purpose:** Implements sliced 2D texture allocation, uploads, coordinate transforms, and sub-texture iteration.
- **Key symbols/config:** `setup_spans`, `allocate_slices`, `_cogl_texture_2d_sliced_upload_subregion`, `_cogl_texture_2d_sliced_set_waste`, `_cogl_texture_spans_foreach_in_region` integration, constructors for size/bitmap.
- **Dependencies:** texture core, `cogl-spans`, texture driver capability checks, bitmap conversion/upload helpers, GL wrap/filter forwarding.
- **Integration role:** Compatibility/perf layer for NPOT/oversized textures and repeat behavior over sliced storage.
- **Risks:**  
  - Likely bug in `_cogl_texture_2d_sliced_set_waste`: comment says single-plane only, but code returns `FALSE` when `n_planes == 1` (appears inverted).  
  - Complex waste-fill math and float/int conversions are edge-sensitive.
- **Study notes:** Uses fake span iterators in full-upload path and real span iterators for subregion updates; hardware repeat only possible when effectively one slice and no waste.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d-sliced.h`
- **Purpose:** Public API for creating sliced 2D textures with configurable waste threshold.
- **Key symbols/config:** `cogl_texture_2d_sliced_new_with_size`, `..._new_from_bitmap`, `max_waste` semantics.
- **Dependencies:** Cogl context/types/bitmap public API.
- **Integration role:** Exposes high-level meta-texture strategy to applications needing large/NPOT texture handling.
- **Risks:** Allocation can fail later if slicing disabled (`max_waste < 0`) and hardware cannot create requested size.
- **Study notes:** Documentation explains recursive right/bottom slicing algorithm clearly.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d.c`
- **Purpose:** Implements concrete low-level `CoglTexture2D` object and vfuncs via texture driver backend.
- **Key symbols/config:** `_cogl_texture_2d_allocate`, `_set_region`, `_get_data`, pre-paint mipmap generation, constructors (`new_with_*`, `new_from_bitmap`, optional EGL image).
- **Dependencies:** texture driver vtable, GL driver feature checks, framebuffer/journal flushing for mipmap correctness.
- **Integration role:** Primary non-meta texture implementation used by sliced/sub textures as backing storage.
- **Risks:** Mipmap update correctness depends on flush ordering and backend quirks; allocation is lazy so failures may surface late.
- **Study notes:** `auto_mipmap` and `mipmaps_dirty` gate deferred mipmap generation on actual paint usage.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-2d.h`
- **Purpose:** Public API for low-level 2D textures, including data upload and optional EGL image import.
- **Key symbols/config:** constructors, `CoglEglImageFlags`, `cogl_texture_2d_set_auto_mipmap`.
- **Dependencies:** public context/bitmap/pixel-format APIs.
- **Integration role:** Direct hardware-texturable path, contrasted with meta textures (sliced/sub/atlas).
- **Risks:** `new_from_data` allocates immediately (less configurability); EGL APIs conditional on build/features.
- **Study notes:** Good API docs on lazy allocation and when to prefer bitmap path for pre-allocation config.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-driver.c`
- **Purpose:** Abstract base object for texture backend drivers with stored `CoglDriver` reference.
- **Key symbols/config:** `CoglTextureDriverPrivate{driver}`, construct-only `driver` property, `cogl_texture_driver_get_driver`.
- **Dependencies:** `GObject`, `CoglDriver`.
- **Integration role:** Backend indirection layer so texture classes can call driver-specific implementations via vtables.
- **Risks:** No explicit null checks in getter; relies on correct construction.
- **Study notes:** Recent copyright year indicates ongoing modernization around driver abstraction.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-driver.h`
- **Purpose:** Declares derivable `CoglTextureDriver` class and driver vfunc contract.
- **Key symbols/config:** vfuncs for 2D create/allocate/copy/get/mipmap/etc.
- **Dependencies:** core Cogl types (`CoglTexture2D`, `CoglBitmap`, `CoglFramebuffer`), GLib object system.
- **Integration role:** Central ABI boundary between generic texture logic and backend-specific implementation.
- **Risks:** Optional `texture_2d_get_data` path means callers must handle unsupported readback.
- **Study notes:** Vfunc comments clarify ownership/responsibility split between texture core and backend.

### `sources/desktop/mutter/cogl/cogl/cogl-texture-private.h`
- **Purpose:** Internal texture base class contract, enums, loader union, and shared helpers.
- **Key symbols/config:** `CoglTransformResult`, `CoglTexturePrePaintFlags`, `CoglTextureLoader` source union, large `CoglTextureClass` vfunc set, helper APIs for allocation/upload/format/mipmap/span iteration.
- **Dependencies:** bitmap/pipeline/meta-texture/framebuffer/driver internals.
- **Integration role:** The central internal API that binds all texture subclasses and common operations.
- **Risks:** Large surface area with many implicit invariants; cross-module misuse can break allocation/format assumptions.
- **Study notes:** `foreach_sub_texture_in_region` + span helpers are key abstraction for meta textures.

### `sources/desktop/mutter/cogl/cogl/cogl-texture.c`
- **Purpose:** Implements abstract `CoglTexture` core lifecycle, allocation, format/component policy, data upload/readback, and meta-texture iteration utilities.
- **Key symbols/config:** object private state (`context`, `tex_driver`, `loader`, framebuffer list, size/allocation state, components/premult), `cogl_texture_allocate`, `_cogl_texture_set_region_from_bitmap`, `cogl_texture_get_data`, `_cogl_texture_spans_foreach_in_region`.
- **Dependencies:** bitmap/buffer/framebuffer/offscreen/driver internals; GL helper class for get-data format selection.
- **Integration role:** Shared behavioral foundation for all texture types (2D, sliced, sub, atlas, etc.).
- **Risks:**  
  - Readback path is complex with multiple fallbacks and can silently return 0 on failure.  
  - Framebuffer association relies on destroy signals; stale bookkeeping would affect journal flush correctness.
- **Study notes:** `_cogl_texture_spans_foreach_in_region` is the key bridge from span iterators to callback-based subtexture traversal.

### `sources/desktop/mutter/cogl/cogl/cogl-texture.h`
- **Purpose:** Public base texture API: sizing, format/components, upload/download, allocation, and error domain.
- **Key symbols/config:** `CoglTextureError`, `CoglTextureComponents`, `COGL_TEXTURE_MAX_WASTE`, core getters/setters and upload/readback APIs.
- **Dependencies:** public bitmap/pixel-format/pixel-buffer and GObject declarations.
- **Integration role:** Stable user-facing abstraction that hides whether texture is low-level or meta.
- **Risks:** Some APIs return success/failure without rich diagnostics (`*_set_region` wrappers swallow errors).
- **Study notes:** Docs clearly distinguish internal storage decisions (`components`, `premultiplied`) from source data format.

### `sources/desktop/mutter/cogl/cogl/cogl-trace.c`
- **Purpose:** Implements optional profiling/tracing integration with Sysprof capture writer; includes no-profiler stubs.
- **Key symbols/config:** global `cogl_trace_context`, per-thread `GPrivate` context, start/stop APIs, scoped mark/counter plumbing, output file default `cogl-trace-sp-capture.syscap`.
- **Dependencies:** `sysprof-capture` APIs when `HAVE_PROFILER`, GLib threading/main-context utilities, errno/EPIPE handling.
- **Integration role:** Runtime instrumentation backend used by trace macros in hot codepaths.
- **Risks:**  
  - Several functions assume thread tracing context exists and dereference it; misuse before enable may crash.  
  - Commented TODO notes possible wrong main-context used on EPIPE fallback.
- **Study notes:** Uses mutex to serialize writer operations; per-thread group naming defaults to `t:<tid>`.

### `sources/desktop/mutter/cogl/cogl/cogl-trace.h`
- **Purpose:** Public/inline tracing API and macros, with compile-time no-op fallback when profiler disabled.
- **Key symbols/config:** `CoglTraceHead`, begin/end/describe/mark APIs, scoped macros (`COGL_TRACE_BEGIN_SCOPED`, counters).
- **Dependencies:** GLib/GIO, `HAVE_PROFILER` conditional build.
- **Integration role:** Lightweight instrumentation interface for Cogl and Mutter code.
- **Risks:** Macro-based usage can hide control-flow/lifetime issues if misapplied; enabled-path assumes thread context established.
- **Study notes:** Cleanup attribute helper provides RAII-like scoped end semantics in C.

### `sources/desktop/mutter/cogl/cogl/cogl-types.h`
- **Purpose:** Central public type and enum declarations across Cogl.
- **Key symbols/config:** opaque type typedefs, system/renderer/winsys enums, many GL-aligned enums, `COGL_PRIVATE` macro behavior.
- **Dependencies:** Graphene, GLib/GObject, Cogl macros.
- **Integration role:** Shared foundational header for API consistency and ABI-stable type names.
- **Risks:** Wide dependency surface; changes ripple broadly across API and introspection.
- **Study notes:** Includes texture-related forward declarations (`CoglTexture`, `CoglTexture2D`, `CoglTexture2DSliced`, `CoglSubTexture`) used by many headers.

### `sources/desktop/mutter/cogl/cogl/cogl-util.h`
- **Purpose:** Misc utility macros/helpers (rounding, hashing, region coordinate flipping).
- **Key symbols/config:** `COGL_UTIL_NEARBYINT`, one-at-a-time hash helpers, `cogl_region_to_flipped_array`.
- **Dependencies:** GLib, math, pixel-format/types headers, `mtk` region API.
- **Integration role:** Header-only utility functions used across rendering and bookkeeping paths.
- **Risks:** Macro rounding behavior must be understood for negative values; hashing helpers are non-cryptographic.
- **Study notes:** Region flip helper converts to GL-style origin conventions (`height - y - h`).

### `sources/desktop/mutter/cogl/cogl/cogl.c`
- **Purpose:** Core init and basic utility functions for extension checks and error quarks.
- **Key symbols/config:** `_cogl_check_extension`, `_cogl_driver_error_quark`, `_cogl_system_error_quark`, `cogl_init`.
- **Dependencies:** debug/cpu-caps/context/pipeline/framebuffer/texture internals.
- **Integration role:** Early library bootstrap and shared quark definitions.
- **Risks:** `cogl_init` uses static boolean without explicit thread-safety primitives.
- **Study notes:** Initialization only performs debug env parse + CPU caps setup once.

### `sources/desktop/mutter/cogl/cogl/cogl.h`
- **Purpose:** Master public umbrella header for Cogl API surface.
- **Key symbols/config:** include-guard discipline around `__COGL_H_INSIDE__`, includes nearly all public subsystem headers.
- **Dependencies:** Graphene + all major Cogl public modules, conditional Mutter API and winsys headers.
- **Integration role:** Single include point for consumers and GIR scanning configuration.
- **Risks:** Large include fanout can increase compile-time and accidental API coupling.
- **Study notes:** Special handling for introspection scanner to avoid breaking internal-header inclusion checks.

### `sources/desktop/mutter/cogl/cogl/meson.build`
- **Purpose:** Build/install/introspection definition for `mutter-cogl` library and headers.
- **Key symbols/config:** source/header lists, driver source selection (`have_gl`, `have_gles2`, `have_egl`), GIR generation args, pkg-config metadata.
- **Dependencies:** Meson, GNOME module, project vars (`libmutter_api_version`, deps lists).
- **Integration role:** Declares exact compilation units (including all files above) and exported public headers/introspection artifacts.
- **Risks:** Source list drift can silently omit new files from build/install; conditional toggles alter backend capabilities significantly.
- **Study notes:** Confirms `cogl-spans`, texture stack, and trace modules are part of the main library; introspection builds undefine `COGL_COMPILATION` and define `__COGL_H_INSIDE__`.

