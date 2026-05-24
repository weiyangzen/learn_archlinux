### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00050-of-00060`)

**Purpose**
- This chunk is part of Vulkan’s generated valid-usage database: JSON entries keyed by command/struct name, each with `core` rule arrays containing `vuid`, human-readable rule `text`, and spec `page`.
- It encodes machine-consumable validation constraints used by tooling/docs around synchronization, memory binding, dynamic rendering, WSI/surface, and swapchain behavior.

**Important symbols / configuration surfaced in this chunk**
- **Schema pattern:** `<API or struct>` → `core` → list of `{ vuid, text, page }`.
- **High-density command clusters:**
  - `vkCmdExecuteGeneratedCommandsEXT`, `VkGeneratedCommandsInfoEXT`, `vkCmdPreprocessGeneratedCommandsEXT`.
  - Sparse resource APIs: `vkGetPhysicalDeviceSparseImageFormatProperties(2)`, `vkGetImageSparseMemoryRequirements(2)`, `vkQueueBindSparse`, `VkSparse*` bind structs.
  - WSI/surface/display/swapchain APIs: many `vkCreate*Surface*`, surface capability/format/present-mode queries, display plane/mode/property queries, fullscreen-exclusive, timing APIs.
- **Feature/flag gates repeatedly referenced:**  
  `deviceGeneratedCommands`, `dynamicRenderingUnusedAttachments`, explicit preprocess bit (`VK_INDIRECT_COMMANDS_LAYOUT_USAGE_EXPLICIT_PREPROCESS_BIT_EXT`), descriptor-heap/independent-sets shader flags, sparse residency/aliasing, platform-specific surface handles.

**Dependencies and cross-linking behavior**
- Rules cross-reference many Vulkan entities: feature structs, limits/properties, pipeline/shader creation flags, pNext-chain compatibility, queue family constraints, and object parentage (“commonparent” VUIDs).
- Strong coupling between:
  - preprocessing vs execution state identity for generated commands,
  - sparse bind ranges vs memory requirements/alignment/export-import compatibility,
  - surface queries vs instance/device/surface provenance and enabled extensions (e.g., surfaceless query paths).

**Integration role**
- Acts as a canonical rule source for validation layers/spec tooling: given API call context + enabled features/extensions, consumers match VUIDs and produce deterministic diagnostics.
- `page` anchors tie each rule back to specific spec chapters (`generatedcommands.html`, `sparsemem.html`, `wsi.html`), supporting traceable error reporting.

**Risks / sharp edges in this chunk**
- **Complex conditional logic:** many rules depend on multiple booleans (feature enabled, token presence, render-pass mode, handle nullability), easy to mis-evaluate in validators.
- **State equivalence requirements:** generated-command preprocess/execute must match descriptors/push constants/queue family/shader state exactly; high chance of subtle runtime invalidation.
- **Platform fan-out:** large matrix of WSI platform-specific surface structs increases chance of missing edge validation.
- **Chunk boundaries:** this excerpt starts/ends mid-entry, so local analysis may miss neighboring complementary rules.

**Study notes**
- Treat this file as a declarative constraint graph; study by domain:
  1. Device-generated commands (preprocess/execution/token semantics),
  2. Sparse memory binding invariants,
  3. WSI lifecycle (surface create/query/destroy, present capabilities/modes).
- Build per-domain checklists from VUID families (e.g., `1104x`, `1186x`, `0652x`) to validate implementation coverage systematically.

