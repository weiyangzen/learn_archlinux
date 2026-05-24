# Research: sources/desktop/mutter/cogl/cogl/driver/gl/gl3/cogl-texture-driver-gl3-private.h

Source group: `group-011553-a19e5bd68403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gl3/cogl-driver-gl3-private.h`

- **Purpose**: Declares the GL3-specific Cogl driver type (`CoglDriverGL3`) as a final GObject subclass of `CoglDriverGL`.
- **Important symbols/configuration**:
  - `struct _CoglDriverGL3 { CoglDriverGL parent_instance; }` indicates no extra instance fields yet.
  - `G_DECLARE_FINAL_TYPE(...)` wires GLib type machinery.
  - `COGL_TYPE_DRIVER_GL3` convenience macro.
- **Dependencies**: `cogl-driver-gl-private.h` (base GL driver class and shared internals).
- **Integration role**: Type declaration used by `cogl-driver-gl3.c` for class registration and virtual method overrides.
- **Risks**: Minimal in this header; future ABI/API changes must keep GObject type consistency.
- **Study notes**: This file is intentionally thin; behavior lives in the `.c` implementation and base-class vfunc contracts.

## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gl3/cogl-driver-gl3.c`

- **Purpose**: Implements the OpenGL 3.x backend driver behavior for Cogl, including context init, format mapping, feature probing, and GL-driver vfunc bindings.
- **Important symbols/configuration**:
  - `G_DEFINE_FINAL_TYPE (CoglDriverGL3, ..., COGL_TYPE_DRIVER_GL)`.
  - `cogl_driver_gl3_context_init`: creates/binds a dummy VAO for forward-compatible GL3 contexts; enables `GL_PROGRAM_POINT_SIZE`.
  - `cogl_driver_gl3_pixel_format_to_gl`: central `CoglPixelFormat -> (internalFormat, format, type)` mapping, including endian-sensitive packed formats and recursive normalization for some FP aliases.
  - `prep_gl_for_pixels_download_full` / `cogl_driver_gl3_prep_gl_for_pixels_download`: configures `GL_PACK_*` pixel-store state for readback stride/subregion.
  - `cogl_driver_gl3_texture_size_supported`: proxy-texture allocation test via `GL_PROXY_TEXTURE_*`.
  - Version gates: `check_gl_version` (requires >= GL 3.1) and `check_glsl_version` (requires parsed GLSL >= driver baseline).
  - `cogl_driver_gl3_update_features`: runtime proc lookup + extension scan + feature flags; hard-fails if texture swizzle unavailable.
  - `cogl_driver_gl3_format_supports_upload`: whitelist of uploadable formats.
  - `cogl_driver_gl3_init`: sets GLSL baseline (`1.40`, non-ES).
- **Dependencies**:
  - Base driver APIs (`CoglDriver`, `CoglDriverGL`, private feature helpers).
  - GL function indirection/macros (`GE`, `GE_HAS`) and renderer proc loading.
  - Texture helper routines (`_cogl_texture_gl_prep_alignment_for_pixels_download`).
- **Integration role**:
  - Registers GL3 overrides in `cogl_driver_gl3_class_init` for both generic driver and GL-specific vfuncs.
  - Produces the paired GL3 texture driver via `create_texture_driver`.
  - Acts as capability gatekeeper for selecting/using GL3 path.
- **Risks**:
  - Pixel-store state is global GL context state; correctness depends on higher layers resetting/containing state transitions.
  - Format mapping complexity (endianness, packed/int formats) is a common source of subtle channel/order bugs.
  - Feature assumptions may fail on unusual drivers despite nominal GL version support.
  - Recursive format remapping must stay acyclic and consistent with declared upload support list.
- **Study notes**:
  - Treat `pixel_format_to_gl` + `format_supports_upload` as a paired contract.
  - Compare required vs optional feature flags to understand fallback behavior and driver rejection conditions.
  - Dummy VAO logic is key for core-profile compatibility.

## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gl3/cogl-texture-driver-gl3-private.h`

- **Purpose**: Declares the GL3-specific texture driver type (`CoglTextureDriverGL3`) as a final subclass of `CoglTextureDriverGL`.
- **Important symbols/configuration**:
  - `G_DECLARE_FINAL_TYPE(...)`.
  - `COGL_TYPE_TEXTURE_DRIVER_GL3`.
- **Dependencies**: `cogl-texture-driver-gl-private.h` for base texture-driver interfaces.
- **Integration role**: Header bridge used by GL3 driver factory and texture driver implementation.
- **Risks**: Minimal; primarily type-system declaration integrity.
- **Study notes**: Mirrors the main GL3 driver header pattern; real behavior is in the companion `.c`.

## FILE: `sources/desktop/mutter/cogl/cogl/driver/gl/gl3/cogl-texture-driver-gl3.c`

- **Purpose**: Implements GL3 texture lifecycle/data-path operations: texture object generation, uploads, subregion updates, and CPU readback.
- **Important symbols/configuration**:
  - `cogl_texture_driver_gl3_gen`: allocates GL texture, binds transiently, sets defaults (`GL_TEXTURE_MAX_LEVEL=0`, min filter), and applies alpha emulation swizzle for `A_8`.
  - `prep_gl_for_pixels_upload_full`: sets `GL_UNPACK_*` state for rowstride/subregion uploads.
  - `cogl_texture_driver_gl3_upload_subregion_to_gl`:
    - Binds bitmap data via `_cogl_bitmap_gl_bind`.
    - Uses `glTexImage2D` when writing full mip level or first-time level storage; otherwise `glTexSubImage2D`.
    - Checks OOM through `cogl_driver_gl_catch_out_of_memory`.
  - `cogl_texture_driver_gl3_upload_to_gl`: full level-0 upload path.
  - `cogl_texture_driver_gl3_gl_get_tex_image`: readback via `glGetTexImage`.
  - `cogl_texture_driver_gl3_find_best_gl_get_data_format`: delegates format choice to driver’s `pixel_format_to_gl`.
  - `cogl_texture_driver_gl3_texture_2d_gl_get_data`: orchestrates download pixel-store setup, bind, and fetch.
  - Class init wires texture-driver and GL-texture-driver vfunc tables.
- **Dependencies**:
  - Core Cogl texture/bitmap/context internals (`cogl-bitmap-private`, `cogl-texture-private`, `cogl-context-private`).
  - GL backend helpers (`_cogl_bind_gl_texture_transient`, `_cogl_texture_get_level_size`, `_cogl_texture_gl_get_format`).
  - Driver capability checks (`cogl_driver_has_feature` for swizzle usage).
- **Integration role**:
  - Concrete GL3 implementation behind generic texture driver interfaces.
  - Relies on `CoglDriverGL3` for pixel-format conversion and download prep semantics.
  - Critical for texture upload/readback correctness across compositing and rendering paths.
- **Risks**:
  - Pixel-store global state side effects if not restored/managed by caller conventions.
  - Mipmap-level initialization logic is correctness-sensitive; wrong level sizing/order can trigger GL errors or incomplete textures.
  - `_cogl_bitmap_gl_bind` semantics (NULL may still be success) require strict error-pointer handling; regressions here can be silent.
  - Swizzle-dependent alpha emulation can break if feature flags and texture setup diverge.
- **Study notes**:
  - Focus on the full-level vs subregion upload branch and max-level handling; this is a frequent GL portability hotspot.
  - Read this together with base `cogl-texture-driver-gl` abstractions to understand invariants around binding, rowstride, and format conversion.

