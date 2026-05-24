## CHUNK Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (bytes `9175040-9437184`)

### Purpose
This chunk is a dense `validusage.json` slice defining **normative VUID rules** for mesh draw commands, mainly:
- `vkCmdDrawMeshTasksIndirectCountNV` (large block, near-complete in this chunk)
- start of `vkCmdDrawMeshTasksEXT` (begins at end of chunk)

It encodes machine-consumable validation constraints used by spec tooling and downstream validators.

### Important Symbols / Configuration Patterns
- VUID key pattern: `VUID-<command>-<topic>-<id>`
- Command focus: `vkCmdDrawMeshTasksIndirectCountNV` with extensive state preconditions.
- Frequent state families:
  - Dynamic state requirements (`vkCmdSet*` must be called and not invalidated)
  - Render pass / dynamic rendering compatibility (`vkCmdBeginRendering`, attachment formats/counts/viewMask)
  - Shader object vs pipeline rules (`VK_EXT_shader_object`, stage binding consistency)
  - Feature/extension gates (`VK_EXT_*`, `VK_NV_*`, `VK_KHR_*`, ARM/QCOM-specific features)
  - Buffer/offset/stride bounds and usage flags for indirect/count buffers
  - Descriptor model constraints (descriptor sets vs descriptor buffers vs descriptor heaps mappings)
- Data fields observed per rule object: `vuid`, `text` (HTML-rich), `page` (`chapters/drawing.html`).

### Dependencies
This content depends on:
- Vulkan feature bits, limits, and extension enablement
- Command-buffer lifecycle/state tracking
- Pipeline creation metadata and dynamic state lifetimes
- SPIR-V interface semantics (`OpTypeImage`, `OpImageWrite`, execution modes, etc.)
- Descriptor system variant in use (classic sets, descriptor buffer, heap mapping)
- Attachment/layout compatibility rules in render pass and dynamic rendering paths

### Integration Role
This JSON is an authoritative source for:
- Generating spec pages and cross-links
- Driving/aligning validation logic with exact VUID identifiers
- Test expectation mapping (conformance/negative tests keyed by VUID)

This particular chunk contributes the high-complexity validation surface for mesh draw paths and modern dynamic-state-heavy pipelines.

### Risks
- **Combinatorial complexity**: many conditional VUIDs overlap (feature + extension + dynamic state + render mode), easy to mis-implement or mis-trigger.
- **State tracking burden**: “called and not invalidated” requirements create fragile validator logic if lifetime modeling is incomplete.
- **Vendor/extension fragmentation**: NV/EXT/QCOM/ARM rules intermixed with core behavior increases portability/test-matrix cost.
- **Partial chunk boundary**: chunk ends mid-rule (`... backed by physica`), so this view is incomplete and should not be treated as a full command block.
- **HTML-in-JSON text**: consumers must handle embedded tags/entities safely.

### Study Notes
- Best read by grouping VUIDs into buckets:
  1. command/buffer validity (`offset`, `stride`, `maxDrawCount`, usage flags)
  2. rendering context compatibility (render pass vs dynamic rendering)
  3. dynamic state obligations
  4. shader-object binding invariants
  5. descriptor/address/alignment rules
  6. attachment/sample-count/format consistency
- For implementation or auditing, build a matrix by `(command, feature gate, required prior state command, forbidden combination)` to reduce missed edge cases.
