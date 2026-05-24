# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/command_validation.cpp

Source group: `group-022068-7c64942039a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/command_validation.cpp`

- **Purpose**
  - Generated lookup table from `vvl::Func` command IDs to `CommandValidationInfo`.
  - Centralizes per-command precondition metadata (recording state VUIDs, queue capability, render-pass/video scope, suspended-state VUID, and validation-category toggles).

- **Important symbols/configuration**
  - `GetCommandValidationTable()` returns a static `vvl::unordered_map<Func, CommandValidationInfo>`.
  - Each entry encodes:
    - VUID strings (or `kVUIDUndefined`) for specific rule failures.
    - `VkQueueFlags` mask (e.g., graphics/compute/transfer/video/data-graph/optical-flow bits).
    - `CommandScope` for render pass and video coding (`Inside` / `Outside` / `Both`).
    - Category booleans: `state`, `action`, `synchronization`.
  - `GetCommandValidationInfo(vvl::Func command)` does a map lookup and `assert`s key existence.

- **Dependencies**
  - Local: `command_validation.h`, `containers/custom_containers.h`.
  - External symbol: `extern const char* kVUIDUndefined`.
  - Type dependency: `vvl::Func` alias (`using Func = vvl::Func`).

- **Integration role**
  - Acts as data backend for command-level validation dispatch; other validation code can request one canonical metadata record per command instead of hardcoding rules in many places.
  - Includes core commands plus many KHR/EXT/NV/AMD/ARM aliases, so extension and promoted-command behavior stays unified.

- **Risks**
  - `assert` on missing command means incomplete table coverage can crash debug builds.
  - Generated file drift risk: if generator/spec updates are not regenerated, VUIDs or queue/scope rules can go stale.
  - Duplicate/promoted command variants require consistent mapping; mismatches can cause wrong VUID reporting.
  - Heavy static map initialization size may affect startup/debug symbol size (expected tradeoff for generated metadata).

- **Study notes**
  - Best read pattern: pick one command row and parse columns in order to understand the schema.
  - Compare base vs alias entries (e.g., `vkCmd*` vs `vkCmd*KHR/EXT`) to see reuse of the same VUIDs/rules.
  - Track `kVUIDUndefined` usage to identify checks intentionally lacking dedicated VUIDs.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/command_validation.h`

- **Purpose**
  - Declares the shared metadata schema (`CommandValidationInfo`) and query API used by generated/consumer validation code.

- **Important symbols/configuration**
  - `enum class CommandScope { Inside, Outside, Both };`
  - `struct CommandValidationInfo` fields:
    - Recording/buffer-level VUID pointers.
    - Queue capability (`VkQueueFlags`) + queue VUID.
    - Render-pass scope + VUID.
    - Video-coding scope + VUID.
    - Suspended-state VUID.
    - Boolean category toggles: `state`, `action`, `synchronization`.
  - API: `const CommandValidationInfo& GetCommandValidationInfo(vvl::Func command);`

- **Dependencies**
  - Includes `generated/error_location_helper.h` (provides `vvl::Func`; also ties into generated validation/type helpers).
  - Uses Vulkan types like `VkQueueFlags`.

- **Integration role**
  - Defines the contract consumed by command validators and implemented by `command_validation.cpp`.
  - Keeps validation metadata strongly structured instead of stringly-typed ad hoc checks.

- **Risks**
  - Schema changes here require synchronized generator and `.cpp` regeneration.
  - Raw `const char*` VUID fields depend on external lifetime/consistency guarantees.

- **Study notes**
  - Treat this header as the authoritative column definition for every row in the `.cpp` table.
  - When debugging wrong command validation behavior, first verify field interpretation against this struct, then inspect the specific row in the generated map.

