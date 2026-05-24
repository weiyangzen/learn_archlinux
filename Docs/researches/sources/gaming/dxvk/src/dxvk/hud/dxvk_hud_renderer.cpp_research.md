# Research: sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_renderer.cpp

Source group: `group-017819-ae76cbc065d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud.cpp`
- **Purpose**: Concrete HUD coordinator. It builds enabled HUD items, updates them each frame, and runs render orchestration.
- **Important symbols/configuration**:
  - `Hud::Hud(...)`: reads `scale`/`opacity` from `HudItemSet` options and clamps to `[0.25,4.0]` / `[0.1,1.0]`.
  - `addItem<...>("name", -1, ...)`: registers known item types by string key (`fps`, `frametimes`, `memory`, etc.).
  - `render(...)`: strict sequence: `beginFrame` -> item render -> `flushDraws` -> `endFrame`.
- **Dependencies**: `DxvkDevice`, `HudRenderer`, `HudItemSet`, item classes from `dxvk_hud_item.h`.
- **Integration role**: Entry point used by presentation/backend code; bridges device stats/items to actual draw submission.
- **Risks**:
  - `createHud` always returns a HUD object; “enabled/disabled” behavior is effectively handled by empty `HudItemSet`, not object creation.
  - Constructor hardcodes default item registration order.
- **Study notes**: Start here for control flow; then inspect `HudItemSet` parse/enable logic and renderer batching.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud.h`
- **Purpose**: Public HUD interface and ownership model.
- **Important symbols/configuration**:
  - `update()`, `render(...)`, `empty()`.
  - Templated `addItem(name, at, args...)` forwards to `HudItemSet::add`.
  - Members: `m_device`, `m_renderer`, `m_hudItems`, `m_options`.
- **Dependencies**: `dxvk_device.h`, `dxvk_hud_item.h`, `dxvk_hud_renderer.h`.
- **Integration role**: Defines the stable API consumed by swapchain/presenter code.
- **Risks**: Template insertion index `at` behavior is delegated and only lightly constrained.
- **Study notes**: Use as the map of object boundaries; implementation details are in `.cpp` and `HudItemSet`.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_font.h`
- **Purpose**: Static font atlas schema for HUD text rendering.
- **Important symbols/configuration**:
  - `HudGlyph`: per-codepoint atlas rect + origin metrics.
  - `HudFont`: atlas metadata (`size`, `advance`, dimensions, glyph/texture pointers).
  - `extern const HudFont g_hudFont`.
- **Dependencies**: None beyond `<cstdint>`.
- **Integration role**: Data contract consumed by `HudRenderer::uploadFontResources`.
- **Risks**: Assumes glyph lookup indexability and valid atlas payload from generated font source.
- **Study notes**: Pair with renderer upload code to understand GPU-side text metadata layout.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_item.cpp`
- **Purpose**: Core implementation of HUD item parsing, updating, and rendering (stats text + GPU visualizations).
- **Important symbols/configuration**:
  - `HudItemSet` constructor parses `DXVK_HUD` (or device config fallback), supports `key=value` options and enabled-item tokens.
  - Special enable flags: `"full"` enables all registered items; `"1"` aliases to `devinfo` + `fps`.
  - Common update cadence is `500,000us` for many items.
  - `HudFrameTimeItem`: GPU timestamp query + compute shader (`hud_frame_time_eval`) + graph pipeline (`hud_graph_*`), circular history (`NumDataPoints=420`), aligned packed buffer layout.
  - `HudMemoryDetailsItem`: chunk visualization with two pipelines (`background` and `visualize`) and per-chunk page-mask data.
  - `HudLatencyItem`: thread-safe accumulation via spinlock; hides itself after repeated invalid updates.
- **Dependencies**:
  - Built-in shader blobs (`hud_*` includes), `version.h`, device counters (`DxvkStatCounter`), query/buffer/image abstractions.
- **Integration role**: Implements all item names that `Hud` registers; provides both lightweight text stats and heavier GPU-assisted overlays.
- **Risks**:
  - HUD config parsing does not trim whitespace; malformed tokens silently degrade behavior.
  - Several items compute percentages/divisions from sampled counters; correctness depends on monotonic counter semantics.
  - Per-frame host-visible buffer writes and extra pipelines can add overhead on low-end systems.
  - Layout uses fixed pixel offsets (including negative coordinates), which can be brittle across resolutions/scales.
- **Study notes**:
  - Read `HudItemSet` first (enable/option semantics), then `HudFrameTimeItem` and `HudMemoryDetailsItem` for advanced rendering path.
  - Track how `ctx->track(...)` is used to keep transient resources alive.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_item.h`
- **Purpose**: Type declarations for all HUD items and shared item-set infrastructure.
- **Important symbols/configuration**:
  - Base `HudItem` virtual interface: `update(time)` + pure `render(...)`.
  - `HudItemSet`: enable set, option map, item vector; templated `add` and `getOption`.
  - Declares all concrete item classes and their persistent state (previous counters, timestamps, strings, pipelines, buffers).
- **Dependencies**: time utilities, GPU query abstractions, HUD renderer types.
- **Integration role**: Central contract between HUD coordinator (`Hud`) and item implementations.
- **Risks**:
  - Heavy stateful classes in one header increase coupling and rebuild surface.
  - Correctness depends on update/render being called in expected cadence/threading model.
- **Study notes**: Best reference for “what each item tracks” before diving into implementation logic.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_renderer.cpp`
- **Purpose**: Low-level HUD text renderer and pipeline/resource manager.
- **Important symbols/configuration**:
  - `beginFrame`: initializes font resources lazily, sets push constants (`surfaceSize`, `opacity`, `scale`, `sampler`) and viewport/scissor.
  - `drawText`: records draw metadata and appends raw UTF-8 bytes.
  - `flushDraws`: builds/updates packed host-visible text buffer, emits indirect draw args, then `drawTextIndirect`.
  - `drawTextIndirect`: binds 4 descriptors (font metadata SSBO, draw-info SSBO, text texel buffer, sampled font image) and issues `cmdDrawIndirect`.
  - Pipeline cache keyed by `HudPipelineKey` (`format`, `colorSpace`) with specialization constants (`dstSpace`, `dstIsSrgb`).
  - Font upload path copies both glyph metadata and texture atlas, with explicit Vulkan barriers/layout transitions.
- **Dependencies**: built-in text shaders (`hud_text_vert/frag`), `g_hudFont`, DXVK buffer/image/sampler/pipeline helpers.
- **Integration role**: Shared rendering backend used by all items; also used directly for indirect text draws in frame-time item.
- **Risks**:
  - Buffer churn/growth if draw volume spikes; relies on `assignStorage`/tracking for safe reuse.
  - String length stored as `uint16_t` per draw (`HudTextDrawInfo`), so very long single strings would truncate length capacity.
  - Correct output depends on accurate format/colorspace specialization per swapchain image.
- **Study notes**: Focus on buffer packing/alignment and descriptor binding order; that pattern repeats in other HUD GPU paths.

### FILE: `sources/gaming/dxvk/src/dxvk/hud/dxvk_hud_renderer.h`
- **Purpose**: Renderer-facing data model and API for HUD text/pipeline operations.
- **Important symbols/configuration**:
  - Data structs: `HudOptions`, `HudPos`, `HudTextDrawInfo`, `HudPushConstants`, `HudPipelineKey`, `HudSpecConstants`.
  - `HudPipelineKey::hash/eq` enables per-target pipeline cache.
  - Public renderer API: frame begin/end, `drawText`, `drawTextIndirect`, `flushDraws`, specialization helpers.
- **Dependencies**: `dxvk_device.h`, `dxvk_hud_font.h`.
- **Integration role**: Contract used by HUD items and `Hud` coordinator to enqueue and flush drawing.
- **Risks**: API assumes caller sequencing (`beginFrame` -> draw calls -> `flushDraws`/`endFrame`); misuse can break HUD rendering.
- **Study notes**: Treat this as the canonical schema for push constants, draw payload layout, and pipeline keying.

