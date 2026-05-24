# Research: sources/virtualization-containers/qemu/ui/shader/texture-blit-flip.vert

Source group: `group-037012-63ed7c5652e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/ui/shader/meson.build`

- **Purpose:** Defines build-time generation of C header artifacts from GLSL shader sources for QEMU UI shader usage.
- **Important symbols/configuration:**  
  - `shaders`: list of `(basename, stage)` pairs: `texture-blit.frag`, `texture-blit.vert`, `texture-blit-flip.vert`.  
  - `custom_target(output, ...)` creates `*-*.h` outputs (e.g., `texture-blit-frag.h`).  
  - `capture: true` means command stdout becomes file content.  
  - `build_by_default: false` avoids generating these headers unless depended on.  
  - `command: [shaderinclude, '@INPUT0@']` implies an external tool transforms GLSL into includable text.
- **Dependencies:** Meson, a pre-defined `shaderinclude` executable/script, and prior `genh` aggregation variable from parent build logic.
- **Integration role:** Bridges runtime shader files into compile-time embeddable headers consumed by UI rendering code.
- **Risks:** If no explicit dependency pulls targets in, headers may not regenerate; shaderinclude output format consistency is critical; adding new shaders requires updating this list manually.
- **Study notes:** Track where `genh` is finally consumed to confirm generation path and rebuild triggers.

### `sources/virtualization-containers/qemu/ui/shader/texture-blit-flip.vert`

- **Purpose:** Vertex shader variant for full-screen blit with texture coordinate mapping that does **not** invert Y.
- **Important symbols/configuration:**  
  - `#version 300 es` targets GLES 3.0 shader language.  
  - Input: `in_position` (clip-space quad positions).  
  - Output: `ex_tex_coord = vec2(1.0 + x, 1.0 + y) * 0.5` maps `[-1,1]` to `[0,1]` on both axes.
- **Dependencies:** Must link with a compatible fragment shader expecting `ex_tex_coord`; requires GLES 3-capable context.
- **Integration role:** Likely selected when source image orientation requires vertical flip behavior opposite of the default blit vertex shader.
- **Risks:** Coordinate convention mismatch can cause upside-down rendering if wrong variant is bound.
- **Study notes:** Compare call sites that choose `texture-blit.vert` vs `texture-blit-flip.vert` to understand orientation policy.

### `sources/virtualization-containers/qemu/ui/shader/texture-blit.frag`

- **Purpose:** Minimal fragment shader that samples a 2D texture and outputs the sampled color.
- **Important symbols/configuration:**  
  - `uniform sampler2D image` is the texture binding point.  
  - Input varying: `ex_tex_coord`.  
  - Output: `out_frag_color = texture(image, ex_tex_coord)`.
- **Dependencies:** Requires matching vertex shader output name/type (`ex_tex_coord`), valid texture state, and GLES 3.0.
- **Integration role:** Shared fragment stage for blit pipelines; orientation handling is delegated to vertex shader coordinate generation.
- **Risks:** No color-space conversion, clamping, or alpha handling logic here; correctness depends entirely on upstream texture format/state.
- **Study notes:** Check pipeline setup for sampler uniform binding and texture filtering/wrap modes.

### `sources/virtualization-containers/qemu/ui/shader/texture-blit.vert`

- **Purpose:** Default vertex shader for full-screen texture blit with Y inversion in texture coordinates.
- **Important symbols/configuration:**  
  - `#version 300 es`.  
  - `gl_Position = vec4(in_position, 0.0, 1.0)` passes clip-space quad directly.  
  - `ex_tex_coord = vec2(1.0 + x, 1.0 - y) * 0.5` flips Y while mapping to `[0,1]`.
- **Dependencies:** Same interface dependency with fragment shader (`ex_tex_coord`) and GLES 3.0 runtime.
- **Integration role:** Baseline blit path for coordinate systems where framebuffer/texture vertical origin differs.
- **Risks:** Wrong choice between this and `texture-blit-flip.vert` yields vertically mirrored output; implicit reliance on standardized clip-space quad input range.
- **Study notes:** The only logic difference from `texture-blit-flip.vert` is Y term sign; this pair encodes orientation handling strategy with minimal shader branching.

