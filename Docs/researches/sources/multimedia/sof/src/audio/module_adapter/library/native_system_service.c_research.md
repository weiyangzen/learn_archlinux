# Research: sources/multimedia/sof/src/audio/module_adapter/library/native_system_service.c

Source group: `group-025774-23fd31284952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/module_adapter/library/README.md`

- **Purpose**: Design note for the `module_adapter/library` userspace isolation layer that runs loadable audio modules (LLEXT/userspace modules) outside supervisor context.
- **Important symbols/config**: `userspace_context`, `k_mem_domain`, `k_work_user`, `userspace_proxy_worker_handler`, temporary `MAILBOX_HOSTBOX` partition mapping.
- **Dependencies**: Zephyr userspace primitives (`k_mem_domain`, user threads/work), SOF module adapter IPC/config flow.
- **Integration role**: Sits between IPC/module adapter (supervisor) and external module callbacks (user mode), mediating init/config/process calls and permission boundaries.
- **Risks/constraints**:
  - Security depends on strict add/remove partition lifecycle around IPC buffers.
  - Timeout/error handling in proxy path can stall IPC responses if worker signaling fails.
  - Correct page alignment/partition attributes are safety-critical.
- **Study notes**: Use this as the architectural map; implementation details are mainly in `userspace_proxy.c` and `userspace_proxy_user.c`.

---

### `sources/multimedia/sof/src/audio/module_adapter/library/native_system_agent.c`

- **Purpose**: Minimal native system-agent bootstrap that invokes a module-provided entry point to create/start an instance and return module interface pointer.
- **Important symbols/config**:
  - `native_create_instance_f` function type (cast from `params->entry_point`).
  - Global `native_sys_agent` state populated from `system_agent_params`.
  - `native_system_agent_start(...)` returns `-EINVAL` if module creation returns null.
- **Dependencies**: `native_system_agent.h`, `system_agent_params`, module entry function ABI compatibility.
- **Integration role**: Adapter between SOF’s generic agent startup flow and native module instance creation ABI.
- **Risks/constraints**:
  - Unsafe function-pointer cast assumes exact signature and calling convention.
  - Global `native_sys_agent` implies shared mutable state; multi-instance/threading behavior depends on external serialization.
- **Study notes**: Verify where `system_agent_params.entry_point` is sourced and whether per-instance isolation is expected.

---

### `sources/multimedia/sof/src/audio/module_adapter/library/native_system_service.c`

- **Purpose**: Provides native system-service hooks exposed to loadable libraries (safe memory ops, notifications, logging stub, interface query).
- **Important symbols/config**:
  - `log_priority_map[]` + `log_priority_to_sof_level()`.
  - `native_system_service_safe_memcpy/memmove/vec_memset`.
  - Notification path: `native_system_service_create_notification()` and `...send_notif_msg()`.
  - Exported `const APP_TASK_DATA struct native_system_service native_system_service`.
- **Dependencies**: SOF IPC4 notification types, `lib_notif_msg_init/send`, `memcpy_s`, userspace helper/system-service headers.
- **Integration role**: Runtime utility/service surface for modules to interact with firmware services without direct internal coupling.
- **Risks/constraints**:
  - Logging function is effectively a placeholder (drops args; TODO unresolved).
  - `create_notification()` always returns `ADSP_NO_ERROR`, even if `lib_notif_msg_init()` fails (`msg == NULL`), which can hide failures.
  - `get_interface()` validates `id` but does not populate `iface`.
- **Study notes**: High-value follow-up is auditing callers for assumptions on notification/create success and interface retrieval semantics.

---

### `sources/multimedia/sof/src/audio/module_adapter/library/userspace_proxy.c`

- **Purpose**: Core supervisor-side proxy that builds userspace memory domain, marshals module API requests, dispatches them to user context, and returns status/results.
- **Important symbols/config**:
  - Worker models: `CONFIG_SOF_USERSPACE_MOD_IPC_BY_DP_THREAD` (DP-thread event path) vs shared `k_work_user_q` worker path.
  - `userspace_proxy_invoke(...)` handles command dispatch + temporary IPC partition mapping + timeout.
  - Memory-domain setup: `userspace_proxy_memory_init()`, `userspace_proxy_add_sections()` (manifest segment permissions + BSS partition).
  - Lifecycle/API wrappers: `create/destroy/init/prepare/process/reset/free/set/get_conf/...` and `userspace_proxy_interface`.
  - Safety checks: `BUILD_ASSERT` on mailbox alignment.
- **Dependencies**: Zephyr memory/thread/work/event APIs, SOF lib manager + manifest, module adapter/generic module APIs, IPC mailbox constants.
- **Integration role**: Replaces direct module-interface calls with controlled transitions into userspace execution context while preserving module_adapter contract.
- **Risks/constraints**:
  - Single shared worker (non-DP mode) can be contention/latency bottleneck.
  - Domain add/remove failures around IPC response/mailbox buffers may leak capability window or fail requests.
  - Timeout (`250*20 us`) aligned to IPC wait assumptions; mismatch with real workloads can trigger false timeouts.
  - `context->interface` pointer timing is subtle (must be set after agent start for some module types).
- **Study notes**: Trace each `USER_PROXY_MOD_CMD_*` with `userspace_proxy_user.c` for full call chain; verify partition lifetime correctness under error paths.

---

### `sources/multimedia/sof/src/audio/module_adapter/library/userspace_proxy_user.c`

- **Purpose**: User-mode execution side of proxy; receives marshaled commands and invokes actual module interface callbacks.
- **Important symbols/config**:
  - `__ZEPHYR_USER__` compile mode marker.
  - `userspace_proxy_handle_request(...)` command switch over `USER_PROXY_MOD_CMD_*`.
  - `userspace_proxy_worker_handler(...)` wraps request handling and posts `DP_TASK_EVENT_IPC_DONE`.
- **Dependencies**: Shared proxy structs/enums (`userspace_proxy*.h`), module interface ABI, Zephyr user work/event primitives.
- **Integration role**: Completes supervisor→user trampoline: supervisor fills `module_params`; user worker executes callback; event signals completion.
- **Risks/constraints**:
  - Assumes ops function pointers are valid for each command path; minimal defensive checks beyond dispatch.
  - `GET_PROCMOD` sets mode but not explicit status, unlike most commands; caller behavior depends on this contract.
  - Event signaling is single completion path; missed post leads to supervisor timeout.
- **Study notes**: Good file for command-to-callback mapping; pair with `userspace_proxy_invoke()` to reason about synchronization/error propagation end-to-end.

