# Research: sources/graphics/mesa/include/GLES3/gl3.h

Source group: `group-020646-69806af86be7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/GLES3/gl3.h`

- **Purpose**
  - Generated Khronos C API header for OpenGL ES up to **3.0** (plus ES 2.0 baseline) for the `gles2` API/profile.
  - Provides ABI-stable type aliases, enum/token constants, function-pointer typedefs (`PFNGL*PROC`), and optional direct prototypes (`gl*`).

- **Important symbols/configuration**
  - Include guard: `__gles2_gl3_h_`.
  - Feature guards: `GL_ES_VERSION_2_0`, `GL_ES_VERSION_3_0`.
  - Prototype toggle: `GL_GLES_PROTOTYPES` (default `1`) controls whether `GL_APICALL ... glFoo(...)` declarations are emitted.
  - Calling-convention macro bridge: `GL_APIENTRYP` defaults to `GL_APIENTRY*`.
  - Generation metadata: date `20250129`; versions considered `2.x | 3.0`.

- **Dependencies**
  - `#include <GLES3/gl3platform.h>` for platform calling-convention/export macros.
  - `#include <KHR/khrplatform.h>` for fixed-width Khronos base types (`khronos_int64_t`, etc.).

- **Integration role**
  - Public-facing contract header used by GLES clients/loaders/drivers in C/C++ compilation.
  - Centralizes numeric GL tokens and signatures expected by dynamic dispatch layers.

- **Risks**
  - Massive macro namespace (`GL_*`) can collide with other GL headers if mixed incorrectly.
  - Behavior depends on `GL_GLES_PROTOTYPES`; mismatched compile units can disagree on prototype visibility.
  - As generated code, manual edits are fragile and likely overwritten by registry regeneration.

- **Study notes**
  - Read in three layers: scalar types -> tokens -> API signatures.
  - For runtime loading paths, prioritize `PFNGL*PROC` blocks; for static linking, focus on `GL_GLES_PROTOTYPES` section.
  - ES 3.0 additions are appended under `#ifndef GL_ES_VERSION_3_0`, making diff against ES2 straightforward.

---

## FILE: `sources/graphics/mesa/include/GLES3/gl31.h`

- **Purpose**
  - Generated Khronos header that includes ES 2.0 + ES 3.0 content and extends to **ES 3.1**.
  - Adds modern pipeline features (compute, program interface queries, SSBO/image access, program pipelines, multisample/vertex binding model).

- **Important symbols/configuration**
  - Include guard: `__gles2_gl31_h_`.
  - Feature guards: `GL_ES_VERSION_2_0`, `GL_ES_VERSION_3_0`, `GL_ES_VERSION_3_1`.
  - ES 3.1 tokens include: `GL_COMPUTE_SHADER`, `GL_SHADER_STORAGE_BUFFER`, `GL_ATOMIC_COUNTER_BUFFER`, barrier bits (`GL_*_BARRIER_BIT`), program pipeline constants.
  - ES 3.1 entry points include: `glDispatchCompute`, `glMemoryBarrier`, `glBindImageTexture`, `glUseProgramStages`, `glProgramUniform*`, `glBindVertexBuffer`, `glVertexAttribFormat`, etc.
  - Generation metadata: date `20191013`; versions considered `2.x | 3.0/3.1`.

- **Dependencies**
  - Same as `gl3.h`: `GLES3/gl3platform.h` and `KHR/khrplatform.h`.
  - Same prototype gating via `GL_GLES_PROTOTYPES`.

- **Integration role**
  - Superset header for targets needing ES 3.1 APIs without separately including multiple GLES version headers.
  - Defines the compile-time API surface for compute-capable GLES stacks.

- **Risks**
  - Header age differs from `gl3.h` (2019 vs 2025 generation), so mixed usage may introduce token/signature drift across translation units.
  - Including multiple GLES headers in inconsistent order can cause confusing feature visibility despite guards.
  - Advanced APIs (compute/images/SSBOs) are declared here but may be unavailable at runtime on some contexts; compile-time presence is not capability proof.

- **Study notes**
  - Treat this as: ES2 base + ES3 uplift + ES3.1 delta.
  - For ES3.1 review, focus on new blocks: compute dispatch, program-resource introspection, program pipeline uniforms, memory barriers, image/SSBO binding, and vertex attribute binding separation.
  - Compare with `gl3.h` to isolate only 3.1 additions when auditing portability.

