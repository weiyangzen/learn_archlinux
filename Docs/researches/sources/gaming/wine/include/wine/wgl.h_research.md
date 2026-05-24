# Research: sources/gaming/wine/include/wine/wgl.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/include/wine/wgl.h`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/include/wine/wgl.h/chunk-6e3897f194f7-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/include/wine/wgl.h/chunk-6e3897f194f7-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/include/wine/wgl.h/chunk-6e3897f194f7-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/include/wine/wgl.h/chunk-6e3897f194f7-00004-of-00005_research.md` |
| 5 | 1048576-1218930 | `Docs/researches/chunks/sources/gaming/wine/include/wine/wgl.h/chunk-6e3897f194f7-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6e3897f194f7-00001-of-00005`

## `sources/gaming/wine/include/wine/wgl.h` (CHUNK `chunk-6e3897f194f7-00001-of-00005`)

### Purpose
- Auto-generated compatibility header for Wine’s WGL/GL/EGL surface: establishes base types, calling conventions, opaque handles, and a very large constant namespace.
- Serves as a canonical enum/token source so Wine code can compile against many OpenGL/EGL versions/extensions without relying on host SDK completeness.

### Important symbols and configuration
- Generation guard: `/* Automatically generated ... DO NOT EDIT! */`.
- Include guard: `__WINE_WGL_H`.
- Platform/calling-convention glue:
  - `#ifdef WINE_UNIX_LIB` sets `GL_NO_PROTOTYPES` and `GLAPIENTRY`.
  - Fallback `GLAPIENTRY __stdcall`.
  - `EGL_CAST(t,x)` macro for typed constant casting.
- Core typedef blocks:
  - GL scalar and pointer types (`GLint`, `GLuint64`, `GLsync`, `GLDEBUGPROC`, etc.).
  - EGL object/handle-like aliases (`EGLDisplay`, `EGLContext`, `EGLImageKHR`, etc.).
  - Win32/WGL-adjacent handles (`HPBUFFERARB`, `HGPUNV`, etc.) and `GPU_DEVICE`.
- Cross-platform forward decls indicate interop scope:
  - `AHardwareBuffer` (Android), `wl_buffer/wl_display/wl_resource` (Wayland).
- Massive macro namespace for:
  - EGL attributes/errors/platform IDs (`EGL_BAD_*`, `EGL_PLATFORM_*`, `EGL_NO_*`).
  - GL core + extension enums (`GL_*`) including ARB/EXT/NV/AMD/OES/KHR aliases.

### Dependencies
- Standard C headers: `stdarg.h`, `stddef.h`, `stdint.h`.
- Windows ABI/types: `windef.h`, `winbase.h`, `wingdi.h`.
- POSIX type support: `sys/types.h`.
- Implied dependency on OpenGL registry-derived generation inputs.

### Integration role
- Acts as a shared ABI boundary header for Wine graphics components and drivers needing consistent WGL/EGL/GL symbol definitions.
- Helps unify Windows-facing APIs with Unix/Wayland/Android-backed implementations through opaque handles and common constants.
- Likely included by dispatch/prototype layers elsewhere in Wine to resolve function pointer types and token values.

### Risks / pitfalls
- Must not be hand-edited; local edits will be overwritten on regeneration.
- Enormous global macro surface increases collision risk and debug noise.
- Many alias macros map identical values across vendor suffixes; can hide accidental extension misuse.
- Weakly typed callback placeholders (`void *` for some debug proc typedefs in this chunk) reduce compile-time type safety.
- ABI/type-width correctness depends on platform headers (`INT_PTR`, `INT64`, `__stdcall`) being consistent.

### Study notes
- For behavioral understanding, continue to later chunks for actual function pointer typedefs/prototypes and WGL entrypoint declarations.
- Trace regeneration path (script/input registry files) before proposing any change.
- When investigating bugs, distinguish:
  - token-definition issues (this file),
  - function loading/dispatch issues (likely elsewhere),
  - runtime extension availability (driver/runtime, not this header).

### Chunk 2: `chunk-6e3897f194f7-00002-of-00005`

## `sources/gaming/wine/include/wine/wgl.h` (CHUNK `chunk-6e3897f194f7-00002-of-00005`)

### Purpose
This chunk is a large constant table of `#define GL_*` numeric enums used by OpenGL/WGL-facing code. It provides symbol compatibility across core GL and many extensions/vendors.

### Important symbols / configuration patterns
- Pure preprocessor definitions; no functions, structs, or logic in this slice.
- Heavy aliasing of identical values across extension namespaces (`ARB`, `EXT`, `OES`, `NV`, `AMD`, `KHR`, etc.).
- Major enum families present:
  - Primitive/state tokens (`GL_LINE_*`, `GL_POINT_*`, `GL_POLYGON_*`, `GL_MODELVIEW*`, `GL_PROJECTION*`).
  - Capability limits (`GL_MAX_*`, `GL_NUM_*`, `GL_MIN_*`).
  - Program/shader pipeline (`GL_PROGRAM_*`, `GL_SHADER_*`, `GL_TESS_*`, `GL_MESH_*`, `GL_TASK_*`).
  - Texture/sampler/format space (`GL_TEXTURE_*`, `GL_SAMPLER_*`, `GL_RGB*`, `GL_RGBA*`, `GL_SRGB*`, `GL_R*`, `GL_RG*`).
  - FBO/RBO/query/sync/pixel transfer (`GL_RENDERBUFFER_*`, `GL_QUERY_*`, `GL_SYNC_*`, `GL_PACK_*`, `GL_PIXEL_*`).

### Dependencies
- Depends on C preprocessor only; values are self-contained.
- Consumed by any Wine components compiling against `wgl.h` for GL token names.
- Runtime dependency is indirect: the numeric enums must match driver/ICD/OpenGL expectations.

### Integration role
Acts as a compatibility bridge so Wine code can compile and reference Windows-style GL/WGL enum names consistently, including legacy and vendor-extension paths.

### Risks
- Token drift risk if upstream GL extension sets evolve and header is not refreshed.
- Alias/collision confusion during maintenance (same value under many names is intentional but easy to misread).
- Legacy/deprecated tokens coexist with modern ones, which can hide unsupported-runtime usage bugs.
- Partial-chunk context: starts/ends mid-table, so validation of completeness must be done against full file.

### Study notes
- Read this file as a generated/curated registry, not hand-authored behavior.
- Track by suffix families (`ARB/EXT/OES/NV/...`) to understand portability expectations.
- For debugging, map runtime errors/cap checks back to these enums (`GL_MAX_*`, `GL_NUM_*`, `GL_*_BINDING`, `GL_*_FORMAT`).
- Expect many synonymous constants with identical numeric IDs; that is API-compat behavior, not duplication mistakes.

### Chunk 3: `chunk-6e3897f194f7-00003-of-00005`

## `sources/gaming/wine/include/wine/wgl.h` (chunk `00003/00005`)

### Purpose
This chunk is the API surface definition layer: it maps a very large set of GL/WGL/EGL numeric constants, declares core GL entry points (`#ifndef GL_NO_PROTOTYPES`), and defines typed function-pointer aliases (`PFN_*`) for runtime symbol loading.

### Important symbols / configuration
- Massive `#define` catalog for:
  - Core and extension `GL_*` enums (texture, transform feedback, uniforms, vertex arrays, framebuffer, sync/timing, etc.).
  - `WGL_*` pixel format/context/pbuffer attributes.
- Wine-specific WGL identifiers appear here:
  - `WGL_RENDERER_*_WINE` (vendor/device/version/memory/profile capability metadata).
- Compile-time switch:
  - `GL_NO_PROTOTYPES` gates direct GL function declarations; when set, consumers rely on function pointers only.
- Function-pointer typedef families:
  - `PFN_wgl*` (Windows GL context/pixel-format APIs),
  - `PFN_egl*` (EGL core + many platform/vendor extensions),
  - `PFN_gl*` (core and extensive extension entry points, including ARB/EXT/NV/OES/QCOM/etc.).

### Dependencies
- Windows/GDI types: `HDC`, `HGLRC`, `PIXELFORMATDESCRIPTOR`, `LAYERPLANEDESCRIPTOR`, `PROC`, `BOOL`, etc.
- GL/EGL typedef universe: `GL*`, `EGL*`, `GLsync`, `GLhandleARB`, etc.
- Platform extension types referenced directly:
  - Wayland (`struct wl_display`, `wl_buffer`, `wl_resource`),
  - Android (`AHardwareBuffer`),
  - OpenCL interop (`struct _cl_context`, `_cl_event`).

### Integration role
This header is a compatibility contract for Wine’s graphics stack: callers and loaders can compile against one canonical symbol/type map while dispatching to whichever GL/WGL/EGL implementation is available at runtime.

### Risks
- Enum alias density (same numeric value under many suffixes) can obscure which extension path is actually in use.
- ABI sensitivity: incorrect `GLAPIENTRY`/typedef signature usage can cause hard-to-debug crashes.
- Extension sprawl increases maintenance burden and risk of drift vs upstream registries.
- This chunk is partial (starts/ends mid-block), so completeness of nearby guards/order can’t be validated from this view alone.

### Study notes
- Read this chunk in three passes: `#define` space, prototype block, then `PFN_*` typedef block.
- Track extension suffixes (`ARB/EXT/NV/OES/QCOM`) as capability families, not separate core features.
- For runtime behavior, pair this header with the actual loader/dispatch code that resolves `PFN_*` symbols and checks extension strings.

### Chunk 4: `chunk-6e3897f194f7-00004-of-00005`

## `sources/gaming/wine/include/wine/wgl.h` (chunk `00004/00005`)

### Purpose
This chunk is a large declaration block for OpenGL/WGL/EGL loader metadata in Wine: mostly `PFN_*` function-pointer typedefs plus macro inventories (`ALL_WGL_EXTS`, `ALL_WGL_FUNCS`, `ALL_WGL_EXT_FUNCS`, `ALL_EGL_EXTS`, `ALL_EGL_FUNCS`, partial `ALL_EGL_EXT_FUNCS`).  
It is defining API surface, not implementing logic.

### Important symbols / configuration
- `PFN_gl*` typedefs: extensive GL core + extension entry points (query/state APIs, DSA, shader/program uniforms, buffer/texture storage, sync/semaphore, vendor paths like `NV`, `AMD`, `EXT`, `ARB`, `OES`, etc.).
- `PFN_wgl*` typedefs: WGL extension/runtime hooks (`wglCreateContextAttribsARB`, pbuffer, swap interval, WINE query renderer helpers).
- `ALL_WGL_EXTS`: canonical extension-name list used through `USE_GL_EXT(...)`.
- `WGL_FIRST_EXTENSION`: base marker (`WGL_3DFX_multisample`) for extension enum/index ordering.
- `ALL_WGL_FUNCS` / `ALL_WGL_EXT_FUNCS`: centralized function inventories via `USE_GL_FUNC(...)`.
- `ALL_EGL_EXTS` / `ALL_EGL_FUNCS` / `ALL_EGL_EXT_FUNCS` (partial in this chunk): EGL equivalent inventories.

### Dependencies
- GL/WGL/EGL base types and calling macros (`GLAPIENTRY`, `GLenum`, `GLsync`, `HDC`, `HGLRC`, `HPBUFFERARB`, `EGL*` types).
- Preprocessor helper macros `USE_GL_EXT` and `USE_GL_FUNC` must be defined by includers/generator code.
- Vendor extension naming conventions must align with upstream headers/spec registries.

### Integration role
- Acts as a schema source for dispatch-table generation, extension capability tracking, and proc-address loading.
- Unifies core + extension symbol enumeration across backends (native GL, WGL bridge, EGL paths), enabling Wine to expose Windows GL APIs over host drivers.

### Risks
- Extremely high churn surface: typo/order drift in macro inventories can break generated tables or extension indexing.
- Duplicate/near-duplicate entry points (`ARB/EXT/NV/OES` variants) increase mismatch risk in loaders and feature gating.
- Platform-handle signatures (`Win32 handle`, fd import/export, Vulkan interop) are ABI-sensitive; wrong typedefs can cause runtime crashes.
- Chunk is partial (starts mid-token and ends mid-macro list), so completeness cannot be verified here.

### Study notes
- Treat this header as declarative input to codegen/dispatch, not manual call sites.
- When debugging missing GL/EGL/WGL symbols, check:
  1. `PFN_*` typedef exists,
  2. symbol appears in corresponding `ALL_*_FUNCS` list,
  3. extension appears in `ALL_*_EXTS` list,
  4. loader-side `USE_GL_FUNC/USE_GL_EXT` expansions are in sync.
- Pay attention to WINE-specific hooks (`wglQuery*WINE`, `wglSetPixelFormatWINE`) as Wine integration seams.

### Chunk 5: `chunk-6e3897f194f7-00005-of-00005`

### `sources/gaming/wine/include/wine/wgl.h` (chunk `6e3897f194f7-00005-of-00005`)

**Purpose**
- This chunk is a large registry layer for OpenGL/EGL capability names and entrypoints, expressed as X-macro lists.
- It centralizes symbol inventories so other code can generate declarations, dispatch tables, loaders, or capability flags by redefining `USE_GL_FUNC` / `USE_GL_EXT` and expanding these lists.

**Important symbols / configuration**
- `ALL_GL_EXTS`: massive list of extension tokens (`GL_ARB_*`, `GL_EXT_*`, `GL_NV_*`, etc.).
- `ALL_GL_FUNCS`: core GL function names (legacy fixed-function + baseline APIs).
- `ALL_GL_EXT_FUNCS`: extension/vendor/modern API function names.
- Leading snippet shows many `egl*` functions via `USE_GL_FUNC(...)`, likely part of a similar EGL function list in this header.
- Pattern depends on preprocessor-driven multi-pass expansion; behavior is controlled externally by how `USE_GL_FUNC` / `USE_GL_EXT` are defined before inclusion/expansion.

**Dependencies**
- Compile-time dependency on the macro contract: callers must define `USE_GL_FUNC` and/or `USE_GL_EXT` correctly.
- Runtime dependency is indirect: generated code will rely on GL/EGL loaders (`wglGetProcAddress`/driver exports) elsewhere.
- Naming depends on Khronos/vendor naming conventions; alias variants (`ARB`, `EXT`, `OES`, etc.) are intentionally co-listed.

**Integration role**
- Serves as a single source of truth for what Wine tracks in GL/EGL surface area.
- Enables consistent generation of parallel artifacts (function pointer members, init code, lookup tables, extension bitsets) without hand-maintaining multiple lists.

**Risks**
- Very high maintenance burden: missing/renamed symbols or stale extensions can silently reduce feature coverage.
- Macro misuse risk: wrong `USE_*` definitions can generate invalid declarations or mismatched tables.
- Duplicate/alias-heavy namespace can cause subtle collisions or redundant handling if downstream code doesn’t normalize variants.

**Study notes**
- Treat this as data, not logic: understanding consumers of these macros is key.
- Next step for deeper research: locate where `ALL_GL_FUNCS` / `ALL_GL_EXT_FUNCS` / `ALL_GL_EXTS` are expanded to see actual generated structures and loading/error behavior.
