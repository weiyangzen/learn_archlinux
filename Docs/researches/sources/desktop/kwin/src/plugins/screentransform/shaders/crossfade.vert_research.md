# Research: sources/desktop/kwin/src/plugins/screentransform/shaders/crossfade.vert

Source group: `group-011381-3681e7b5019d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/screentransform/shaders/crossfade.frag`

### Purpose
Fragment shader for a screen-transform crossfade pass: blends two full-screen textures (`previous` frame/state and `current` frame/state) by a runtime blend factor.

### Important Symbols / Configuration
- `uniform sampler2D previousTexture`  
  Source texture for the outgoing frame.
- `uniform sampler2D currentTexture`  
  Source texture for the incoming frame.
- `uniform float blendFactor`  
  Interpolation weight used by `mix(previous, current, blendFactor)`.
- `in vec2 texcoord0`  
  Interpolated UV from vertex shader.
- `out vec4 fragColor`  
  Final blended pixel output.
- GLSL version: `#version 140` (OpenGL 3.1-era shader model).

### Dependencies
- Requires matching vertex shader output `texcoord0`.
- Requires host code to bind two valid 2D textures and set `blendFactor`.
- Uses GLSL built-ins `texture()` and `mix()`.

### Integration Role
This is the pixel stage of a transition effect in KWin’s `screentransform` plugin. It likely runs on a fullscreen quad to produce temporal interpolation during orientation/transform animation.

### Risks / Edge Cases
- No clamping of `blendFactor`; behavior outside `[0,1]` becomes extrapolation.
- Assumes textures are compatible in size/format and UV mapping.
- Color-space correctness depends on upstream texture formats/state (shader performs straight linear arithmetic only).

### Study Notes
- Core logic is intentionally minimal: sample both textures, then interpolate.
- Good reference for adding other transition effects (replace `mix` with custom blend math while keeping same I/O contract).

---

## `sources/desktop/kwin/src/plugins/screentransform/shaders/crossfade.vert`

### Purpose
Vertex shader for crossfade pass: transforms quad vertices to clip space and forwards texture coordinates to fragment stage.

### Important Symbols / Configuration
- `uniform mat4 modelViewProjectionMatrix`  
  Combined transform for mapping 2D quad positions into clip space.
- `in vec2 position`  
  Vertex position attribute.
- `in vec2 texcoord`  
  Vertex UV attribute.
- `out vec2 texcoord0`  
  UV passed to fragment shader.
- GLSL version: `#version 140`.

### Dependencies
- Host pipeline must provide `position` and `texcoord` attributes.
- Must be paired with fragment shader expecting `texcoord0`.
- Depends on correct `modelViewProjectionMatrix` setup by renderer.

### Integration Role
Acts as the geometry stage for a screen-space compositing pass (likely fullscreen rectangle) in the screen transform transition path.

### Risks / Edge Cases
- Incorrect matrix or attribute binding will break sampling alignment or place geometry off-screen.
- Assumes 2D input positions (`z=0`, `w=1`) is sufficient for this pass.

### Study Notes
- Very standard pass-through/post-process vertex shader pattern.
- Integration correctness is mostly in host-side GL state and attribute/uniform binding, not shader complexity.

