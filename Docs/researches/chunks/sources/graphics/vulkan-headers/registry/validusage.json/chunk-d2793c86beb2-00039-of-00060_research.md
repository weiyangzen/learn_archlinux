### `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00039-of-00060`)

**Purpose (from this chunk)**
- This segment is a validity-rule database for Vulkan drawing commands, mainly `vkCmdDrawMeshTasksIndirectEXT`, `VkDrawMeshTasksIndirectCommandEXT`, and start of `vkCmdDrawMeshTasksIndirectCount2EXT`.
- Each entry maps a `vuid` to human-readable rule text and a spec page (`chapters/drawing.html`).

**Important symbols/configuration**
- Repeated record shape: `{ "vuid", "text", "page" }` under command/struct keys and `"core"` arrays.
- High-density rule families in this chunk:
  - Mesh/task shader execution constraints (`TaskEXT`, `MeshEXT`, shader stage binding compatibility).
  - Dynamic state preconditions (`vkCmdSet*` calls required before draw, invalidation rules).
  - Descriptor/descriptor-heap mapping constraints (`VK_DESCRIPTOR_MAPPING_SOURCE_*`, alignment and address validity).
  - Dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats/sample counts, custom resolve, external format downsample).
  - Attachment feedback-loop, read/write hazards, and render-pass layout compatibility.
  - Query incompatibilities (transform feedback, primitives generated, mesh shader query conflicts).
  - Indirect draw buffer requirements (`INDIRECT_BUFFER` usage, offset/stride bounds, drawCount limits).

**Dependencies and references**
- Depends heavily on Vulkan enum/feature namespaces (`VK_*` flags, feature bits, limits, extensions).
- Cross-links to spec anchors (`#features-*`, `#Vk*`, `#vkCmd*`) embedded in HTML text.
- Tied to chapter-local context via `page: "chapters/drawing.html"`.

**Integration role**
- Acts as machine-readable source-of-truth for VUID-driven validation/reporting paths around mesh-indirect draw commands.
- Provides deterministic linkage from runtime validation condition -> stable VUID -> spec location.

**Risks / maintenance concerns**
- Very large, repetitive rule surface: easy to miss subtle condition differences (especially dynamic-state + feature-gated variants).
- HTML-embedded text/anchors in JSON can be brittle for downstream parsers if consumers expect plain text.
- Similar VUID blocks for pipeline vs shader-object paths increase chance of drift during spec updates.
- Partial chunk starts mid-entry and ends mid-entry, so local-only parsing would fail without surrounding context.

**Study notes**
- Best read by grouping rules into buckets: descriptor model, dynamic state, rendering mode, shader-stage topology, and indirect buffer bounds.
- Track paired “pipeline-bound” vs “shader object bound” variants; many rules appear in both forms with slightly different triggers.
- For command understanding, focus first on:
  - `vkCmdDrawMeshTasksIndirectEXT` command-level invariants.
  - `VkDrawMeshTasksIndirectCommandEXT` workgroup limit rules.
  - `vkCmdDrawMeshTasksIndirectCount2EXT` sampler/format-feature validity onset in this chunk.
