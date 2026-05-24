# Research: sources/gaming/vkd3d-proton/libs/vkd3d/address_binding_tracker.c

Source group: `group-018325-3b35d391b4c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/libs/vkd3d/acceleration_structure.c`

- **Purpose:** Translates D3D12 raytracing acceleration-structure operations to Vulkan KHR/EXT RT APIs (build input conversion, copy, postbuild queries, null-RTAS bootstrap).
- **Important symbols/config:**
  - Flag mappers: `d3d12_build_flags_to_vk()`, `d3d12_geometry_flags_to_vk()`.
  - Input conversion core: `vkd3d_acceleration_structure_convert_inputs()` and triangle helper.
  - Postbuild path: `vkd3d_acceleration_structure_emit_postbuild_info()`, `_write_postbuild_info()`, `_end_barrier()`.
  - Copy path: `vkd3d_acceleration_structure_copy()`, `convert_copy_mode()`.
  - Null object path: `vkd3d_get_null_rtas_va()`, `vkd3d_build_null_rtas_va()`.
- **Dependencies:** Vulkan RT extensions (`KHR_acceleration_structure`, maintenance1, OMM EXT bits), device feature checks (`ray tracing tier 1.0/1.2`), VA map placement/read helpers, command allocator query pools.
- **Integration role:** Central bridge between D3D12 DXR command semantics and Vulkan command recording/synchronization; also provides fallback/sentinel RTAS behavior used across device lifetime.
- **Risks:**
  - Mixed BLAS geometry types are rejected at runtime; caller mistakes fail conversion.
  - Some D3D12 postbuild info types are partially unsupported and zero-filled fallback is used.
  - OMM handling relies on extension support and late pointer patching assumptions.
  - Barrier strategy is conservative/full-stall in places for correctness; possible perf cost.
- **Study notes:** Track how prebuild-info callers rely on immediate `pNext` OMM linkage versus batched patching; inspect how query type indices are provisioned by allocator.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d/address_binding_tracker.c`

- **Purpose:** Collects Vulkan device-address bind/unbind callbacks and correlates them with resource metadata to diagnose VA faults (e.g., OOB/use-after-free).
- **Important symbols/config:**
  - Thread classification: `vkd3d_address_binding_tracker_mark_user_thread()` + TLS flag to tag sparse vs non-sparse binds.
  - Callback sink: `vkd3d_address_binding_callback()`.
  - Fault analyzer: `vkd3d_address_binding_tracker_check_va()`.
  - Metadata correlation: `assign_info()`, `assign_cookie()`.
  - Lifecycle: `init()` / `cleanup()` creating `VkDebugUtilsMessengerEXT`.
- **Dependencies:** `EXT_debug_utils`, address binding report feature, pthread mutexes, dynamic arrays (`vkd3d_array_reserve`), pNext parsing for `VkDeviceAddressBindingCallbackDataEXT`.
- **Integration role:** Debug-only observability layer feeding high-value fault logs; complements device-lost/crash analysis infrastructure.
- **Risks:**
  - Unbounded report growth over long runs (records every callback).
  - Correlation depends on timing/order between callbacks and metadata assignment.
  - Sparse/non-sparse inference depends on TLS marking discipline.
- **Study notes:** Useful to inspect together with VA allocator and sparse bind submission paths to validate callback ordering assumptions.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d/breadcrumbs.c`

- **Purpose:** GPU crash breadcrumb tracer for device-lost diagnosis, with backend support for NVIDIA checkpoints or AMD buffer markers.
- **Important symbols/config:**
  - Command type stringifier: `vkd3d_breadcrumb_command_type_to_str()`.
  - Init/cleanup: `vkd3d_breadcrumb_tracer_init()`, `_cleanup()`, barrier-hash init helpers.
  - Recording API: `begin_command_list()`, `add_command()`, `signal()`, `end_command_list()`, `link_submission()`.
  - Reporting: `report_device_lost()`, AMD/NV-specific analyzers and replay logging.
  - Config knobs: `VKD3D_CONFIG_FLAG_IS_SET(BREADCRUMBS_SYNC)`, env `VKD3D_BARRIER_HASHES`.
- **Dependencies:** Vulkan extensions `NV_device_diagnostic_checkpoints` / `AMD_buffer_marker`, host-visible marker buffer (AMD path), queue-family iteration, descriptor QA hook.
- **Integration role:** Core postmortem telemetry path that reconstructs likely crash region across linked command lists and command markers.
- **Risks:**
  - Diagnostic quality depends on extension support and optional sync mode.
  - Global/static and per-tracer locking must remain consistent under multithreaded submissions.
  - Linked-list integrity assumptions (`prev/next`) can degrade report fidelity if corrupted.
- **Study notes:** The AMD and NV marker semantics differ significantly; compare marker normalization logic before trusting cross-vendor crash region equivalence.

---

### `sources/gaming/vkd3d-proton/libs/vkd3d/bundle.c`

- **Purpose:** Implements D3D12 bundles (`ID3D12GraphicsCommandList*` with type `BUNDLE`) via command capture/replay stored in allocator-owned chunk memory.
- **Important symbols/config:**
  - Allocator COM object and chunk allocator: `d3d12_bundle_allocator_*`, `d3d12_bundle_allocator_alloc_chunk_data()`.
  - Bundle COM object: `d3d12_bundle_*`, vtable `d3d12_bundle_vtbl`.
  - Capture/replay core: `d3d12_bundle_add_command()` + per-command structs and exec callbacks.
  - Execution entry: `d3d12_bundle_execute()`.
- **Dependencies:** COM-style lifetime/private-data/destruction notifier infra, `vkd3d_array_reserve`, fixed chunk sizing/alignment constants (`VKD3D_BUNDLE_CHUNK_SIZE`, `VKD3D_BUNDLE_COMMAND_ALIGNMENT`).
- **Integration role:** Records legal bundle commands for deferred replay into a real graphics command list; many APIs are intentionally no-op/ignored per bundle constraints or current implementation scope.
- **Risks:**
  - Large surface area of ignored/stubbed methods can cause silent behavior gaps if apps rely on unsupported bundle operations.
  - Captured command payloads copy raw pointers/handles; correctness depends on object lifetime until replay.
  - Memory grows with recorded command data until allocator reset/release.
- **Study notes:** Distinguish between truly legal bundle no-ops (e.g., descriptor heaps behavior) and implementation gaps emitting `WARN`; this is key for compatibility triage.

