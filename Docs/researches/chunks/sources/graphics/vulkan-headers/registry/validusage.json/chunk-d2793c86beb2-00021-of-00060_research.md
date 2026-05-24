### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00021-of-00060`)

**Purpose**
- This chunk is a slice of Vulkan’s valid-usage registry: machine-readable validation rules (`vuid` + human text + spec page) for draw commands.
- It captures the tail of `vkCmdDrawMultiEXT` rules and a large leading portion of `vkCmdDrawMultiIndexedEXT` `"core"` rules.

**Important symbols / configuration in this chunk**
- JSON shape: command key → `"core"` array → objects with:
  - `vuid` (stable validation identifier, e.g. `VUID-vkCmdDrawMultiIndexedEXT-...`)
  - `text` (normative “must” rule, HTML-linked)
  - `page` (here mostly `chapters/drawing.html`)
- Key command blocks present:
  - `vkCmdDrawMultiEXT` (ending segment)
  - `vkCmdDrawMultiIndexedEXT` (beginning/major segment)
- Rule themes heavily represented:
  - Dynamic state preconditions and “must have been called and not invalidated”
  - Shader object vs graphics pipeline binding requirements
  - Render pass / dynamic rendering compatibility
  - Attachment/sample count/format/layout matching
  - Descriptor set/buffer/heap mapping constraints (many `VK_DESCRIPTOR_MAPPING_SOURCE_*`)
  - Robustness and out-of-bounds access constraints
  - Feature/extension gates (`multiDraw`, `dynamicRenderingUnusedAttachments`, `VK_EXT_sample_locations`, `VK_NV_*`, `VK_QCOM_*`, etc.)

**Dependencies**
- Depends on Vulkan spec vocabulary and entities: commands, features, limits, extensions, structs, SPIR-V operations.
- `text` embeds HTML anchors; consumers must handle HTML entities/tags in JSON strings.

**Integration role**
- Acts as canonical rule data for this registry snapshot: links VUIDs to exact normative text.
- Supports downstream spec/validation tooling by providing stable IDs and command-scoped constraints.

**Risks / gotchas**
- High combinatorial complexity: many rules hinge on multiple feature bits + dynamic state history.
- Easy to mis-handle in tooling if:
  - HTML in `text` is treated as plain unescaped text only
  - rule ordering / invalidation semantics are ignored
  - shader-object and pipeline paths are conflated
- Chunk is partial; complete interpretation requires adjacent chunks for full command coverage.

**Study notes**
- Best reviewed by grouping rules into buckets:
  1. Dynamic-state lifecycle requirements  
  2. Attachment/rendering compatibility  
  3. Descriptor/model-specific constraints (descriptor heap mappings, QCOM image-processing ops)  
  4. Feature/extension-gated exceptions
- Track by VUID ranges (e.g., `11xxx/13xxx` clusters often indicate newer descriptor-heap and advanced feature rules).
