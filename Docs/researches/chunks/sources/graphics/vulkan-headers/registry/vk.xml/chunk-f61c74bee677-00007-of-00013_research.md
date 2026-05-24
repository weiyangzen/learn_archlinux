## CHUNK: `sources/graphics/vulkan-headers/registry/vk.xml` (`chunk-f61c74bee677-00007-of-00013`)

### Purpose
This chunk is a dense segment of Vulkan registry `<command>` entries. It defines API call signatures plus machine-readable metadata used for codegen, validation, docs, and feature/extension wiring across core Vulkan, `KHR`, `EXT`, `NV`, and platform-specific paths.

### Important symbols/configuration
- Core command schema fields in heavy use:
  - `export`, `api`, `alias`
  - `queues`, `renderpass`, `videocoding`, `cmdbufferlevel`, `tasks`, `conditionalrendering`
  - `successcodes`, `errorcodes`
  - param-level `optional`, `len`, `externsync`, `objecttype`, `noautovalidity`
- Major command families present:
  - Query/timestamp/renderpass/secondary-cmd ops (`vkCmdBeginQuery`, `vkCmdWriteTimestamp`, `vkCmdBeginRenderPass*`)
  - WSI surfaces/swapchains (Android/Wayland/Win32/Xlib/Xcb/DirectFB/Fuchsia/QNX/iOS/macOS/Metal/headless)
  - External memory/semaphore/fence handle import/export (Win32/FD/Zircon/SciSync/SciBuf)
  - Debug/reporting (`DebugReport*`, `DebugMarker*`, `DebugUtils*`, checkpoint APIs)
  - Sync2 and submit2 (`vkCmdPipelineBarrier2`, `vkQueueSubmit2`, `vkCmdWaitEvents2`, etc.)
  - Ray tracing / acceleration structures / micromaps (KHR/NV/EXT variants)
  - Video session and coding (`vkCreateVideoSessionKHR`, `vkCmdDecodeVideoKHR`, `vkCmdEncodeVideoKHR`)
  - Dynamic state expansion (`vkCmdSet*` large EXT/KHR set)
  - Descriptor/template/buffer descriptor model (`vkCmdPushDescriptorSet*`, `vkCmdBindDescriptorBuffersEXT`)
- Alias/promotion pattern is frequent (`fooKHR`/`fooEXT` aliases to core `foo`), critical for loaders/generators.

### Dependencies
- Strong dependency on type/enumerant definitions elsewhere in `vk.xml` (`Vk*` structs/flags/enums).
- Platform ABI dependencies via native types (`HANDLE`, `Display`, `xcb_connection_t`, `wl_display`, `AHardwareBuffer`, etc.).
- Extension dependency graph implied by suffixes (`KHR/EXT/NV/...`) and command availability metadata (`export`, `api`).

### Integration role
This section is a primary input for:
- Vulkan header/prototype generation
- Loader dispatch table generation
- Validation rule generation (sync/queue/renderpass/domain constraints)
- Extension promotion/alias compatibility handling

### Risks
- Chunk is not standalone XML (starts mid-token), so parsing must be context-aware across chunk boundaries.
- Misinterpreting `alias` and `api` split (especially Vulkan SC variants) can create duplicate/incorrect prototypes.
- Ignoring metadata like `externsync`, `len`, `optional`, `queues`, or `renderpass` risks invalid validation/autogen behavior.
- Platform commands require strict conditional compilation; missing guards breaks cross-platform builds.

### Study notes
- Read commands by capability domain (WSI, sync2, RT, video, dynamic state) rather than linearly.
- Track promotion chains (`KHR/EXT` aliasing to core) as a separate mapping artifact.
- Treat command attributes as semantic constraints, not decoration; they are key to tooling correctness.
- For research continuity, cross-check adjacent chunks for opening/closing tags and any extension/feature blocks that bind these commands.
