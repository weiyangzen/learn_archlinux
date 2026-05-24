# Research: sources/graphics/vulkan-validation-layers/layers/core_checks/cc_cmd_buffer.cpp

Source group: `group-022009-6b6ffdf1a208`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/core_checks/cc_cmd_buffer.cpp`

### Purpose
This file implements **stateful command-buffer validation** in `CoreChecks` for many `vkCmd*` and command-buffer lifecycle calls. It enforces implicit/spec rules that require tracked runtime state (recording state, render-pass/video scope, inheritance, active queries/events, protected/unprotected, extension feature interactions), then reports spec-tagged errors (VUIDs).

### Important symbols and configuration
- `CoreChecks::ValidateCmd(...)`: central precheck used by most command validators.
  - Validates command buffer state (`CbState`), queue capability, primary/secondary constraints, render-pass/video scope, suspended render-pass restrictions.
  - Pulls per-command metadata from `GetCommandValidationInfo(...)` (generated tables).
- `ReportInvalidCommandBuffer(...)`: consolidated diagnostic for invalidated/broken bindings.
- Begin/end/reset/free path validators:
  - `PreCallValidateBeginCommandBuffer`, `...EndCommandBuffer`, `...ResetCommandBuffer`, `...FreeCommandBuffers`.
- Secondary execution path:
  - `PreCallValidateCmdExecuteCommands` plus helpers for render-pass inheritance, dynamic rendering compatibility, custom resolve, tile shading, descriptor-heap inheritance, queries/layout/events checks.
- Major feature gates via `enabled_features.*` and device props:
  - `dynamicRendering`, `inheritedViewportScissor2D`, `nestedCommandBuffer*`, `descriptorHeap`, `tileShading`, `customResolve`, `maintenance5`, `shaderObject`, etc.
- Notable helper class:
  - `ViewportScissorInheritanceTracker`: simulates inherited viewport/scissor state across primary + secondaries for `VK_NV_inherited_scissor_viewport`.

### Dependencies
- State tracker objects: `vvl::CommandBuffer`, `RenderPass`, `Framebuffer`, `Buffer`, `Image`, `ImageView`, `QueryPool`, `DeviceMemory`.
- Validation/logging utilities: `LogError`, `LogObjectList`, `Location`, `Field`, VUID strings.
- Generated metadata: `generated/command_validation.h`, `generated/enum_flag_bits.h`.
- Vulkan helpers: enum/string + format utilities; layout and math helpers.
- Extension-specific pNext parsing via `vku::FindStructInPNextChain<...>`.

### Integration role
This is a **core enforcement hub** between stateless parameter checks and tracked execution semantics. It is invoked in many `PreCallValidate*` entry points, so it strongly influences:
- correctness of command recording/execution sequencing,
- render-pass/dynamic-rendering interoperability,
- secondary command buffer compatibility,
- extension behavior validation (QCOM tile shading, EXT custom resolve, NV viewport inheritance, address-based command variants).

### Risks / fragility points
- High rule density and extension combinatorics increase regression risk when new Vulkan features land.
- VUID coupling is brittle; spec updates can invalidate IDs/messages.
- Known false-positive area is called out (`ValidateSecondaryCommandBufferLayout` early-return when `customResolve` enabled; TODO references issue).
- Stateful inheritance logic (viewport/scissor/query/layout/event signaling) is complex and easy to desync from tracker updates.
- Many code paths depend on optional pNext structs and feature bits; missing/incorrect gate checks can create false positives/negatives.

### Study notes
- Start with `ValidateCmd` to understand baseline invariants for all commands.
- Then follow lifecycle validators (`Begin/End/Reset/Free`) to map state transitions.
- For execution semantics, read `PreCallValidateCmdExecuteCommands` and its helper chain in call order.
- Track feature-conditional branches (`enabled_features`) while reading; many behaviors are extension-specific.
- Use VUID clusters as anchors for test mapping (e.g., `0008x/0009x` execute-commands, `0602x` dynamic rendering inheritance, `1061x/1062x` tile shading, `115xx` custom resolve).

