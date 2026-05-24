## Chunk Notes: `sources/graphics/vulkan-headers/registry/validusage.json` (`chunk-d2793c86beb2-00049-of-00060`)

### Purpose
This chunk is a **data slice of Vulkan Valid Usage rules** (VUIDs), mostly for device-generated commands.  
It encodes machine-readable validation constraints (`vuid`, `text`, `page`) rather than executable logic.

### Key Symbols / Configuration in This Chunk
- Command blocks present:
  - `vkCmdPreprocessGeneratedCommandsNV`
  - `vkCmdExecuteGeneratedCommandsEXT` (dominant)
- Rule object schema (repeated):
  - `vuid`: stable rule ID (e.g., `VUID-vkCmdExecuteGeneratedCommandsEXT-...`)
  - `text`: normative requirement text (HTML-marked)
  - `page`: spec location (`chapters/device_generated_commands/generatedcommands.html`)
- High-density rule families:
  - Handle validity and common-parent device constraints
  - Feature/extension gating (`deviceGeneratedCommands`, `shaderObject`, robustness, etc.)
  - Descriptor model split: descriptor sets vs descriptor buffers vs descriptor heaps/mappings
  - Dynamic state prerequisites (`vkCmdSet*` must have been called and not invalidated)
  - Attachment/rendering compatibility (render pass + dynamic rendering)
  - Vendor/extension-specific requirements (QCOM, NV, EXT, ARM, ANDROID, VALVE)

### Dependencies and External Coupling
- Depends on Vulkan spec concepts/types:
  - `Vk*` handles/structs, SPIR-V ops, dynamic state model, render pass/dynamic rendering model.
- Depends on many optional features/extensions:
  - NV/EXT device-generated commands ecosystem, descriptor heap/mapping features, advanced sampling/filtering, tile/micromap/tensor paths, etc.
- Text uses HTML entities/tags (`<code>`, `<a>`, `&#8217;`), so consumers need HTML-safe parsing/formatting.

### Integration Role
- Acts as an authoritative rule dataset for generated validation/docs pipelines.
- `vuid` keys are the bridge between runtime validation messages and spec clauses.
- This chunk specifically supplies an extensive rule matrix for `vkCmdExecuteGeneratedCommandsEXT`, including state preconditions and feature-dependent legality.

### Risks / Maintenance Concerns
- Extremely high rule volume and cross-feature combinatorics increase misinterpretation risk.
- Parser fragility risk due to inline HTML and long multiline text blobs.
- Vendor/extension churn can make rules stale if registry updates lag.
- Partial-chunk context: this snippet ends mid-entry, so local consumers must not assume structural completeness at chunk boundaries.

### Study Notes
- Read by **constraint category**, not linearly:
  1. Command buffer/render-pass scope rules
  2. Descriptor binding model rules
  3. Dynamic state “must-set-before-draw” rules
  4. Format/sample/layout compatibility rules
  5. Extension/vendor-specific branches
- Use `vuid` naming to trace intent quickly:
  - `VUID-<command>-<field_or_topic>-<id>`
- For debugging, map validation errors by exact `vuid` back to this JSON + `page` target first, then inspect feature/state enablement chain.
