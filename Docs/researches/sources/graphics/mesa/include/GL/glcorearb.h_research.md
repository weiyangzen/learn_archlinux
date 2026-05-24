# Research: sources/graphics/mesa/include/GL/glcorearb.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/include/GL/glcorearb.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glcorearb.h/chunk-00f39d7d62aa-00001-of-00002_research.md` |
| 2 | 262144-430995 | `Docs/researches/chunks/sources/graphics/mesa/include/GL/glcorearb.h/chunk-00f39d7d62aa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-00f39d7d62aa-00001-of-00002`

## Chunk Notes: `sources/graphics/mesa/include/GL/glcorearb.h` (bytes 0–262144)

### Purpose
This is a generated Khronos OpenGL **core-profile API declaration header**: it defines GL types, enum tokens, function-pointer typedefs (`PFNGL...PROC`), and optional direct prototypes for core versions and selected ARB/KHR/AMD extensions.

### Important symbols/configuration
- Include/ABI setup:
  - Header guard: `__gl_glcorearb_h_`
  - Calling/export macros: `APIENTRY`, `APIENTRYP`, `GLAPI`
  - Windows path: conditional `#include <windows.h>` for `_WIN32`
- Type base dependency:
  - `#include <KHR/khrplatform.h>` for fixed-width Khronos types (`khronos_*`)
- Prototype mode switch:
  - `#ifdef GL_GLEXT_PROTOTYPES` exposes `gl...` function declarations directly.
  - Otherwise, consumers typically use function-pointer loading via `PFNGL...PROC`.
- Version partitioning:
  - Large `#ifndef GL_VERSION_X_Y` blocks from `GL_VERSION_1_0` through `GL_VERSION_4_6`.
- Extension partitioning:
  - Many `GL_ARB_*`, `GL_KHR_*`, and some vendor blocks (e.g., `GL_AMD_*`) with constants + optional function typedefs/prototypes.
- File policy note in header:
  - Explicitly says not to include both `glcorearb.h` and `gl.h`/`glext.h` in same translation unit.

### Dependencies
- Direct: `KHR/khrplatform.h`, optional platform `windows.h`.
- Indirect/runtime: GL loader/context system must provide actual function addresses and extension support.
- Spec source: generated from Khronos OpenGL XML registry.

### Integration role
- Serves as the **single API surface contract** for code targeting OpenGL core profile in this repo subtree.
- Bridges compile-time names (enums/types/signatures) with runtime dispatch/loaders.
- Keeps extension/core token/function naming aligned with Khronos registry generation.

### Risks / gotchas
- **Header mixing conflict**: including with `gl.h`/`glext.h` can cause redefinitions/incompatibilities.
- **Calling convention mismatch**: wrong `APIENTRY`/platform setup can break ABI at runtime.
- **Compile-time vs runtime support**: presence of tokens/prototypes does not guarantee driver/context availability.
- **Prototype strategy mismatch**: enabling `GL_GLEXT_PROTOTYPES` without matching link/runtime model can fail.
- **Generated-file drift**: local copy may lag newer registry/driver expectations.
- This chunk ends mid-declaration (`PFNGLNAMEDRENDERBUFFERSTORAGEMULTISAMPLEADVANCEDAMDPROC`), so tail integrity is not verifiable from this partial view.

### Study notes
- Read by strata:
  1. Macro/platform preamble,
  2. core version blocks (`GL_VERSION_*`),
  3. extension blocks (`GL_ARB_*`, `GL_KHR_*`, vendor).
- For API tracing, pair each `PFNGL...PROC` typedef with its `GL_GLEXT_PROTOTYPES` declaration.
- Track aliases where ARB/core define equivalent constants/functions under different names.

### Chunk 2: `chunk-00f39d7d62aa-00002-of-00002`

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
