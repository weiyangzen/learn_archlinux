## `sources/graphics/mesa/include/GL/glcorearb.h` (chunk `00f39d7d62aa-00002-of-00002`)

### Purpose
This chunk is the extension-heavy tail of `glcorearb.h`: it declares OpenGL extension tokens, function-pointer typedefs (`PFNGL...PROC`), and optional direct prototypes for many vendor/EXT extensions. It is an ABI-facing header layer, not implementation code.

### Important symbols and configuration
- Extension feature guards: repeated `#ifndef GL_<EXTENSION_NAME> ... #define ... 1`.
- Prototype gate: `#ifdef GL_GLEXT_PROTOTYPES` controls whether `gl...` symbols are declared directly; otherwise consumers use loaded function pointers.
- Large vendor blocks in this chunk:
  - `GL_EXT_direct_state_access` (very large API surface).
  - `GL_EXT_mesh_shader`, `GL_NV_mesh_shader` (mesh/task pipeline enums + draw entry points).
  - Debug/perf/query families: `GL_EXT_debug_*`, `GL_AMD_performance_monitor`, `GL_INTEL_performance_query`.
  - Memory/bindless/unified address families: `GL_NV_bindless_texture`, `GL_NV_shader_buffer_load`, `GL_NV_vertex_buffer_unified_memory`, `GL_NV_memory_attachment`, `GL_NV_memory_object_sparse`.
  - Raster/blend/shading rate/multiview/path rendering families (`EXT/NV/OVR`).
- Token-only extensions are present too (no functions), signaling capability constants for runtime checks.

### Dependencies
- Relies on GL base typedefs/macros from earlier headers/earlier parts of this file: `GLAPI`, `APIENTRY`, `APIENTRYP`, `GLenum`, `GLuint`, `GLsizei`, `GLintptr`, `GLsizeiptr`, etc.
- Uses Khronos integer aliases (`khronos_int64_t`) and 64-bit GL handle types (`GLuint64`, `GLuint64EXT`, `GLint64EXT`) in NV paths.
- Runtime use depends on extension discovery (`glGetStringi`/loader tables) and proc-address loading (`wglGetProcAddress`/`glXGetProcAddress`/EGL equivalents).

### Integration role
- Central contract between Mesa’s exported GL interface and downstream consumers (drivers, loaders, apps, bindings).
- Enables compile-time visibility of extension enums and signatures while deferring availability to runtime capability checks.
- Acts as compatibility bridge for legacy EXT/NV/AMD/INTEL APIs and newer pipeline features in one include surface.

### Risks
- Vendor fragmentation: similar capabilities appear under different extension names/signatures (`EXT` vs `NV` mesh shader variants).
- Misuse risk if code assumes prototypes imply support; real support is runtime-dependent.
- Function-pointer mismatch risk when loaders/types are generated from different header revisions.
- Legacy API overlap (e.g., EXT DSA vs core DSA-era patterns) can cause maintenance confusion and duplicated code paths.
- Namespace/macro collisions are possible in large cross-platform builds with mixed GL headers.

### Study notes
- Treat this file as declarative metadata: map extension blocks to their runtime checks and loader initialization.
- Prioritize reading by capability clusters:
  1. Resource/state APIs (`EXT_direct_state_access`),
  2. Modern pipeline (`EXT/NV_mesh_shader`),
  3. Memory model (`NV_*_unified/bindless/memory_object*`),
  4. Diagnostics (`AMD/INTEL performance`, `EXT debug`).
- When auditing code using this header, verify:
  - extension string check,
  - proc resolution,
  - fallback path for unsupported hardware/API stacks.
