# Research: sources/graphics/mesa/docs/_extra/specs/WL_create_wayland_buffer_from_image.spec

Source group: `group-020583-f460103180ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/_extra/specs/EGL_MESA_device_software.txt`
- **Purpose:** Defines a software EGL device that is enumerable via device APIs even without a real device node.
- **Key symbols/config:** Extension string `EGL_MESA_device_software`; detection via `eglQueryDeviceStringEXT(..., EGL_EXTENSIONS)`.
- **Dependencies:** Requires `EGL_EXT_device_query`; written against EGL 1.5.
- **Integration role:** Lets `eglQueryDevicesEXT` include a software-only backend in normal device enumeration flows.
- **Risks:** DRAFT status and unassigned extension number; behavior relies on extension-string probing.
- **Study notes:** Pure behavior extension (no new tokens/functions), mainly classification semantics for software devices.

## `sources/graphics/mesa/docs/_extra/specs/EGL_MESA_drm_image_formats.txt`
- **Purpose:** Expands `EGL_MESA_drm_image` with extra DRM buffer formats needed by Glamor.
- **Key symbols/config:** Adds `EGL_DRM_BUFFER_FORMAT_ARGB2101010_MESA (0x3290)`, `...ARGB1555... (0x3291)`, `...RGB565... (0x3292)`.
- **Dependencies:** Requires `EGL_MESA_drm_image`.
- **Integration role:** Broadens acceptable `EGL_IMAGE_FORMAT_MESA` values for `eglCreateDRMImageMESA`.
- **Risks:** Proposal status; only one channel permutation per format family (intentional restriction).
- **Study notes:** CPU-endian format definitions are explicit; useful for interoperability correctness.

## `sources/graphics/mesa/docs/_extra/specs/EGL_MESA_platform_surfaceless.txt`
- **Purpose:** Introduces a platform with no native window/pixmap surfaces.
- **Key symbols/config:** `EGL_PLATFORM_SURFACELESS_MESA (0x31DD)`; must pass `EGL_DEFAULT_DISPLAY`.
- **Dependencies:** EGL 1.5+ or EGL 1.4 + `EGL_EXT_platform_base`.
- **Integration role:** Enables EGL/OpenGL(ES) usage without a window system; pbuffers remain valid if config allows.
- **Risks:** DRAFT status; explicit failure for platform window/pixmap surface creation (`EGL_BAD_NATIVE_WINDOW/PIXMAP`).
- **Study notes:** Extension semantics are largely negative constraints plus display acquisition path.

## `sources/graphics/mesa/docs/_extra/specs/EGL_MESA_query_driver.txt`
- **Purpose:** Exposes driver name and driver option XML through EGL display queries.
- **Key symbols/config:** `eglGetDisplayDriverName`, `eglGetDisplayDriverConfig`; config string is heap-allocated and caller-freed.
- **Dependencies:** EGL 1.0.
- **Integration role:** Supports tooling/config UIs before/after initialization with machine-readable driver options.
- **Risks:** Memory ownership pitfalls; XML allocation can fail (`EGL_BAD_ALLOC`); typo noise in spec text (“Contibutors”, parameter naming history).
- **Study notes:** Includes DTD contract for config XML, useful for parser/schema validation.

## `sources/graphics/mesa/docs/_extra/specs/EGL_MESA_x11_native_visual_id.txt`
- **Purpose:** Makes `EGL_NATIVE_VISUAL_ID` relevant in `eglChooseConfig()` for X11 displays.
- **Key symbols/config:** No new tokens; modifies config-selection rule to honor native visual ID on `EGL_PLATFORM_X11_EXT` with `EGL_ALPHA_SIZE > 0`.
- **Dependencies:** None beyond EGL 1.5 wording baseline.
- **Integration role:** Improves config matching on X11 where visual compatibility matters.
- **Risks:** Number still TBD; narrowly scoped condition can surprise callers expecting broader behavior.
- **Study notes:** Completed/shipping (2024); explicitly patches EGL 1.5 selection text.

## `sources/graphics/mesa/docs/_extra/specs/EXT_shader_integer_mix.spec`
- **Purpose:** Extends GLSL `mix()` boolean-select variant to `int`, `uint`, and `bool` types.
- **Key symbols/config:** `GL_EXT_shader_integer_mix`; no new API/tokens; shader enable via `#extension`.
- **Dependencies:** OpenGL 3.0 or GLES 3.0; interacts with `GL_ARB_ES3_compatibility`.
- **Integration role:** Removes need for awkward cast-based select patterns in integer/boolean shader code.
- **Risks:** Extension number TBD; requires compile-time extension enable in affected shaders.
- **Study notes:** Explicitly forbids numeric interpolation semantics for integers (selection-only).

## `sources/graphics/mesa/docs/_extra/specs/EXT_shader_samples_identical.txt`
- **Purpose:** Adds a shader query to test whether all samples of a multisample texel are identical.
- **Key symbols/config:** `textureSamplesIdenticalEXT(...)` for `gsampler2DMS` and array form; `GL_EXT_shader_samples_identical`.
- **Dependencies:** OpenGL 3.2 or GLES 3.1 or `ARB_texture_multisample`.
- **Integration role:** Enables conditional fast paths in custom MSAA resolve filters.
- **Risks:** Spec marked incomplete; allows false negatives by design; SPIR-V extension mapping noted as not yet written.
- **Study notes:** Behavior is advisory (“can be determined”), not a strict proof of sample equality.

## `sources/graphics/mesa/docs/_extra/specs/INTEL_shader_atomic_float_minmax.txt`
- **Purpose:** Adds float atomics (`min`, `max`, `exchange`, `compSwap`) for buffer/shared variables.
- **Key symbols/config:** `GL_INTEL_shader_atomic_float_minmax`; new atomic overloads on `float`.
- **Dependencies:** OpenGL 4.2 / GLES 3.1 / `ARB_shader_storage_buffer_object` or `ARB_compute_shader`; ties to SPIR-V Intel capability.
- **Integration role:** Exposes hardware-supported float RMW operations for parallel algorithms.
- **Risks:** In-progress status; nuanced NaN and signed-zero behavior (including known Skylake sign issue).
- **Study notes:** NaN ordering rules are explicit and nontrivial; correctness-sensitive for numerical kernels.

## `sources/graphics/mesa/docs/_extra/specs/MESA_bgra.txt`
- **Purpose:** Adds `BGR/BGRA` upload formats for GLES with RGB8/RGBA8-family internal formats.
- **Key symbols/config:** `GL_BGR_EXT (0x80E0)`, `GL_BGRA_EXT (0x80E1)` accepted by `TexImage2D/TexSubImage2D`.
- **Dependencies:** GLES 2.0; interaction with `EXT_clear_texture`.
- **Integration role:** Helps virtualization/compat scenarios where guest APIs expect BGRA paths.
- **Risks:** Uses EXT token names in a MESA extension context; ensure API acceptance matrices are implemented exactly.
- **Study notes:** Extends clear-texture accepted formats when `EXT_clear_texture` is present.

## `sources/graphics/mesa/docs/_extra/specs/MESA_configless_context.spec`
- **Purpose:** Allows EGL context creation without binding to a specific `EGLConfig`.
- **Key symbols/config:** `EGL_NO_CONFIG_MESA ((EGLConfig)0)` for `eglCreateContext`.
- **Dependencies:** EGL 1.4+.
- **Integration role:** One context can render across surfaces with differing configs, reducing context churn.
- **Risks:** Superseded by `EGL_KHR_no_config_context`; corner cases (single vs double-buffered switches) intentionally unspecified.
- **Study notes:** Important for compatibility rules in `eglMakeCurrent` and context/surface match checks.

## `sources/graphics/mesa/docs/_extra/specs/MESA_copy_sub_buffer.spec`
- **Purpose:** Adds partial back-to-front buffer copy for GLX drawables.
- **Key symbols/config:** `glXCopySubBufferMESA(Display*, GLXDrawable, x,y,w,h)`.
- **Dependencies:** OpenGL 1.0+, GLX 1.0+.
- **Integration role:** Efficient expose-event repaint for double-buffered windows.
- **Risks:** GLX protocol not standardized for it; behavior relies on client-side/Xlib implementation details.
- **Study notes:** Includes implicit `glFlush` for current drawable/context case.

## `sources/graphics/mesa/docs/_extra/specs/MESA_drm_image.spec`
- **Purpose:** Creates/imports/exports EGLImages backed by DRM buffers.
- **Key symbols/config:** `eglCreateDRMImageMESA`, `eglExportDRMImageMESA`; tokens `EGL_DRM_BUFFER_*_MESA`.
- **Dependencies:** EGL 1.4+, `EGL_KHR_base_image`.
- **Integration role:** Core bridge between EGL images and DRM/KMS handles/names/stride.
- **Risks:** Proposal status; cursor use requires strict `64x64`; global-name export has security/ownership implications outside spec scope.
- **Study notes:** Base extension later expanded by `EGL_MESA_drm_image_formats`.

## `sources/graphics/mesa/docs/_extra/specs/MESA_framebuffer_flip_y.txt`
- **Purpose:** Adds framebuffer-level Y-axis inversion for reads/writes.
- **Key symbols/config:** `GL_FRAMEBUFFER_FLIP_Y_MESA (0x8BBB)`; `FramebufferParameteriMESA`, `GetFramebufferParameterivMESA` (for GLES 3.0 support).
- **Dependencies:** GLES 3.0 / OpenGL 4.3 / `ARB_framebuffer_no_attachments`.
- **Integration role:** Simplifies coordinate-system reconciliation between APIs/surfaces.
- **Risks:** Proposal status; invalid on default framebuffer query path (`INVALID_OPERATION`).
- **Study notes:** Flip is FBO state, not attachment state, which affects expectations for texture update paths.

## `sources/graphics/mesa/docs/_extra/specs/MESA_image_dma_buf_export.txt`
- **Purpose:** Exports EGLImage as dma-buf metadata + FDs (single/multi-plane).
- **Key symbols/config:** `eglExportDMABUFImageQueryMESA`, `eglExportDMABUFImageMESA`; uses `EGLuint64KHR` modifiers.
- **Dependencies:** EGL 1.4+, `EGL_KHR_base_image`, Linux dma-buf kernel support.
- **Integration role:** Complements `EGL_EXT_image_dma_buf_import` for round-trip sharing.
- **Risks:** Caller must close returned FDs; plane/fd count mismatch contract uses `-1` placeholders and can be mishandled.
- **Study notes:** Two-step query/export flow is mandatory for safe array sizing.

## `sources/graphics/mesa/docs/_extra/specs/MESA_pack_invert.spec`
- **Purpose:** Adds top-to-bottom packing mode for pixel readback paths.
- **Key symbols/config:** `PACK_INVERT_MESA (0x8758)` in `PixelStore*` and getters.
- **Dependencies:** OpenGL 1.0+.
- **Integration role:** Removes post-readback image inversion for common file formats.
- **Risks:** Packing-only; no corresponding unpack behavior, so users may assume nonexistent symmetry.
- **Study notes:** Alters row address equation directly; useful to verify in pack-stride code paths.

## `sources/graphics/mesa/docs/_extra/specs/MESA_pixmap_colormap.spec`
- **Purpose:** GLX pixmap creation variant that accepts explicit X colormap.
- **Key symbols/config:** `glXCreateGLXPixmapMESA(Display*, XVisualInfo*, Pixmap, Colormap)`.
- **Dependencies:** OpenGL 1.0+, GLX 1.0+.
- **Integration role:** Supports correct RGB rendering on non-TrueColor visuals in Mesa’s client-side GLX model.
- **Risks:** Client-side extension only; portability outside Mesa stacks is limited.
- **Study notes:** Targets legacy visual classes where pixel-value mapping needs colormap context.

## `sources/graphics/mesa/docs/_extra/specs/MESA_query_renderer.spec`
- **Purpose:** Pre-context and current-context renderer capability/introspection API for GLX.
- **Key symbols/config:** `glXQueryRendererIntegerMESA/StringMESA` plus “Current” variants; many `GLX_RENDERER_*_MESA` attributes.
- **Dependencies:** GLX 1.4, `GLX_ARB_create_context`, `GLX_ARB_create_context_profile`.
- **Integration role:** Enables renderer selection and startup policy decisions (HW/SW, versions, memory, preferred profile).
- **Risks:** Several issues remain unresolved (renderer count, UMA semantics, string equivalence, value type width).
- **Study notes:** Handles non-PCI systems with `0xFFFFFFFF` fallback for IDs; advises string queries as backup.

## `sources/graphics/mesa/docs/_extra/specs/MESA_release_buffers.spec`
- **Purpose:** Explicitly frees Mesa GLX software ancillary buffers tied to a drawable.
- **Key symbols/config:** `glXReleaseBuffersMESA(Display*, GLXDrawable) -> Bool`.
- **Dependencies:** OpenGL 1.0+, GLX 1.0+.
- **Integration role:** Resource lifecycle control in client-side GLX where server-side destroy events are not directly tracked.
- **Risks:** Using drawable after release is undefined.
- **Study notes:** Pure client-side housekeeping API; no protocol/state additions.

## `sources/graphics/mesa/docs/_extra/specs/MESA_sampler_objects.spec`
- **Purpose:** Backports GLES3 sampler-object API to GLES2 contexts.
- **Key symbols/config:** ES3-named sampler entry points; token `SAMPLER_BINDING (0x8919)`.
- **Dependencies:** GLES 2.0; interaction gating with `EXT_shadow_samplers`, `EXT_texture_filter_anisotropic`, `EXT_texture_sRGB_decode`, `OES_texture_border_clamp`.
- **Integration role:** Improves GLES2 app compatibility without requiring full GLES3 feature level.
- **Risks:** Some sampler pnames become `INVALID_ENUM` when companion extensions are absent.
- **Study notes:** In GLES3+ contexts extension string may be present only for compatibility and has no extra effect.

## `sources/graphics/mesa/docs/_extra/specs/MESA_shader_integer_functions.txt`
- **Purpose:** Provides a GLSL subset of `ARB_gpu_shader5` focused on integer functionality and conversion rules.
- **Key symbols/config:** `GL_MESA_shader_integer_functions`; adds implicit conversion logic, overload resolution rules, and many built-ins (`frexp/ldexp`, bitfield ops, carry/borrow, extended multiply).
- **Dependencies:** GLSL 1.30 or GLSL ES 3.00; interacts with `ARB_gpu_shader5`, `ARB_gpu_shader_fp64`, `NV_gpu_shader5`.
- **Integration role:** Enables modern integer shader idioms on broader hardware/driver coverage.
- **Risks:** Complex overload/conversion interactions can cause compile-time ambiguity; one issue remains unresolved (naming rationale).
- **Study notes:** Designed as strict subset of `ARB_gpu_shader5`; spec text intentionally mirrors upstream language for diffability.

## `sources/graphics/mesa/docs/_extra/specs/MESA_swap_control.spec`
- **Purpose:** Controls GLX swap interval (minimum frame periods per buffer swap).
- **Key symbols/config:** `glXSwapIntervalMESA(interval)`, `glXGetSwapIntervalMESA()`.
- **Dependencies:** None explicit.
- **Integration role:** Vsync/throttling behavior control for direct-rendering GLX contexts.
- **Risks:** Only direct contexts; returns `GLX_BAD_CONTEXT` otherwise; compatibility question with `GL_EXT_swap_control` unresolved.
- **Study notes:** Default interval is 0; interval is per-window/current context association, not render-context state.

## `sources/graphics/mesa/docs/_extra/specs/MESA_texture_const_bandwidth.spec`
- **Purpose:** Adds a tiling mode flag to avoid data-dependent bandwidth compression for side-channel mitigation.
- **Key symbols/config:** `CONST_BW_TILING_MESA (0x8BBE)` used with `TEXTURE_TILING_EXT` and internalformat tiling queries.
- **Dependencies:** Requires `EXT_memory_object`.
- **Integration role:** Security/perf-policy control on a per-texture basis for compressed tiling formats (UBWC/AFBC-like).
- **Risks:** Proposal status; effectiveness depends on driver/hardware honoring tiling selection semantics.
- **Study notes:** Query+set integration is via existing `EXT_memory_object` parameter plumbing.

## `sources/graphics/mesa/docs/_extra/specs/MESA_texture_signed_rgba.spec`
- **Purpose:** Backports signed normalized RGBA texture formats to pre-3.1 GL.
- **Key symbols/config:** `RGBA_SNORM (0x8F93)`, `RGBA8_SNORM (0x8F97)`, `SIGNED_NORMALIZED (0x8F9C)`.
- **Dependencies:** OpenGL 2.0 wording base; interacts with `ARB_texture_float`; references `ARB_texture_compression_rgtc`.
- **Integration role:** Enables signed texture sampling without shader scale/bias workarounds.
- **Risks:** Spec is partial/informal in places (missing contact/status); conversion nuances allow implementation leeway.
- **Study notes:** Signed byte-to-float mapping discussion is central; fixed-function usefulness is limited due clamping behavior.

## `sources/graphics/mesa/docs/_extra/specs/MESA_window_pos.spec`
- **Purpose:** Sets raster position directly in window coordinates, bypassing transforms/clipping.
- **Key symbols/config:** Full `WindowPos{2,3,4}{d,f,i,s}[v]MESA` function family.
- **Dependencies:** OpenGL 1.0.
- **Integration role:** Simplifies setup for `DrawPixels`/`CopyPixels`/`Bitmap`.
- **Risks:** Must not be called inside `Begin/End`; spec contains minor typos/signature typo (4d form).
- **Study notes:** Functional intent matches later standardized window-position functionality.

## `sources/graphics/mesa/docs/_extra/specs/MESA_ycbcr_texture.spec`
- **Purpose:** Adds YCbCr texture storage/sampling path for 2D textures.
- **Key symbols/config:** `YCBCR_MESA (0x8757)`, `UNSIGNED_SHORT_8_8_MESA (0x85BA)`, `...REV... (0x85BB)`.
- **Dependencies:** OpenGL 1.0+; influenced by `NV_texture_rectangle`.
- **Integration role:** Stores YCbCr natively and converts to RGB at texture sampling time.
- **Risks:** Limited scope (no general pixel-transfer conversion); strict format/internalFormat pairing and `TexSubImage2D` constraints.
- **Study notes:** Specifies packed 16-bit two-component layout and odd/even column chroma interpretation.

## `sources/graphics/mesa/docs/_extra/specs/WL_bind_wayland_display.spec`
- **Purpose:** Binds a Wayland compositor display to EGL and enables wl_buffer/EGLImage interop.
- **Key symbols/config:** `eglBindWaylandDisplayWL`, `eglUnbindWaylandDisplayWL`, `eglQueryWaylandBufferWL`; tokens `EGL_WAYLAND_BUFFER_WL`, `EGL_WAYLAND_PLANE_WL`, YUV format enums, `EGL_WAYLAND_Y_INVERTED_WL`.
- **Dependencies:** EGL 1.4+, `EGL_KHR_base_image`.
- **Integration role:** Server-side Wayland-EGL bridge including multi-plane buffer handling and orientation query.
- **Risks:** Proposal status; default behavior when Y-inversion query unsupported is asymmetric (treat as inverted).
- **Study notes:** Plane-indexed `eglCreateImageKHR` usage is the key operational flow for compositor implementations.

## `sources/graphics/mesa/docs/_extra/specs/WL_create_wayland_buffer_from_image.spec`
- **Purpose:** Creates client-side `wl_buffer` sharing storage with an `EGLImage`.
- **Key symbols/config:** `eglCreateWaylandBufferFromImageWL(EGLDisplay, EGLImageKHR)`.
- **Dependencies:** EGL 1.4+, `EGL_KHR_base_image`.
- **Integration role:** Completes zero-copy path for nested compositors (EGLImage -> wl_buffer attachment).
- **Risks:** Proposal status; `EGL_BAD_MATCH` reasons are implementation-dependent (format/tiling/memory accessibility).
- **Study notes:** Designed to pair with `EGL_WL_bind_wayland_display` import path.

## `sources/graphics/mesa/docs/_extra/specs/enums.txt`
- **Purpose:** Local enum allocation ledger and quick mapping across Mesa extensions.
- **Key symbols/config:** Mesa GL blocks `0x8750-0x875F`, `0x8BB0-0x8BBF`; unused EGL block `0x3290-0x329F`; per-extension token table.
- **Dependencies:** Declares Khronos XML registries as authoritative source (`egl.xml`, `gl.xml`, `glx.xml`, `wgl.xml`).
- **Integration role:** Cross-check file for avoiding token collisions and validating spec token assignments.
- **Risks:** Not the source of truth; can drift from Khronos XML and from evolving drafts.
- **Study notes:** Useful to verify that tokens in this work item line up (for example `GL_FRAMEBUFFER_FLIP_Y_MESA 0x8BBB`, DRM extra formats `0x3290-0x3292`).

