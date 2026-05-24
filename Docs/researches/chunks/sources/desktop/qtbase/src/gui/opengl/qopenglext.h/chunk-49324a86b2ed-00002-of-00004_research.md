## `sources/desktop/qtbase/src/gui/opengl/qopenglext.h` (chunk `00002/00004`)

### Purpose
This chunk is a large compatibility declaration block for OpenGL extensions. It exposes:
- Extension presence macros (`GL_ARB_*`, `GL_KHR_*`, `GL_OES_*`, `GL_AMD_*`, `GL_APPLE_*`, `GL_ATI_*`, `GL_EXT_*`)
- Numeric enums/tokens for those extensions
- Function-pointer typedefs (`PFNGL...PROC`)
- Optional direct prototypes behind `#ifdef GL_GLEXT_PROTOTYPES`

### Important symbols and configuration patterns
- Repeated pattern per extension:
  - `#ifndef GL_<EXT>` / `#define GL_<EXT> 1`
  - `#define` enum constants
  - `typedef` for function pointer signatures
  - optional `GLAPI ... APIENTRY ...` prototypes
- Key type/config conditionals in this chunk:
  - `GLhandleARB` differs on Apple (`void *`) vs others (`unsigned int`)
  - `GLsizeiptrARB` / `GLintptrARB` mapped to `ptrdiff_t`
  - `GLfixed` introduced for OES fixed-point APIs
- Very broad API surface included here:
  - Core-era ARB/KHR features (robustness, shader objects, sparse textures, UBO/VBO-era symbols, timer/query families)
  - Legacy fixed-function and vendor APIs (OES fixed-point, ATI fragment shader, APPLE object/vertex extensions, EXT direct state access, framebuffer extensions)

### Dependencies
- Assumes base GL types/macros are already defined (`GLenum`, `GLint`, `GLAPI`, `APIENTRY`, `APIENTRYP`, etc.) from upstream GL headers.
- Behavior depends on compile-time macros:
  - `GL_GLEXT_PROTOTYPES` controls whether callable prototypes are emitted.
  - `__APPLE__` changes ABI-visible type mapping (`GLhandleARB`).

### Integration role
- Serves as a central extension ABI dictionary for Qt’s OpenGL layer.
- Enables both:
  - Static compile-time references to extension constants/types
  - Dynamic function loading via `PFNGL...PROC` signatures in Qt GL function wrappers/loaders.
- This is primarily a declaration/interop header, not implementation logic.

### Risks and maintenance concerns
- ABI mismatch risk if platform type assumptions differ (notably `GLhandleARB` and pointer-sized types).
- Duplicate/alias enums across vendors (AMD/NV/ARB/KHR overlap) can cause confusion when debugging capability paths.
- Legacy/deprecated extension surface is huge; accidental use of obsolete APIs is possible.
- `GL_GLEXT_PROTOTYPES` can create linkage surprises if build/link setup differs from function-pointer loading strategy.
- Chunk is partial (starts/ends mid-block), so cross-chunk consistency and guards must be validated in full file.

### Study notes
- Treat this file as generated/registry-style metadata; review by extension family rather than linearly.
- For runtime behavior, pair this header with Qt’s GL function loader/wrapper implementation (where `PFNGL...PROC` is resolved and gated by context capabilities).
- Prioritize modern paths (ARB/KHR/core-like APIs) over vendor legacy sections unless targeting old drivers/platforms.
