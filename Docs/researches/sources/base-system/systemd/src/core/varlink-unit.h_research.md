# Research: sources/base-system/systemd/src/core/varlink-unit.h

Source group: `group-008623-f0c0e3a8ce8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/core/varlink-unit.c`
**Purpose**
- Implements the `io.systemd.Unit` varlink method handlers and supporting serializers for unit context/runtime, transient unit creation, and limited property mutation.
- Bridges varlink JSON payloads to internal `Unit`, `Service`, `ExecContext`, and `Job` operations.

**Important symbols / configuration**
- Read/list path: `vl_method_list_units()`, `lookup_unit_by_parameters()`, `load_unit_and_check()`, `list_unit_one_with_selinux_access_check()`.
- Transient start path: `vl_method_start_transient_unit()` plus dispatch/apply helpers (`dispatch_transient_*`, `transient_*_apply_properties`).
- Property mutation path: `vl_method_set_unit_properties()` with currently supported `"Markers"` parsing via `parse_unit_markers()`.
- Streaming change signals: `varlink_unit_send_change_signal()`, `varlink_job_send_change_signal()`, `varlink_job_send_removed_signal()`.
- Error mapping constants/functions: `VARLINK_ERROR_UNIT_*`, `varlink_error_no_such_unit()`, and targeted invalid-parameter/property-not-supported responses.
- JSON builders split config vs state: `unit_context_build_json()` vs `unit_runtime_build_json()`.

**Dependencies**
- Heavy use of `sd-json` dispatch/build APIs and `sd-varlink` reply/notify streaming semantics.
- Integrates with manager/job/unit internals (`manager_load_unit`, `manager_add_job`, `unit_queue_job_check_and_mangle_type`, dependency hashmaps, cgroup/pid lookups).
- Security hooks: SELinux checks (`mac_selinux_*`) and async polkit (`varlink_verify_polkit_async`).
- Type-specific callbacks for automount/mount/path/scope/service/socket/swap/timer context/runtime JSON.

**Integration role**
- Core control-plane endpoint for unit inspection and transient startup over varlink.
- Maintains parity-like behavior with D-Bus concepts (state notifications, unit/job objects, property semantics), but with varlink-specific schema and error mapping.
- Supports streaming workflows by pinning varlink links on `Job`/`Unit` objects until completion/disconnect.

**Risks / edge cases**
- Large dispatch surface: easy to regress parameter-to-error mapping (`InvalidParameter` vs `PropertyNotSupported`).
- Streaming lifecycle relies on correct cleanup in disconnect/final-reply paths; leaks or stale refs are possible if new paths forget unref.
- Transient `ExecStart` handling appends commands and rewrites settings; malformed argv/path validation is safety-critical.
- Lookup-by-multiple-keys conflict handling is strict; callers can get `NoSuchUnit` even when each key individually resolves.
- TODO-noted missing type callbacks mean incomplete serialization for some unit types.

**Study notes**
- Trace three end-to-end flows: `Unit.List`, `Unit.StartTransient`, `Unit.SetProperties`.
- Compare varlink schema fields against `varlink-io.systemd.Unit.*` definitions to spot intentionally unsupported context fields.
- Inspect how `unit_write_settingf(... UNIT_RUNTIME|UNIT_PRIVATE ...)` affects runtime drop-ins and persistence boundaries.

---

### `sources/base-system/systemd/src/core/varlink-unit.h`
**Purpose**
- Declares public entry points and error identifiers for unit-related varlink handling in core.

**Important symbols / configuration**
- Error IDs: `VARLINK_ERROR_UNIT_NO_SUCH_UNIT`, `...ONLY_BY_DEPENDENCY`, `...UNIT_EXISTS`, `...UNIT_TYPE_NOT_SUPPORTED`, etc.
- Method handlers: `vl_method_list_units`, `vl_method_set_unit_properties`, `vl_method_start_transient_unit`.
- Job helper: `varlink_unit_queue_job_one`.
- Notification hooks: `varlink_unit_send_change_signal`, `varlink_job_send_change_signal`, `varlink_job_send_removed_signal`.

**Dependencies**
- Uses forward-declared core types (`Manager`, `Unit`, `Job`, `sd_varlink`, `sd_bus_error`) via `core-forward.h`.

**Integration role**
- Contract header tying `varlink.c` method binding to `varlink-unit.c` implementations.
- Centralizes varlink unit error namespace strings for consistency.

**Risks / study notes**
- Any interface/signature drift here affects method registration and cross-module linkage immediately.
- Error constant changes are API-visible and can break external clients expecting stable varlink error IDs.

---

### `sources/base-system/systemd/src/core/varlink.c`
**Purpose**
- Owns varlink server lifecycle for systemd manager, including interface/method registration, socket listening, disconnect handling, and managed-oom integration.
- Also initializes a separate metrics varlink server.

**Important symbols / configuration**
- Server setup: `manager_setup_varlink_server()`, `manager_setup_varlink_metrics_server()`.
- Init/teardown orchestration: `manager_varlink_init()`, `manager_varlink_done()`.
- Socket bind helper: `varlink_server_listen_many_idempotent_sentinel()` avoids duplicate binds after deserialization.
- Disconnect cleanup: `vl_disconnect()` clears managed-oom link and per-link job/unit streaming refs.
- Managed OOM flows:
  - Build payloads: `build_managed_oom_json_array_element()`, `build_managed_oom_cgroups_json()`.
  - User-mode client connect/reconnect: `manager_varlink_managed_oom_connect()`, `managed_oom_vl_reply()`.
  - Updates: `manager_varlink_send_managed_oom_initial()`, `manager_varlink_send_managed_oom_update()`.
  - System-mode subscription method: `vl_method_subscribe_managed_oom_cgroups()`.

**Dependencies**
- `sd-varlink` server/client APIs, event-loop attachment, JSON builders.
- Core manager/unit/cgroup state and vtable capability flags (`can_set_managed_oom`).
- Method implementations from other modules (`varlink-job`, `varlink-manager`, `varlink-unit`, metrics, userdb).

**Integration role**
- Primary composition point that exposes systemd control APIs via varlink endpoints.
- Handles mode-dependent behavior:
  - System manager: listens on `/run/systemd/...`, accepts oomd subscription.
  - User manager: listens under runtime prefix and initiates outbound oomd connection.
- Ensures cleanup and idempotent re-init behavior across reload/deserialize scenarios.

**Risks / edge cases**
- Managed-oom bidirectional model is subtle (system mode notify replies vs user mode fire-and-forget sends); mode confusion can break updates.
- Single-subscriber assumptions (`managed_oom_varlink`) intentionally restrictive; unexpected multi-client behavior returns subscription errors.
- Disconnect cleanup assumes one job stream and one unit-change stream per link; future protocol expansion must revisit this invariant.
- Socket permissions are broad (`0666` with mkdir mode); security depends on higher-level auth/accounting checks.

**Study notes**
- Validate method registry against varlink interface definitions (`varlink-io.systemd.*.h`) for schema/method parity.
- Follow managed-oom state transitions with unit active/inactive flips to verify payload suppression/auto-mode behavior.
- Review event priority (`EVENT_PRIORITY_IPC`) interactions if investigating latency/order issues.

---

### `sources/base-system/systemd/src/core/varlink.h`
**Purpose**
- Public manager-level varlink API declarations for setup, lifecycle, managed-oom updates, and deferred reload reply signaling.

**Important symbols / configuration**
- Setup/init/teardown: `manager_setup_varlink_server()`, `manager_setup_varlink_metrics_server()`, `manager_varlink_init()`, `manager_varlink_done()`.
- OOM update hook: `manager_varlink_send_managed_oom_update(Unit *u)`.
- Pending reply completion: `manager_varlink_send_pending_reload_message(Manager *m)`.

**Dependencies / integration role**
- Lightweight cross-module contract used by manager/core code to invoke varlink lifecycle and update hooks.

**Risks / study notes**
- Interface stability matters for all manager call sites; behavioral changes are implemented in `varlink.c`, but callable surface is defined here.
- The comment above `manager_varlink_send_managed_oom_update()` documents required trigger conditions and should stay aligned with actual callers.

