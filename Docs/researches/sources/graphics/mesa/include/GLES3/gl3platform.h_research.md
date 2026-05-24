# Research: sources/graphics/mesa/include/GLES3/gl3platform.h

Source group: `group-020647-de83b82384ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/GLES3/gl32.h`

**Purpose**
- Generated Khronos GLES C header exposing core OpenGL ES API surface from ES 2.0 through ES 3.2 in one include.
- Provides type aliases, enum/token constants, function-pointer typedefs (`PFNGL...PROC`), and optional direct prototypes (`gl...`).

**Important symbols / configuration**
- Include guards: `__gles2_gl32_h_`.
- Includes `GLES3/gl3platform.h`; ES 2.0 block also includes `KHR/khrplatform.h`.
- `GL_APIENTRYP`, `GL_APICALL`, `GL_APIENTRY`: ABI/calling-convention plumbing.
- `GL_GLES_PROTOTYPES` (default `1`): controls whether direct function declarations are emitted; otherwise only PFN typedefs are available.
- Version feature gates: `GL_ES_VERSION_2_0`, `GL_ES_VERSION_3_0`, `GL_ES_VERSION_3_1`, `GL_ES_VERSION_3_2`.
- `GLDEBUGPROC` and many debug/robustness/compute/tessellation/geometry tokens appear in ES 3.2 section.

**Dependencies**
- Hard dependency on Khronos platform headers (`gl3platform.h` -> `khrplatform.h`) for fixed-width types and API decoration macros.
- Generated from Khronos OpenGL Registry metadata; downstream code relies on token values and signatures matching the spec.

**Integration role**
- Central contract header for GLES consumers in Mesa-adjacent code: compile-time API constants and function signatures.
- Supports both static-link style (`gl...` prototypes) and runtime loader style (`PFNGL...PROC` typedefs).

**Risks**
- Generated file: manual edits are fragile and likely overwritten on regeneration.
- Build/runtime mismatch risk if `GL_GLES_PROTOTYPES` expectations differ across translation units.
- ABI risk if platform calling-convention macros are altered inconsistently.
- Enum aliasing/redefinitions across GL versions can confuse naive tooling (expected in Khronos headers).

**Study notes**
- Treat as spec mirror, not implementation logic.
- For API availability, read by version guard blocks (`2.0` -> `3.2`) rather than scanning full file.
- For loader work, focus on `PFNGL*PROC`; for direct calls, confirm `GL_GLES_PROTOTYPES` path.

---

## `sources/graphics/mesa/include/GLES3/gl3ext.h`

**Purpose**
- Placeholder/coordination header for OpenGL ES 3 extension declarations.
- Documents policy: only ES3-relevant extension tokens/prototypes belong here; ES2-only extensions should use `gl2ext.h`.

**Important symbols / configuration**
- Include guard: `__gl3ext_h_`.
- No extension tokens or functions currently defined in this file snippet.

**Dependencies**
- None in this snippet beyond standard preprocessing.

**Integration role**
- Acts as reserved extension namespace boundary for GLES3 headers.
- Signals intended include layering between `gl3.h`/`gl32.h` and extension headers.

**Risks**
- Easy to assume extension coverage exists here when it may be empty/stale.
- Comment revision metadata is old (`2012`), so actual extension coverage may live elsewhere in the tree.

**Study notes**
- Verify extension availability from runtime extension strings / other extension headers, not this file alone.
- Use as policy/documentation cue more than API surface in current state.

---

## `sources/graphics/mesa/include/GLES3/gl3platform.h`

**Purpose**
- Platform adaptation layer for GLES3 headers, mapping Khronos generic ABI macros to GL-specific names.

**Important symbols / configuration**
- Include guard: `__gl3platform_h_`.
- Includes `KHR/khrplatform.h`.
- Defines if absent:
  - `GL_APICALL` -> `KHRONOS_APICALL`
  - `GL_APIENTRY` -> `KHRONOS_APIENTRY`

**Dependencies**
- Depends on `KHR/khrplatform.h` for canonical platform/compiler calling-convention definitions.

**Integration role**
- Shared low-level dependency consumed by GLES headers (`gl3.h`/`gl32.h`) to keep function declarations ABI-correct across platforms/toolchains.

**Risks**
- Overriding these macros incorrectly can break symbol linkage/calling conventions.
- Divergent local modifications from upstream Khronos conventions can create hard-to-debug binary incompatibilities.

**Study notes**
- Small but critical header: changes here affect every declared GL function signature.
- Prefer upstream-compatible macro behavior unless platform porting absolutely requires deviation.

