# Research: sources/graphics/vulkan-validation-layers/layers/thread_tracker/thread_safety_validation.cpp

Source group: `group-022065-df7300c34e8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/thread_tracker/thread_safety_validation.cpp`

- **Purpose:** Implements `PreCallRecord*`/`PostCallRecord*` hooks for Vulkan API calls to enforce thread-safety validation by marking object reads/writes, creating/destroying tracked objects, and maintaining cross-object ownership maps.
- **Important symbols/configuration:**
  - `Device::ReadLock()/WriteLock()` override returns deferred guards (explicit lock timing is controlled by call sites).
  - Object tracking calls: `StartReadObject*`, `StartWriteObject*`, `Finish*`, `CreateObject`, `DestroyObject`.
  - State maps:
    - `command_pool_map`, `pool_command_buffers_map`
    - `pool_descriptor_sets_map`
    - `dsl_read_only_map`, `ds_read_only_map`
    - `swapchain_wrapped_image_handle_map`
    - `device_queues_map`, `internally_synchronized_queues`
  - Descriptor read-only relaxation via `DsReadOnly()` and binding flags (`UPDATE_AFTER_BIND`, `UPDATE_UNUSED_WHILE_PENDING`, host-only pool bit).
  - Deferred RT pipeline handling: queues lambdas into `dispatch_device_->deferred_operation_post_completion/post_check` when result is `VK_OPERATION_DEFERRED_KHR`.
- **Dependencies:**
  - Header contract from `thread_safety_validation.h`.
  - Vulkan helper utilities (`vku::FindStructInPNextChain`, `vvl::Contains`, `vvl::make_span`).
  - Base/chassis-provided `RecordObject`, location metadata, and dispatch-device deferred-operation storage.
- **Integration role:**
  - This is the operational core of the thread tracker layer: every covered Vulkan call maps to explicit synchronization semantics and object-lifetime side effects.
  - Bridges spec extern-sync rules into concrete read/write conflict tracking (including special cases like `vkWaitForPresentKHR` and internally synchronized queues).
- **Risks/edge cases:**
  - Correctness depends on map consistency (`assert` if descriptor set layout missing).
  - Several operations rely on pre-call cleanup to prevent handle reuse races (command/descriptors/swaphain images); ordering errors would cause false positives/negatives.
  - Read-only descriptor modeling is explicitly “sloppy” (coarse-grained), so behavior is intentionally approximate.
  - Deferred pipeline path is subtle; incorrect unwrap/deferred callback registration can leak locks or miss object registration.
- **Study notes:**
  - Trace one API family at a time (descriptor pools, command pools, swapchains) and verify lifecycle symmetry: pre-locks, post-unlocks, map updates.
  - Pay attention to comments documenting intentional deviations from strict tracking (e.g., wait-for-present exception).
  - Compare direct vs deferred completion paths in RT pipeline creation to understand lock/object registration timing.

## `sources/graphics/vulkan-validation-layers/layers/thread_tracker/thread_safety_validation.h`

- **Purpose:** Declares thread-safety tracking infrastructure (`ObjectUseData`, templated `Counter<T>`, `Instance`, `Device`) and per-handle wrappers used by generated/manual API hook implementations.
- **Important symbols/configuration:**
  - `DISTINCT_NONDISPATCHABLE_HANDLES` compile-time path mirrors Vulkan handle representation (pointer vs `uint64_t`) with `static_assert` safety checks.
  - `kObjectUserDataAlignment = 64` and `alignas(...)` on `ObjectUseData` reduce false sharing/cache contention.
  - `ObjectUseData`:
    - Atomic packed writer/reader counters (`writer_reader_count` high/low 32 bits).
    - Last-access thread ID tracking (`thread`).
    - Busy-wait fallback `WaitForObjectIdle()`.
  - `Counter<T>`:
    - Central per-object read/write conflict detection and error logging (`UNASSIGNED-Threading-*`).
    - `object_table` storage (`concurrent_unordered_map`).
  - Macros `WRAPPER` and `WRAPPER_PARENT_INSTANCE` generate typed helper forwarding methods.
  - `Device` custom command-buffer handling:
    - Implicit command-pool synchronization through `command_pool_map`.
    - Separate `c_VkCommandPoolContents` counter to catch reset/destroy conflicts without over-constraining command-buffer parallelism.
- **Dependencies:**
  - `chassis/validation_object.h` base classes (`vvl::BaseInstance`, `vvl::BaseDevice`, `Logger`, `Location`).
  - Generated declarations from `generated/thread_safety_instance_defs.h` and `generated/thread_safety_device_defs.h`.
  - Concurrent/unordered containers in `vvl` namespace.
- **Integration role:**
  - Defines the reusable synchronization model used by the `.cpp` call hooks.
  - Provides both generic object tracking and Vulkan-specific overrides (command-buffer/pool coupling, descriptor/swapchain/queue metadata stores).
- **Risks/edge cases:**
  - `FindObject` asserts `contains()` then still logs runtime failure path; behavior differs between debug/release expectations.
  - `WaitForObjectIdle()` spin-sleeps; can hide races during skip/error handling and may impact performance under contention.
  - Thread ownership model is coarse (single stored thread ID), so recursive/multi-use same-thread cases are tolerated heuristically.
  - Macro-generated wrappers and generated headers increase indirection; mismatches can silently affect coverage.
- **Study notes:**
  - Start with `Counter<T>::StartWrite/StartRead` and error handlers to understand the core race-detection algorithm.
  - Then read `Device` command-buffer overrides to see why pool-level and buffer-level tracking are split.
  - Keep generated `*_defs.h` in view when mapping which Vulkan commands are auto-covered vs manually specialized.

