# Research: sources/graphics/mesa/include/GL/glext.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/include/GL/glext.h`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glext.h/chunk-45f86271536e-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glext.h/chunk-45f86271536e-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glext.h/chunk-45f86271536e-00003-of-00004_research.md` |
| 4 | 786432-859012 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glext.h/chunk-45f86271536e-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-45f86271536e-00001-of-00004`

## `sources/graphics/mesa/include/GL/glext.h` (chunk 1/4, bytes 0–262144)

### Purpose
Generated Khronos OpenGL extension/core API header for the **compatibility profile**, defining enums, types, function-pointer typedefs, and optional prototypes from GL 1.2 through GL 4.6 plus many `GL_ARB_*` extensions.

### Important symbols / configuration
- `GL_GLEXT_VERSION 20250203`: snapshot/version marker of generated registry output.
- Platform/calling setup:
  - Windows guard includes `windows.h` when needed.
  - Defines `APIENTRY`, `APIENTRYP`, `GLAPI` if missing.
- Prototype gating:
  - `PFNGL...PROC` typedefs are always provided.
  - Actual `gl...` prototypes are only emitted when `GL_GLEXT_PROTOTYPES` is defined.
- Type bridges from Khronos platform header:
  - `GLsizeiptr`, `GLintptr`, `GLhalf`, `GLint64/GLuint64`, `GLsync`, etc.

### Dependencies
- Direct include: `<KHR/khrplatform.h>` (base integer/size types).
- Optional system dependency: `<windows.h>` for Win32 calling conventions.
- Depends on baseline GL scalar types (`GLenum`, `GLuint`, etc.) typically coming from core GL headers.

### Integration role
- Central API contract layer used by loaders/drivers/apps:
  - Maps symbolic constants to numeric values.
  - Declares ABI-stable signatures for dynamic symbol loading (`PFN...PROC`).
  - Bridges core adoption of formerly-extension features (many ARB symbols mirror core GL 3.x/4.x functionality).
- Encodes feature progression:
  - Fixed-function and legacy paths (multitexture/fog/secondary color/imaging).
  - Modern pipeline features (VBO/VAO/FBO/shaders/UBO/SSBO/compute/DSA/SPIR-V/debug output).

### Risks / gotchas
- **Generated file**: manual edits are brittle and likely overwritten by regeneration.
- **Prototype mode mismatch**: defining/not defining `GL_GLEXT_PROTOTYPES` changes link expectations.
- **Loader pitfalls**: having typedefs does not guarantee runtime support; symbols still require context/version/extension checks.
- **Name/enum aliasing**: core and ARB variants coexist (same numeric values), which can confuse feature gating logic.
- **Legacy surface area**: compatibility-only APIs increase accidental usage of deprecated paths.

### Study notes
- Read this header by section markers (`GL_VERSION_X_Y`, then `GL_ARB_*`) to track API evolution.
- Separate mentally into:
  1. Constants/tokens,
  2. Type definitions,
  3. Function-pointer typedefs,
  4. Optional direct prototypes.
- This chunk ends mid-definition at `#ifndef GL_ARB_multi_bind`, so later extension blocks are outside this partial view.

### Chunk 2: `chunk-45f86271536e-00002-of-00004`

## `sources/graphics/mesa/include/GL/glext.h` (chunk `45f86271536e-00002-of-00004`)

### Purpose
This chunk is a declaration block for a large mid-section of OpenGL extensions: it defines extension presence macros, enum tokens, function-pointer typedefs (`PFN...PROC`), and optional C prototypes (`GL_GLEXT_PROTOTYPES`). It is API surface metadata, not runtime logic.

### Important symbols/configuration
- Extension guard pattern: `#ifndef GL_<EXTENSION> ... #define GL_<EXTENSION> 1`.
- Prototype gating: `#ifdef GL_GLEXT_PROTOTYPES` controls direct function declarations.
- Calling/ABI types: heavy use of `GLAPI`, `APIENTRY`, `APIENTRYP`.
- Loader-facing typedef pattern: e.g., `PFNGL...PROC` for dynamic symbol loading.
- Platform-special handling:
  - `GLhandleARB` differs on Apple / `BUILDING_MESA` (`unsigned long` vs `void*` vs `unsigned int`).
- Notable feature families in this slice:
  - Core-ish ARB evolution: multitexture, occlusion query, robustness, shader objects, sparse texture/buffer, VBO/vertex attribs, texture compression/cubemap/float/rectangle, transform feedback, UBO/VAO markers.
  - KHR features: robustness/no-error, subgroup, ASTC enums, parallel shader compile.
  - Legacy OES fixed-point/single-precision APIs and byte-coordinate variants.
  - Vendor blocks: AMD, ATI, APPLE, EXT (including very large `GL_EXT_direct_state_access` and framebuffer-related EXT APIs).

### Dependencies
- Depends on base GL/Khronos typedefs/macros being defined earlier (`GLenum`, `GLsizei`, `GLbitfield`, `khronos_*`, `GLuint64EXT`, etc.).
- Depends on external loader/runtime mechanisms (GLX/EGL/WGL/GetProcAddress-style symbol resolution) when `GL_GLEXT_PROTOTYPES` is not used.

### Integration role
- Acts as a compatibility/interop contract between Mesa headers and consumers (drivers, GL loaders, apps, tooling).
- Enables compile-time recognition of extension tokens and function signatures across many API generations and vendors.
- Supports both modern and legacy code paths in one umbrella header.

### Risks
- High API-surface complexity; easy to call functions without runtime extension support checks.
- Overlapping/aliased enums across vendors can confuse feature detection if not keyed by extension string.
- Legacy blocks (ATI/APPLE/OES fixed-function) increase maintenance burden and accidental usage risk in modern code.
- `GL_GLEXT_PROTOTYPES` can cause linkage/ABI assumptions if build environment doesn’t match loader strategy.
- This chunk ends mid-block (`GL_EXT_framebuffer_object`), so analysis is partial and may miss tail definitions.

### Study notes
- Read in functional clusters, not linearly: textures, buffers, shaders, framebuffer, robustness/debug, vendor legacy.
- Track two levels per extension: enum constants + callable entry points.
- For usage reasoning, pair this header with runtime extension-string checks and loader code in the project.
- `GL_EXT_direct_state_access` block is especially large; consider isolating it first when mapping call sites.

### Chunk 3: `chunk-45f86271536e-00003-of-00004`

## CHUNK Notes: `sources/graphics/mesa/include/GL/glext.h` (chunk-45f86271536e-00003-of-00004)

### Purpose
This chunk is a large registry slice of OpenGL extension API surface definitions. It maps extension names to:
- enum/token constants (`#define GL_*`)
- function-pointer typedefs (`PFNGL...PROC`)
- optional direct prototypes guarded by `#ifdef GL_GLEXT_PROTOTYPES`

It acts as compile-time ABI contract glue between applications/loaders and driver implementations (including Mesa and vendor drivers).

### Important symbols/configuration
- Extension guard pattern: `#ifndef GL_EXT_xxx ... #endif` (and vendor families `GL_NV_*`, `GL_MESA_*`, `GL_INTEL_*`, `GL_HP_*`, `GL_IBM_*`, etc.).
- Loader/prototype switch: `GL_GLEXT_PROTOTYPES` controls whether `GLAPI ... glFoo...` declarations are emitted.
- Heavy capability families in this span:
  - `GL_EXT_*`: framebuffer/object plumbing, geometry/gpu shader variants, memory object/semaphore interop, texture formats/storage, transform feedback, timer queries.
  - `GL_NV_*`: very large vendor feature surface (bindless, mesh/task shader, multicast, command list, path rendering, unified memory, semaphore/timeline, video interop, conservative raster, shading rate image, etc.).
  - `GL_MESA_*`, `GL_INTEL_*`: Mesa/Intel-specific hooks.
- Platform interop tokens/prototypes appear for fd/win32/x11/vulkan/vdpau paths.

### Dependencies
- Relies on base GL typedefs/macros (`GLenum`, `GLuint64`, `GLAPI`, `APIENTRY`, `APIENTRYP`, `GLsync`, etc.) defined earlier (typically via `gl.h` and earlier `glext.h` content).
- Runtime dependency is external symbol loading (`wglGetProcAddress`/`glXGetProcAddress`/EGL loader style) when prototypes are not linked directly.

### Integration role
- Central include for extension-aware builds in Mesa ecosystems.
- Used by loaders, dispatch tables, bindings generators, and app code to keep token values and signatures consistent across vendors/extensions.

### Risks
- Partial/chunked view: starts mid-block and ends mid-`GL_NV_vertex_program`; do not assume completeness.
- Extension overlap/aliasing can confuse feature checks (same concepts with EXT/NV/core variants).
- Prototype visibility mismatch (`GL_GLEXT_PROTOTYPES` on/off) can cause duplicate declarations or unresolved calls if loader strategy is inconsistent.
- Vendor/platform-specific APIs increase portability risk if not capability-gated at runtime.

### Study notes
- Read by extension family, not linearly.
- Track three layers per extension: tokens, function typedefs, prototype gate.
- For practical usage, pair this header with runtime extension-string/capability checks and dispatch-loader code.

### Chunk 4: `chunk-45f86271536e-00004-of-00004`

## CHUNK Notes — `sources/graphics/mesa/include/GL/glext.h` (bytes `786432-859012`)

### Purpose
This chunk is the late section of `glext.h` defining many OpenGL extension interfaces, mostly legacy/vendor-specific blocks (`NV`, `OML`, `OVR`, `PGI`, `S3`, `SGIS`, `SGIX`, `SGI`, `SUN`, `WIN`).  
It provides:
1. `#define` enum tokens.
2. `PFN...PROC` function-pointer typedefs for dynamic loading.
3. Optional direct prototypes behind `#ifdef GL_GLEXT_PROTOTYPES`.

### Important symbols / configuration
- `GL_NV_vertex_program` family:
1. `GL_MAP{1,2}_VERTEX_ATTRIB*_4_NV` constants.
2. Large API surface for program objects/parameters and vertex attrib calls (`glLoadProgramNV`, `glProgramParameter*NV`, `glVertexAttrib*NV`, etc.).
- `GL_NV_video_capture`:
1. Capture buffer/stream constants and status codes (`GL_SUCCESS_NV`, `GL_FAILURE_NV`).
2. Capture control/query APIs (`glBeginVideoCaptureNV`, `glVideoCaptureNV`, stream parameter setters).
- `GL_NV_viewport_swizzle`:
1. Swizzle constants.
2. `glViewportSwizzleNV`.
- `GL_OVR_multiview`:
1. Multiview framebuffer constants.
2. `glFramebufferTextureMultiviewOVR` and named variant.
- Many SGIS/SGIX/SGI/SUN/WIN extension blocks define specialized or historical pipeline features (detail textures, fog functions, texture4D, async markers, fragment lighting, instruments, triangle lists, color tables, etc.).
- Config gate pattern:
1. Per-extension guard: `#ifndef GL_<EXT>`.
2. Prototype gate: `GL_GLEXT_PROTOTYPES`.

### Dependencies
- Relies on core GL typedefs/macros from earlier headers: `GLenum`, `GLuint`, `GLsizei`, `GLboolean`, `GLdouble`, `GLintptrARB`, `GLuint64EXT`, `GLAPI`, `APIENTRY`, `APIENTRYP`.
- Assumes extension loader strategy compatible with `PFN...PROC` types (WGL/GLX/EGL loader or custom dispatch).

### Integration role
- Acts as ABI/compile-time contract between application code and driver-exposed extension entry points.
- Lets code compile against extension names even when runtime support varies by GPU/driver.
- Supports both static-prototype style (`GL_GLEXT_PROTOTYPES`) and runtime function-pointer resolution style.

### Risks
1. Heavy vendor specificity and legacy surface area; many extensions may be unavailable on modern stacks.
2. Calling extension functions without runtime capability checks can crash or no-op depending on loader/driver behavior.
3. `GL_GLEXT_PROTOTYPES` use can conflict with projects that expect explicit function-pointer loading.
4. Similar symbol families across vendors can cause confusion when mapping to modern core equivalents.
5. Chunk starts mid-token (`B9_4_NV`), so boundary context is incomplete.

### Study notes
1. Treat this section as a reference catalog, not a portability baseline.
2. For practical use, group by vendor and feature era; prioritize modern/core replacements where possible.
3. When auditing code, verify two things together: extension string/version checks and non-null function pointer resolution.
4. `NV_vertex_program` and many `SGI*`/`SUN*` blocks are historically important but usually legacy in current GL applications.
