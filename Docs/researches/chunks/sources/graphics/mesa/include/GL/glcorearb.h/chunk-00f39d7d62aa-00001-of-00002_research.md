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
