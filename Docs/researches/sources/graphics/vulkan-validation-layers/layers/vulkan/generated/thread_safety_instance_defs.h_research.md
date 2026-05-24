# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/thread_safety_instance_defs.h

Source group: `group-022080-c3ca11f4b7cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/vulkan-validation-layers/layers/vulkan/generated/sync_validation_types.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/sync_validation_types.cpp)
- **Purpose:** Generated data tables for sync validation: canonical mapping between `(pipeline stage, access)` pairs and internal `SyncAccessFlags`/indices.
- **Important symbols/config:** `GetSyncAccessInfos()` (170 `SyncAccessInfo` entries), `syncAccessMaskByStageBit()`, `syncAccessMaskByAccessBit()`, `syncDirectStageToAccessMask()`, `syncAllCommandStagesByQueueFlags()`, `syncLogicallyEarlierStages()`, `syncLogicallyLaterStages()`.
- **Dependencies:** Includes generated header; uses Vulkan stage/access enums, `SyncAccessFlags`, and `vvl::unordered_map`.
- **Integration role:** Central lookup backend for hazard detection, access expansion, queue-stage legality, and stage ordering logic in sync validation.
- **Risks:** Any generator/spec drift can desynchronize tables and produce false positives/negatives; extension-specific bits (QCOM/HUAWEI/ARM/NV/KHR/EXT) increase coverage complexity; fake syncval stage entries must stay isolated from real Vulkan bits.
- **Study notes:** Read as data model, not algorithmic code. Verify consistency across the three mapping layers (index table, stage/access masks, direct Vulkan masks), especially special cases like present/acquire, image layout transition, and queue-family ownership transfer.

### [sources/graphics/vulkan-validation-layers/layers/vulkan/generated/sync_validation_types.h](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/sync_validation_types.h)
- **Purpose:** Generated type/constant surface for sync validation tables and masks used across the layer.
- **Important symbols/config:** `SyncAccessIndex` enum (`0..169`), per-index `SYNC_*_BIT` constants, `SyncAccessInfo` struct, `syncAccessReadMask`, `syncAccessWriteMask`, expand helpers (`kShaderReadExpandBits`, `kShaderWriteExpandBits`, `kAllTransferExpandBits`), fake stage `VK_PIPELINE_STAGE_2_PRESENT_ENGINE_BIT_SYNCVAL`.
- **Dependencies:** `<vulkan/vulkan.h>`, `containers/custom_containers.h`, `sync/sync_access_flags.h`.
- **Integration role:** Contract header shared by sync validation logic and generated `.cpp`; defines stable symbolic IDs and mask semantics.
- **Risks:** Bit-index growth depends on `SyncAccessFlags` capacity; any mismatch between enum ordering and generated maps breaks correctness; generated file warning means manual edits will be overwritten.
- **Study notes:** Treat enum order as ABI-like internal contract. The comments about map ordering (`std::map` vs unordered) are significant for deterministic bit-order behavior.

### [sources/graphics/vulkan-validation-layers/layers/vulkan/generated/thread_safety_instance_defs.h](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/thread_safety_instance_defs.h)
- **Purpose:** Generated thread-safety layer declarations for instance-level object tracking and API call recording hooks.
- **Important symbols/config:** `Counter<...> c_*` objects, `WRAPPER(...)` macro invocations, `InitCounters()`, and large set of `PreCallRecord*` / `PostCallRecord*` overrides for instance/physical-device/surface/debug APIs.
- **Dependencies:** Generator output relies on `Counter`, `WRAPPER`, `RecordObject`, `kVulkanObjectType*`, Vulkan handle/types, and many platform feature macros (`VK_USE_PLATFORM_*`).
- **Integration role:** Boilerplate declaration spine for the thread-safety validator class; lifecycle and access tracking are wired through these override hooks.
- **Risks:** Platform-guarded declarations can diverge across build targets; `DISTINCT_NONDISPATCHABLE_HANDLES` fallback to `uint64_t` reduces per-handle-type granularity; missing regenerated hooks for new Vulkan entry points would create blind spots.
- **Study notes:** Focus review on create/destroy and enumeration paths (`Instance`, `Device`, `Surface`, debug callbacks/messengers), since these are primary lifetime/concurrency boundaries.

