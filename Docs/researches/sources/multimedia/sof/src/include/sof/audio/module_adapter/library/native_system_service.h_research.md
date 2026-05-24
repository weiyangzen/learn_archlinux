# Research: sources/multimedia/sof/src/include/sof/audio/module_adapter/library/native_system_service.h

Source group: `group-025885-f99632f91e3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/sof/audio/module_adapter/library/native_system_agent.h`

- **Purpose**: Declares the startup contract for a “native system agent” that boots a module instance and returns its module interface pointer.
- **Important symbols / config**
  - `struct system_agent_params`: launch-time metadata (`entry_point`, `module_id`, `instance_id`, `core_id`, `log_handle`, `mod_cfg`).
  - `typedef system_agent_start_fn`: function pointer signature used to start an agent and return adapter/interface.
  - `struct native_system_agent`: runtime holder of `system_service` plus module/core/log identity and `module_size`.
  - `native_system_agent_start(...)`: public start API.
- **Dependencies**
  - `module_interface.h` for module interface types.
  - `native_system_service.h` for system service wiring.
  - Uses integer/pointer ABI-level fields (`uintptr_t`, raw `void *` config).
- **Integration role**
  - Sits between module adapter/library code and concrete module entrypoint loading.
  - Provides a common startup ABI likely reused by native and proxy paths.
- **Risks**
  - `entry_point` as raw address is type/ABI sensitive.
  - `mod_cfg` is untyped; ownership/lifetime/size validation must happen elsewhere.
  - Multiple IDs (`module_id`, `instance_id`, `core_id`) require consistency across callers.
- **Study notes**
  - Track where `native_system_agent_start` is implemented and how it validates params.
  - Confirm whether `adapter`/`iface` returned is `module_interface` or wrapper interface in call chains.

---

### `sources/multimedia/sof/src/include/sof/audio/module_adapter/library/native_system_service.h`

- **Purpose**: Declares native implementations of system-service primitives exposed to modules (logging, safe memory ops, notifications, interface lookup).
- **Important symbols / config**
  - `struct native_system_service { struct system_service basic; }`
  - Service functions:
    - `native_system_service_log_message(...)`
    - `native_system_service_safe_memcpy(...)`
    - `native_system_service_safe_memmove(...)`
    - `native_system_service_vec_memset(...)`
    - `native_system_service_create_notification(...)`
    - `native_system_service_send_notif_msg(...)`
    - `native_system_service_get_interface(...)`
  - `extern const struct native_system_service native_system_service`
  - `extern "C"` guards for C++ linkage.
- **Dependencies**
  - `module/module/system_service.h` for `system_service`, `AdspErrorCode`, notification and interface enums/types.
  - Standard integer types via `<stdint.h>`.
- **Integration role**
  - Supplies the concrete backend bound into agent/module runtime; likely injected into module code through system-service interface table.
- **Risks**
  - Safe-mem function correctness is critical for sandbox/security boundaries.
  - Notification buffer and payload sizes must be strictly checked by implementations.
  - Interface dispatch (`get_interface`) can fail or expose mismatch if IDs drift.
- **Study notes**
  - Inspect implementation for bounds/overflow behavior and error code conventions.
  - Verify whether `native_system_service` is immutable and globally shared per core or system-wide.

---

### `sources/multimedia/sof/src/include/sof/audio/module_adapter/library/userspace_proxy.h`

- **Purpose**: Declares userspace proxy lifecycle APIs that wrap module execution/IPC when userspace mode is enabled.
- **Important symbols / config**
  - `#if CONFIG_USERSPACE`: defines `struct userspace_context` with:
    - `k_mem_domain *comp_dom`
    - module `interface`
    - `user_work_item *work_item`
    - `k_event *dp_event`
  - `#if CONFIG_SOF_USERSPACE_PROXY` APIs:
    - `userspace_proxy_create(...)`
    - `userspace_proxy_destroy(...)`
    - Optional `userspace_proxy_register_ipc_handler(...)` when `CONFIG_SOF_USERSPACE_MOD_IPC_BY_DP_THREAD`.
- **Dependencies**
  - Zephyr kernel/app memory (`k_mem_domain`, `k_event`, work APIs).
  - SOF module types (`module_interface`, `comp_driver`, `sof_man_module`, `processing_module`).
  - Agent startup contract via `native_system_agent.h`.
  - User-side command/work structs via `userspace_proxy_user.h`.
- **Integration role**
  - Bridge between SOF processing-module framework and userspace-executed module logic.
  - Handles creation/destruction of proxy state and optional DP-thread IPC signaling path.
- **Risks**
  - Heavy compile-time feature matrix (`CONFIG_USERSPACE`, `CONFIG_SOF_USERSPACE_PROXY`, optional DP thread mode) can create untested permutations.
  - Memory-domain and event pointer lifetimes are external; misuse can cause race/use-after-free.
  - `agent_interface` vs proxy `ops` dual-interface outputs can be confused by callers.
- **Study notes**
  - Map call sites for `userspace_proxy_create` to verify ownership model for `user_ctx` and returned interfaces.
  - Check DP-thread IPC mode behavior vs non-DP mode to understand scheduling/latency tradeoffs.

---

### `sources/multimedia/sof/src/include/sof/audio/module_adapter/library/userspace_proxy_user.h`

- **Purpose**: Defines userspace proxy command protocol payloads and work-item structures used to execute module operations in user context.
- **Important symbols / config**
  - Guarded by `CONFIG_SOF_USERSPACE_PROXY`.
  - Parameter structs for command-specific payloads:
    - `module_agent_params`, `module_large_cfg_set_params`, `module_large_cfg_get_params`,
      `module_processing_mode_params`, `module_process_params`.
  - `enum userspace_proxy_cmd`: command set (`AGENT_START`, `INIT`, `PREPARE`, `SET/GET_CONF`, `BIND`, `TRIGGER`, etc.).
  - `struct module_params`: command envelope with `cmd`, `status`, `mod`, `context`, and tagged `union ext`.
  - `struct user_work_item`: Zephyr `k_work_user`, completion `k_event`, and `module_params`.
  - Handlers:
    - `userspace_proxy_handle_request(...)`
    - `userspace_proxy_worker_handler(...)`
- **Dependencies**
  - Types from module/processing framework (`processing_module`, `bind_info`, `sof_source`, `sof_sink`, config enums).
  - Zephyr user work/event infrastructure.
  - Agent types (`system_agent_start_fn`, `system_agent_params`, `byte_array_t`).
- **Integration role**
  - Acts as the internal IPC ABI between kernel-side proxy orchestration and userspace worker execution.
  - Centralizes all module lifecycle/config/process commands through one tagged request object.
- **Risks**
  - Tagged union requires strict `cmd`/payload matching; wrong branch access is undefined behavior.
  - Raw pointers in payloads (`fragment`, `response`, `sources/sinks`) imply shared-address-space assumptions and lifetime hazards.
  - `status` integer contract is undocumented here; callers/handlers must agree on error mapping.
- **Study notes**
  - Review worker handler implementation for synchronization guarantees and completion signaling.
  - Trace large-config fragmentation semantics (`data_off_size`, `pos`) to confirm boundary/error handling.

