# Research: sources/desktop/mutter/cogl/cogl/driver/gl/gles2/cogl-texture-driver-gles2-private.h

Source group: `group-011554-78128ab67790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gles2/cogl-driver-gles2-private.h`

**Purpose**
- Declares the GLES2-specific `CoglDriver` subtype used by Cogl’s GL backend.
- Provides type plumbing only; no behavior here.

**Important symbols/configuration**
- `struct _CoglDriverGLES2 { CoglDriverGL parent_instance; }`
- `G_DECLARE_FINAL_TYPE (CoglDriverGLES2, ...)`
- `COGL_TYPE_DRIVER_GLES2` macro

**Dependencies**
- Inherits from GL driver base via `cogl-driver-gl-private.h`.
- Uses GObject type system macros.

**Integration role**
- Header is the private contract consumed by `cogl-driver-gles2.c` and other internal GLES2 code.
- Establishes final (non-derivable) class identity for vfunc wiring done in `.c`.

**Risks**
- Minimal risk in this file itself; mistakes here would cause type-registration/runtime-cast failures.

**Study notes**
- Treat as class declaration anchor; behavioral logic lives entirely in the implementation unit.


## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gles2/cogl-driver-gles2.c`

**Purpose**
- Implements GLES2 driver behavior: feature detection, GL/GLES version checks, pixel-format mapping, readback format policy, and class vfunc binding.

**Important symbols/configuration**
- Type definition: `G_DEFINE_FINAL_TYPE (CoglDriverGLES2, ...)`.
- Core vfunc implementations:
  - `cogl_driver_gles2_update_features`
  - `cogl_driver_gles2_pixel_format_to_gl`
  - `cogl_driver_gles2_get_read_pixels_format`
  - `cogl_driver_gles2_format_supports_upload`
  - `cogl_driver_gles2_texture_size_supported`
  - `cogl_driver_gles2_query_max_texture_units`
- Version helpers:
  - `_cogl_get_gl_version` + `check_gl_version` (requires ES >= 2.0)
  - `_cogl_get_glsl_version` + `check_glsl_version` (checks advertised GLSL ES vs driver requirement)
- Compatibility fallback `#ifndef` GL enum defines for missing headers.
- Feature toggles based on version/extensions:
  - sized RGBA, BGRA8888, RG textures, half-float, norm16, sampler objects, map buffer, packed depth-stencil, etc.
  - quirk flag for `Mali-400 MP` mipmap flush behavior.

**Dependencies**
- Cogl driver/context/feature internals (`cogl-*-private.h`).
- GL entrypoint infrastructure (`GE`, `GE_HAS`, proc lookup).
- Extension parsing helpers (`_cogl_check_extension`, `_cogl_feature_check_ext_functions`).
- GLib/GObject and error propagation (`GError`, `g_set_error`, assertions).

**Integration role**
- This is the GLES2 backend policy layer beneath higher Cogl abstractions.
- Supplies canonical Cogl↔GL format translation that texture/pixel paths rely on.
- Decides runtime capabilities that gate code paths across rendering and texture upload/readback.

**Risks**
- Heavy reliance on feature flags and extension strings; mis-detection can produce invalid GL calls.
- Recursive fallback in `pixel_format_to_gl` is deliberate but brittle if new formats are added without consistent fallback paths.
- Several unsupported formats hit `g_assert_not_reached()`: safe for invariant enforcement, unsafe if upstream validation regresses.
- BGRA internal format handling intentionally uses `GL_BGRA` not `GL_BGRA8`; future driver evolution may need revisiting.
- Renderer-string exact match quirk (`"Mali-400 MP"`) is fragile/vendor-specific.

**Study notes**
- Read `pixel_format_to_gl` first; it encodes most portability constraints (ES2 vs ES3 rules, renderable internal formats).
- Then trace `update_features` to understand how capabilities unlock those mappings.
- Cross-check feature IDs with texture driver usage to see which upload/readback paths are reachable.


## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gles2/cogl-texture-driver-gles2-private.h`

**Purpose**
- Declares the GLES2-specific texture driver subtype for GL texture operations.

**Important symbols/configuration**
- `G_DECLARE_FINAL_TYPE (CoglTextureDriverGLES2, ...)`
- `COGL_TYPE_TEXTURE_DRIVER_GLES2`

**Dependencies**
- Base class include: `cogl-texture-driver-gl-private.h`.
- GObject type system.

**Integration role**
- Private type declaration used by the GLES2 texture implementation and by main GLES2 driver when instantiating texture driver.

**Risks**
- Very low; declaration-only.
- Any mismatch with implementation type names would break `g_object_new()` construction paths.

**Study notes**
- Pair with `.c` for actual upload/download behavior and backend-specific limitations.


## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gles2/cogl-texture-driver-gles2.c`

**Purpose**
- Implements GLES2 texture driver operations: texture object creation, upload paths (full/subregion), pixel-store alignment handling, and explicit lack of direct `glGetTexImage` support.

**Important symbols/configuration**
- Type: `G_DEFINE_FINAL_TYPE (CoglTextureDriverGLES2, ...)`.
- Texture creation:
  - `cogl_texture_driver_gles2_gen` (`glGenTextures`, bind transiently, sets min filter `GL_LINEAR` for 2D/3D).
- Upload preparation helpers:
  - `prep_gl_for_pixels_upload_full`
  - `_cogl_texture_driver_prep_gl_for_pixels_upload`
  - `prepare_bitmap_alignment_for_upload`
- Upload implementations:
  - `cogl_texture_driver_gles2_upload_to_gl` (full `glTexImage2D`)
  - `cogl_texture_driver_gles2_upload_subregion_to_gl` (subregion + conditional storage init)
- Readback/get-data behavior:
  - `gl_get_tex_image` returns `FALSE` (unsupported on GLES path).
  - `find_best_gl_get_data_format` hardcodes RGBA/UNSIGNED_BYTE.
  - `texture_2d_is_get_data_supported` returns `FALSE`.
- Class vfunc bindings in `class_init`.

**Dependencies**
- Cogl bitmap/texture/context internals and GL helper layers.
- Feature gate `COGL_FEATURE_ID_UNPACK_SUBIMAGE` for row-length/skip pixel store usage.
- Buffer mapping helpers `_cogl_bitmap_gl_bind/unbind`.
- Error and OOM handling through Cogl GL driver helpers.

**Integration role**
- Operational backend for texture data movement on GLES2.
- Invoked by higher texture abstractions after format decisions made by main GLES2 driver.
- Cooperates with transient binding/state-prep helpers to minimize global GL state assumptions.

**Risks**
- On platforms without `UNPACK_SUBIMAGE`, subregion uploads can trigger extra bitmap copies (CPU/memory cost).
- Alignment logic depends on rowstride/packing assumptions; malformed strides could cause asserts/copies.
- `glTexSubImage2D` path has nuanced “first upload to mip level” behavior; incorrect max-level tracking upstream could break updates.
- No direct `get_data` support means readback depends on slower render+readpixels fallback.

**Study notes**
- Key learning path: follow `upload_subregion_to_gl` end-to-end (slice/copy decision, pixel-store setup, bind/map, TexImage vs TexSubImage branch).
- Compare with non-GLES texture driver to understand what GLES removes (`glGetTexImage`, richer pixel-store semantics).

