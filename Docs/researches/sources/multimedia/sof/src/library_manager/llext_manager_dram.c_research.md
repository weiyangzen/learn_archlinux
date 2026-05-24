# Research: sources/multimedia/sof/src/library_manager/llext_manager_dram.c

Source group: `group-025909-fab602d9d8df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/library_manager/CMakeLists.txt`

- **Purpose:** Build gating for library-manager sources; only compiles dynamic module loader pieces when matching Kconfig features are enabled.
- **Important symbols/configuration:** `CONFIG_LIBRARY_MANAGER`, `CONFIG_MM_DRV`, `CONFIG_LLEXT`, `CONFIG_LLEXT_EXPERIMENTAL`, `CONFIG_ADSP_IMR_CONTEXT_SAVE`, `CONFIG_L3_HEAP`.
- **Dependencies:** SOF build macros (`add_local_sources`, `add_local_sources_ifdef`) and Zephyr/SOF Kconfig outputs.
- **Integration role:** Selects core loader (`lib_manager.c`, `lib_notification.c`) and optional LLEXT runtime (`llext_manager.c`, DRAM restore path in `llext_manager_dram.c`).
- **Risks:** Feature matrix is fragmented; small config changes can silently exclude LLEXT or DRAM persistence paths.
- **Study notes:** Start here to map compile-time inclusion before reading runtime codepaths.

## FILE: `sources/multimedia/sof/src/library_manager/Kconfig`

- **Purpose:** Defines user/build-time controls for dynamic library loading and optional authentication/packing behavior.
- **Important symbols/configuration:**  
  `LIBRARY_MANAGER` (depends `IPC_MAJOR_4`),  
  `LIBCODE_MODULE_SUPPORT`,  
  `LIBRARY_AUTH_SUPPORT`,  
  `LIBRARY_DEFAULT_MODULAR`,  
  `LIBRARY_BUILD_LIB`,  
  `LIBRARY_BASE_ADDRESS`,  
  `LIBRARY_REGION_SIZE`.
- **Dependencies:** Zephyr Kconfig system plus existing `LLEXT`, IPC major version, MMU/virtual memory assumptions.
- **Integration role:** Drives both source inclusion and runtime behavior (auth flow, lib_code shared modules, virtual mapping base/size).
- **Risks:** Misconfigured base/region can break mapping at runtime; auth disabled means trust boundary moves elsewhere.
- **Study notes:** `LIBRARY_BASE_ADDRESS` and `LIBRARY_REGION_SIZE` are critical for `llext_memory_region_init()`.

## FILE: `sources/multimedia/sof/src/library_manager/lib_manager.c`

- **Purpose:** Main IPC4 dynamic library manager: receives library images via DMA, stores/authenticates them, maps module segments, starts agents, registers module drivers, and frees resources.
- **Important symbols/configuration:**  
  `lib_manager_load_library`, `lib_manager_register_module`, `lib_manager_allocate_module`, `lib_manager_free_module`, `lib_manager_store_library`, `lib_manager_setup`;  
  auth helpers under `CONFIG_LIBRARY_AUTH_SUPPORT`;  
  MMU paths under `CONFIG_MM_DRV`;  
  optional shared `lib_code` load counting under `CONFIG_LIBCODE_MODULE_SUPPORT`.
- **Dependencies:** SOF manifest/layout types (`sof_man_*`), IPC4 IDs/macros, Zephyr DMA/MM drivers (`dma_*`, `sys_mm_drv_*`), cache ops, optional Intel auth API, system agents (`system_agent_start`, `native_system_agent_start`), module adapter framework, optional userspace proxy.
- **Integration role:** Central orchestrator connecting host firmware download, manifest parsing, code/data mapping, module instantiation, and component-driver registration; delegates LLEXT-specific allocations/frees to `llext_manager`.
- **Risks:**  
  permanent library storage (“never freed”) can accumulate memory use;  
  ordering-sensitive cleanup paths (DMA stop/free, auth init/deinit, map/unmap rollback);  
  `mods_exec_load_cnt` shared behavior for `lib_code` modules needs strict load/unload symmetry;  
  busy-wait auth polling and DMA timeout behavior can affect responsiveness.
- **Study notes:** Trace lifecycle in this order: `lib_manager_load_library` -> `lib_manager_register_module` -> `lib_manager_module_create` -> `lib_manager_allocate_module` -> agent startup; then reverse through `lib_manager_module_free`.

## FILE: `sources/multimedia/sof/src/library_manager/lib_notification.c`

- **Purpose:** Provides notification message pooling for external modules that cannot access normal component runtime internals.
- **Important symbols/configuration:** `lib_notif_msg_init`, `lib_notif_msg_send`, `lib_notif_msg_clean`; pool fields in `ext_library` (`lib_notif_pool`, `lib_notif_count`, `lock`); limit `LIB_MANAGER_LIB_NOTIX_MAX_COUNT`.
- **Dependencies:** SOF IPC message API (`ipc_msg_init/send/free`), SOF intrusive lists, spinlock for multi-core access.
- **Integration role:** Shared notification bridge for dynamically loaded modules/system-service APIs.
- **Risks:**  
  potential race complexity around pool mutation despite lock usage;  
  pool growth bounded but still dynamic allocation in runtime path;  
  relies on `msg->list` emptiness as “not in use” signal.
- **Study notes:** Verify pool behavior under concurrent notifications from multiple cores/modules and cleanup timing after send.

## FILE: `sources/multimedia/sof/src/library_manager/llext_manager.c`

- **Purpose:** LLEXT-specific module loader/linker/memory-mapper for dynamic modules, including dependency tracking and optional userspace memory-domain partitioning.
- **Important symbols/configuration:**  
  mapping helpers (`llext_manager_align_map/unmap`, `llext_manager_update_flags`),  
  load/unload (`llext_manager_load_module`, `llext_manager_unload_module`),  
  link path (`llext_manager_link_single`, `llext_manager_link`),  
  runtime API (`llext_manager_allocate_module`, `llext_manager_free_module`, `llext_manager_add_library`),  
  userspace domain hooks (`llext_manager_add_domain`, `llext_manager_rm_domain`),  
  init hook `SYS_INIT(llext_memory_region_init, POST_KERNEL, 1)`.
- **Dependencies:** Zephyr LLEXT loader/inspect APIs, sys MM driver virtual regions, cache/ICache handling, SOF manifest model, IPC serialization assumptions, ADSP virtual region registration.
- **Integration role:** Backend used by `lib_manager.c` when module manifest indicates LLEXT; owns ELF section interpretation, SRAM mapping policy, dependency refcounts, and memory permissions.
- **Risks:**  
  heavy reliance on correct section/manifest consistency;  
  dependency rollback paths are subtle and correctness-critical;  
  detached section handling and permission updates differ between MMU/non-MMU;  
  assumptions about IPC serialization protect refcount fields (`n_dependent`, `use_count`).
- **Study notes:** Most failure-prone areas are dependency resolution (`llext_lib_find` + rollback) and mixed section mapping (`.data`/`.bss` contiguity logic).

## FILE: `sources/multimedia/sof/src/library_manager/llext_manager_dram.c`

- **Purpose:** Experimental persistence of LLEXT manager state in DRAM/IMR across DSP shutdown and restoration on next boot.
- **Important symbols/configuration:**  
  `__imrdata static struct lib_manager_dram_storage lib_manager_dram`;  
  `llext_manager_store_to_dram`;  
  `llext_manager_restore_from_dram`;  
  flatten/rebuild helpers via Zephyr (`llext_relink_dependency`, `llext_restore`).
- **Dependencies:** SOF allocators and `ext_library` state, Zephyr internal LLEXT structs/APIs (`llext_internal.h`), cache writeback for persistence guarantees.
- **Integration role:** Complements `llext_manager` by checkpointing live extension metadata, section maps, symbol tables, and dependency graph, then reconstructing runtime pointers/objects after reboot.
- **Risks:**  
  tight coupling to Zephyr internal LLEXT data layouts (fragile across upstream changes);  
  complex pointer rebasing and multi-array packing;  
  partial-restore failure path can leak or leave inconsistent state if not fully validated.
- **Study notes:** Treat as high-maintenance code: verify ABI/struct compatibility on Zephyr upgrades and stress-test interrupted restore scenarios.

