# Research: sources/desktop/qtbase/src/gui/doc/snippets/rhioffscreen/color.vert

Source group: `group-014316-ec1ce5f29381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/rhioffscreen/color.frag`

**Purpose**
- Fragment shader for the offscreen RHI snippet; applies animated opacity to per-vertex color and outputs premultiplied RGBA.

**Important symbols / config**
- `#version 440`
- `layout(location = 0) in vec3 v_color;`
- `layout(location = 0) out vec4 fragColor;`
- `layout(std140, binding = 0) uniform buf { mat4 mvp; float opacity; };`
- Core logic: `fragColor = vec4(v_color * opacity, opacity);` (premultiplied alpha output).

**Dependencies**
- Depends on vertex shader providing `v_color`.
- Depends on uniform buffer bound at binding `0`, with `opacity` updated each frame from C++.

**Integration role**
- Works with `color.vert` + `main.cpp` pipeline setup (`color.frag.qsb` loaded by `QRhiGraphicsPipeline`).

**Risks / notes**
- Uniform layout relies on `std140`; consistency with CPU-side buffer packing is critical.
- Output assumes premultiplied-alpha blending path (which C++ enables).

**Study notes**
- This is a minimal example of shader-side premultiplication rather than fixed-function-only blending.



### `sources/desktop/qtbase/src/gui/doc/snippets/rhioffscreen/color.vert`

**Purpose**
- Vertex shader for transforming triangle positions with MVP and passing vertex color to fragment stage.

**Important symbols / config**
- `#version 440`
- Inputs:
  - `layout(location = 0) in vec4 position;`
  - `layout(location = 1) in vec3 color;`
- Output: `layout(location = 0) out vec3 v_color;`
- Same UBO definition as fragment shader at `binding = 0`.
- Core logic:
  - `v_color = color;`
  - `gl_Position = mvp * position;`

**Dependencies**
- Expects vertex buffer format matching locations 0/1 from pipeline input layout.
- Expects `mvp` uploaded every frame from C++.

**Integration role**
- Provides transformed geometry and interpolated color for `color.frag`.

**Risks / notes**
- Shader input is `vec4 position` while pipeline attribute is configured as `Float2`; this relies on implicit fill of missing components (typically `z=0`, `w=1`) and may be easy to misread during maintenance.

**Study notes**
- Useful example of keeping UBO declaration identical across stages for shared binding.



### `sources/desktop/qtbase/src/gui/doc/snippets/rhioffscreen/main.cpp`

**Purpose**
- End-to-end Qt RHI offscreen rendering sample: create backend/device, render animated triangle into texture, read back pixels, save `frame0.png`…`frame19.png`.

**Important symbols / configuration**
- Backend init (compile/platform gated):
  - Windows: `QRhi::D3D12`
  - Apple (if Metal enabled): `QRhi::Metal`
  - Vulkan path with `QVulkanInstance`
- Render target:
  - `QRhiTexture::RGBA8`, size `1280x720`
  - Flags: `RenderTarget | UsedAsTransferSource`
- Uniform buffer:
  - `QRhiBuffer::Dynamic`, size `64 + 4` (`mat4` + `float opacity`)
- Pipeline:
  - Loads `color.vert.qsb` / `color.frag.qsb` from working dir
  - Vertex layout stride `5*sizeof(float)` with attributes:
    - loc0: `Float2` position
    - loc1: `Float3` color
  - Blend enabled via `TargetBlend premulAlphaBlend`
- Frame loop (`20` frames):
  - Rotates MVP (`+5 deg/frame`)
  - Animates opacity with bounce in `[0,1]`
  - Draws triangle, readbacks texture, saves PNG
  - Flips image if framebuffer is Y-up.

**Dependencies**
- Qt GUI/RHI stack: `QGuiApplication`, `QRhi`, `QShader`, `QImage`, `QMatrix4x4`.
- Precompiled shader binaries (`.qsb`) must exist and be readable.
- Runtime backend availability (D3D12/Metal/Vulkan).

**Integration role**
- Host-side glue for the two GLSL shaders and the QRhi pipeline; demonstrates resource upload, dynamic UBO updates, offscreen pass, readback, and CPU image export.

**Risks**
- No generic fallback backend branch; unsupported build/runtime config ends in `qFatal`.
- UBO size is tightly packed to `68` bytes; while this sample uses `std140` offsets directly, padding/alignment assumptions can be a portability footgun in more complex blocks.
- Shader file path is relative; running from different CWD can fail shader load.
- Readback each frame can be expensive; fine for sample, not production real-time path.

**Study notes**
- Good reference for minimal QRhi offscreen workflow and per-frame dynamic uniform updates.
- Demonstrates premultiplied-alpha consistency from shader output through PNG creation (`Format_RGBA8888_Premultiplied`).

