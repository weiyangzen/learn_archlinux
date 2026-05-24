# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_dynamic_rendering.cc

Source group: `group-020957-5d233f016cb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_device.cc`
- **Purpose:** Core Turnip Vulkan device/instance implementation: instance/device creation/destruction, capability advertisement (extensions/features/properties), queue families, memory allocation/mapping, tracing, debug helpers, framebuffer/MSRTSS setup, and external-memory interop.
- **Important symbols/config:**
  - Capability gates: `get_device_extensions()`, `tu_get_features()`, `tu_get_properties()`, plus `tu_get_physical_device_properties_1_1/1_2/1_3`.
  - UUID/cache identity: `tu_device_get_cache_uuid()`, `optimalTilingLayoutUUID` hashing UBWC config.
  - DRI config plumbing: `tu_dri_options[]`, `tu_init_dri_options()` (many behavior toggles and workarounds).
  - Memory model: `_tu_init_memory()`, `tu_AllocateMemory()`, lazy allocations (`VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT`), heap accounting via `tu_add_to_heap()`.
  - Dynamic rendering/MSRTSS helpers: `tu_init_msrtss_attachments()`, `tu_CreateFramebuffer()`, `tu_setup_dynamic_msrtss()`.
  - UTrace path: buffer create/free, timestamp record/read, per-submit trace-copy command streams.
- **Dependencies:** Heavy coupling to Mesa Vulkan common (`vk_*`), freedreno kernel/device info (`fd_dev_*`), IR3 compiler, WSI, BO/suballoc, UBWC/layout (`fdl`), tracing (`u_trace`), and optional Perfetto/RMV.
- **Integration role:** Central orchestrator that wires hardware/kernel capabilities into Vulkan-visible behavior and initializes subsystems used by command buffers, queues, descriptors, memory, rendering, and profiling.
- **Risks/edge cases:**
  - Capability correctness risk: many feature bits are hard-enabled and selectively gated; mismatch with actual HW/CTS can cause subtle conformance failures.
  - Complex teardown paths (`goto fail_*`) are fragile; leaks/double-free risks if future edits break ordering.
  - Runtime workarounds (A702/A725, softfloat32, D24S8 border-color paths) can regress specific games/apps.
  - Concurrency-sensitive pools/suballocators (trace/copy-timestamp/scratch BOs) require lock discipline.
  - Apparent typo in BO stats sort call (`sizeof(struct tu_debug_bos_entryos_entry *)`) is suspicious and worth verifying in-tree.
- **Study notes:** Trace one full lifecycle: `tu_CreateInstance` → `tu_physical_device_init` → `tu_CreateDevice`; then memory path (`tu_AllocateMemory`/`tu_FreeMemory`); then dynamic rendering/MSRTSS and u_trace submission path for practical understanding.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_device.h`
- **Purpose:** Primary data model for Turnip device stack: `tu_instance`, `tu_physical_device`, `tu_device`, memory objects, framebuffer/tiling config, and public helpers.
- **Important symbols/config:**
  - `tu_physical_device`: advertised memory types, queue families, UUIDs, VA/heap, sparse/lazy/set_iova capability flags.
  - `tu_instance`: DRI-option derived behavior flags (LRZ, descriptor-set reservation, softfloat32, border-color workarounds, concurrent binning).
  - `tu_device`: runtime state (queues, compiler, suballocators, locks, BO tracking, tracing, dynamic rendering pool/fence, autotune, perfetto, debug CS).
  - `tu6_global`: GPU-visible shared control block layout used across many features.
  - `tu_device_memory`: BO/lazy VMA/refcounted wrapper for Vulkan memory objects.
- **Dependencies:** Includes Vulkan runtime structs, util lock/vector/vma primitives, Freedreno GMEM/cache metadata, queue/cs/suballoc/pass/autotune/perfetto modules.
- **Integration role:** Contract layer used by most Turnip compilation units; encodes ownership, synchronization points, and shared resource lifetimes.
- **Risks:** Struct growth/order changes can break assumptions (especially `tu6_global` layout comments requiring contiguity); many mutexes/locks increase deadlock risk if lock ordering isn’t documented/enforced.
- **Study notes:** Build a lock/resource map from `tu_device` fields; it clarifies which subsystem owns each allocator/BO and where synchronization is expected.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_dynamic_rendering.cc`
- **Purpose:** Implements dynamic rendering suspend/resume stitching by generating device-owned command buffers that merge pre/post-chain renderpass state at submit time.
- **Important symbols/config:**
  - `dynamic_rendering_entry { cmd_buffer, fence }` tracks deferred ownership and reclamation.
  - `get_cmd_buffer()` reclaims finished internal cmdbufs by checking `global->dynamic_rendering_fence`.
  - `tu_insert_dynamic_cmdbufs()` scans submit list, inserts synthesized cmdbufs around `SR_*` states, and finalizes them with `tu_cmd_render()`.
- **Dependencies:** `tu_cmd_buffer` state machine (`suspend_resume`, chains), command pool allocation APIs, global BO fence field (`tu6_global::dynamic_rendering_fence`), util_dynarray.
- **Integration role:** Submit-time patch layer between recorded user command buffers and final queue submission stream.
- **Risks:** Assumes QueueSubmit serialization; any future parallel submit path would invalidate fence/pending-array assumptions. Also sensitive to suspend/resume state transitions and proper trace marker placement.
- **Study notes:** Follow one chain case (`SR_IN_CHAIN` → `SR_AFTER_PRE_CHAIN`) to understand when synthetic cmdbufs start/end and how they become reclaimable.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_dynamic_rendering.h`
- **Purpose:** Small interface for dynamic-rendering subsystem lifecycle and submit-time insertion.
- **Important symbols/config:** `tu_init_dynamic_rendering`, `tu_destroy_dynamic_rendering`, `tu_insert_dynamic_cmdbufs`.
- **Dependencies:** Forward-declared `tu_device`/`tu_cmd_buffer`, Vulkan result types.
- **Integration role:** Keeps dynamic-rendering internals hidden while exposing only device-level hooks.
- **Risks:** Minimal; API surface is tiny but behavior is stateful and must be called in correct lifecycle phases.
- **Study notes:** Pair this header with `tu_device.cc` init/destroy callsites to confirm lifecycle wiring.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_event.cc`
- **Purpose:** Vulkan event object implementation (host set/reset/get + command-buffer set/reset/wait with Vulkan 1.3 sync2 semantics).
- **Important symbols/config:**
  - Event storage uses `tu_suballoc_bo` (64B aligned chunk) from `device->event_suballoc`.
  - Host ops: `tu_GetEventStatus`, `tu_SetEvent`, `tu_ResetEvent`.
  - GPU ops (templated by chip): `tu_CmdSetEvent2`, `tu_CmdResetEvent2`, `tu_CmdWaitEvents2`.
  - Barrier optimization: skip full barrier when asymmetric-event flag behavior allows.
- **Dependencies:** `vk_synchronization` stage collection helpers, command stream emit helpers (`CP_WAIT_REG_MEM`, `tu_write_event`, cache flush/barrier functions), RMV tracing hooks.
- **Integration role:** Sync primitive bridging host-visible status memory and GPU pipeline/barrier machinery.
- **Risks:** Event wait/barrier correctness is subtle; wrong stage/dependency handling can cause races. A7xx BV-thread patchpoint wait behavior adds chip-specific hazard.
- **Study notes:** Compare `CmdSetEvent2`/`CmdWaitEvents2` logic to Vulkan asymmetric event semantics to validate optimization assumptions.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_event.h`
- **Purpose:** Defines `tu_event` object representation and Vulkan handle casts.
- **Important symbols/config:** `struct tu_event { vk_object_base; tu_suballoc_bo bo; }`.
- **Dependencies:** Vulkan object framework and TU suballocator.
- **Integration role:** Minimal ABI contract for event allocation/free/map paths in `tu_event.cc`.
- **Risks:** Small; correctness depends on external suballocator lifetime/locking.
- **Study notes:** Useful as a reference for other tiny Vulkan object wrappers in Turnip.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_formats.cc`
- **Purpose:** Turnip format capability engine: native HW format translation, format feature reporting, image format property validation, DRM modifier support, and external-image format handling.
- **Important symbols/config:**
  - Native conversion helpers: `tu6_format_vtx/color/texture`.
  - Feature derivation: `tu_physical_device_get_format_properties()`.
  - UBWC compatibility: `tu6_mutable_format_list_ubwc_compatible()`, `tu6_ubwc_compat_mode()`.
  - Image feasibility checks: `tu_get_image_format_properties()`.
  - External paths: `tu_get_external_image_format_properties()`, Android AHB and host-image-copy query handling.
- **Dependencies:** fd6 format tables/hardware queries, Vulkan format/YCbCr utilities, UBWC/layout logic, image module helpers (`tiling_possible`, `ubwc_possible`).
- **Integration role:** Single source of truth for what format/tiling/usage combinations Turnip exposes and accepts for `vkCreateImage` and related queries.
- **Risks:**
  - Spec-compliance complexity is high (YCbCr, sparse, DRM modifier, EXT_host_image_copy, EXT/QCOM feature bits).
  - Heuristic/compatibility toggles for special formats (A702 restrictions, PACK16 write exclusions, HIC conservative checks) can drift from hardware behavior.
- **Study notes:** Start from `tu_GetPhysicalDeviceImageFormatProperties2` and trace backward into `tu_get_image_format_properties` + `tu_physical_device_get_format_properties`; this reveals most format policy.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_formats.h`
- **Purpose:** Declares Turnip native format mapping APIs and UBWC mutable-format compatibility helper.
- **Important symbols/config:** `tu_native_format { fmt, swap }`, `tu6_format_vtx/color/texture`, `tu6_mutable_format_list_ubwc_compatible`.
- **Dependencies:** Vulkan format types, Gallium `pipe_format`, fd6 HW enums.
- **Integration role:** Lightweight interface used by image/render path code that needs packed hw format+swap decisions.
- **Risks:** Interface is simple; correctness depends on cc implementation staying synchronized with fd6 tables and hardware constraints.
- **Study notes:** Keep this header mentally paired with `fd6_format_table` behavior; most “policy” lives in `.cc`, while this defines the reusable conversion contract.

