# Research: sources/desktop/qtbase/tests/manual/rhi/shared/imgui/buildshaders.bat

Source group: `group-017306-204bee0a0c5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/buildshaders.bat`
- **Purpose**: Windows helper script to compile ImGui GLSL shaders into Qt shader pack (`.qsb`) binaries.
- **Important config/symbols**:
  - Invokes `qsb` for both `imgui.vert` and `imgui.frag`.
  - Targets multiple backends in one pass: `--glsl "100 es,120,150" --hlsl 50 --msl 12 -c`.
- **Dependencies**: Qt Shader Baker tool (`qsb`) and source shader files in same directory.
- **Integration role**: Produces artifacts later embedded by CMake resources and loaded at runtime via `:/imgui.vert.qsb` / `:/imgui.frag.qsb`.
- **Risks**: Stale `.qsb` if shaders change but script not re-run; backend profile mismatch can break specific graphics APIs.
- **Study notes**: Treat as build-time utility, not runtime logic.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui.cmakeinc`
- **Purpose**: CMake include fragment wiring ImGui sources and shader/font resources into a target.
- **Important config/symbols**:
  - `imgui_sources` includes upstream ImGui `.cpp` plus Qt bridge (`qrhiimgui.cpp/.h`).
  - `target_include_directories` adds `${imgui_base}` and `${imgui_base}/imgui`.
  - `qt6_add_resources` embeds `.qsb` shaders + `RobotoMono-Medium.ttf` into Qt resource system (`/` prefix).
- **Dependencies**: CMake target vars (`imgui_target`, `imgui_base`), Qt 6 resource tooling.
- **Integration role**: Central assembly point for source compile + runtime resource packaging.
- **Risks**: Missing/incorrect `${imgui_base}` or ungenerated `.qsb` causes runtime shader load failure.
- **Study notes**: Resource paths here must match `getShader(":/...")` and font loading usage.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui.frag`
- **Purpose**: Fragment shader for ImGui draw output with opacity/HDR/SDR handling and premultiplied-alpha output.
- **Important config/symbols**:
  - Inputs: `v_texcoord`, `v_color`; sampled `sampler2D tex`.
  - UBO (`binding=0`): `mvp`, `opacity`, `hdrWhiteLevelMult`.
  - `linearToSRGB()` approximation used when not in HDR path.
  - Final `c.rgb *= c.a` enforces premultiplied alpha.
- **Dependencies**: Vertex shader varying layout compatibility; UBO layout/offsets written by CPU code.
- **Integration role**: Pixel pipeline stage consumed by `QRhiGraphicsPipeline` in `qrhiimgui.cpp`.
- **Risks**: UBO packing mismatch would corrupt opacity/HDR behavior; color-space assumptions can differ across platforms.
- **Study notes**: Premultiplied blending config in C++ is intentionally aligned to this shader output.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui.frag.qsb`
- **Purpose**: Serialized Qt shader-baked binary for fragment stage.
- **Important config/symbols**: Binary artifact; not human-readable source of truth.
- **Dependencies**: Generated from `imgui.frag` by `qsb`.
- **Integration role**: Runtime-loaded via Qt resource system into `QShader::fromSerialized`.
- **Risks**: Manual edits are invalid; can become stale relative to `.frag`.
- **Study notes**: Regenerate from source shader instead of diffing this file.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui.vert`
- **Purpose**: Vertex shader transforming ImGui 2D vertices with MVP and forwarding UV/color.
- **Important config/symbols**:
  - Inputs: `position` (vec4), `texcoord`, `color`.
  - Outputs: `v_texcoord`, `v_color`.
  - UBO includes `mvp`, `opacity`, `sdrMult` (last two mostly used by fragment stage contract).
  - Position uses `mvp * vec4(position.xy, 0.0, 1.0)`.
- **Dependencies**: Vertex buffer layout set in pipeline (`Float2`, `Float2`, `UNormByte4`) must match ImDrawVert packing.
- **Integration role**: Geometry stage for all ImGui draw lists.
- **Risks**: Attribute/stride mismatch would produce corrupted geometry/colors.
- **Study notes**: UBO block shape must stay compatible with fragment shader and CPU buffer updates.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/imgui.vert.qsb`
- **Purpose**: Serialized Qt shader-baked binary for vertex stage.
- **Important config/symbols**: Generated binary, opaque.
- **Dependencies**: Produced from `imgui.vert` by `qsb`.
- **Integration role**: Loaded at runtime as vertex shader in `QRhiGraphicsPipeline`.
- **Risks**: Staleness vs source shader; non-portable to manual editing.
- **Study notes**: Rebuild with `buildshaders.bat` (or equivalent `qsb` invocation) after source changes.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/qrhiimgui.cpp`
- **Purpose**: Full Qt RHI backend bridge for Dear ImGui: resource lifecycle, frame data upload, draw submission, and Qt event-to-ImGui input mapping.
- **Important symbols/configuration**:
  - `QRhiImguiRenderer::prepare/render/releaseResources` manage GPU buffers, textures, SRBs, pipeline.
  - Shader loading through `getShader(":/imgui.vert.qsb")` / `:/imgui.frag.qsb`.
  - UBO writes at offsets `0` (mat4), `64` (opacity), `68` (HDR multiplier).
  - Pipeline: premultiplied-alpha blend (`One`, `OneMinusSrcAlpha`), depth test `LessOrEqual`, no depth write, scissor enabled.
  - `registerCustomTexture` maps external texture IDs (`void*`) to SRB entries.
  - `QRhiImgui::nextFrame` converts ImGui draw lists into contiguous CPU-side vertex/index/draw command buffers.
  - `processEvent` maps Qt mouse/keyboard/wheel/text input into ImGui IO events.
- **Dependencies**: Qt RHI (`QRhi*` types), Qt event system, Qt clipboard, Dear ImGui API/types and memory/layout assumptions.
- **Integration role**: Core adapter used by manual RHI tests to render ImGui through Qt’s backend-agnostic rendering interface.
- **Risks**:
  - Key mapping bug likely: `Qt::Key_7` maps to `ImGuiKey_8` (appears unintended).
  - Resource creation failures mostly early-return silently (except shader warning), can make failures harder to diagnose.
  - Lifetime assumptions on external textures (`NoCustomTextureOwnership`) require caller discipline.
  - Reallocating dynamic buffers as draw size grows may cause transient perf spikes.
- **Study notes**:
  - Static asserts enforce `ImDrawVert`/`ImDrawIdx` ABI expectations.
  - Scissor Y conversion accounts for differing origin conventions (`viewportHeight - sy2`).
  - Font atlas updates are pipelined through `StaticRenderData` handoff in `syncRenderer()`.

### `sources/desktop/qtbase/tests/manual/rhi/shared/imgui/qrhiimgui.h`
- **Purpose**: Public interface and data contracts for the Qt-ImGui bridge renderer and frame producer.
- **Important symbols/configuration**:
  - `QRhiImguiRenderer`:
    - `CmdListBuffer`, `DrawCmd`, `StaticRenderData`, `FrameRenderData`.
    - `prepare()`, `render()`, `releaseResources()`, `registerCustomTexture()`.
    - `CustomTextureOwnership` enum controls texture deletion responsibility.
  - `QRhiImgui`:
    - `nextFrame()`, `syncRenderer()`, `processEvent()`.
    - Font atlas rebuild APIs.
- **Dependencies**: `rhi/qrhi.h`, Qt containers/math/image/event types, `std::function`.
- **Integration role**: Defines producer-consumer split: `QRhiImgui` builds frame data; `QRhiImguiRenderer` consumes it for GPU submission.
- **Risks**:
  - `void*` texture IDs are flexible but type-unsafe.
  - Shared state transfer (`sf`, `f`) requires correct call ordering (`nextFrame` -> `syncRenderer` -> `prepare/render`).
- **Study notes**: Header cleanly exposes architecture boundaries; most behavior complexity lives in `.cpp`.

