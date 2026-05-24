# Research: sources/virtualization-containers/qemu/qapi/string-output-visitor.c

Source group: `group-036567-1756813c0970`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/qapi/string-output-visitor.c`

- **Purpose:** Implements a QAPI output `Visitor` that serializes visited values into a single string, with optional human-friendly formatting (`human=true`).
- **Important symbols/configuration:**
  - `StringOutputVisitor`: state carrier (`GString`, output pointer, list/range state, `struct_nesting`).
  - `ListMode` FSM (`LM_NONE` → `LM_STARTED` → `LM_IN_PROGRESS`/`LM_END`) for list flattening and range coalescing.
  - `print_type_*` handlers for int/uint/size/bool/str/number/null.
  - `start_struct`/`end_struct`: currently suppress inner fields and emit `"<omitted>"` at top-level struct completion.
  - `string_output_complete` transfers ownership of final C string to caller.
- **Dependencies:**
  - QAPI visitor interfaces: `qapi/visitor-impl.h`, `qapi/string-output-visitor.h`.
  - GLib (`GString`, `GList`, allocation helpers).
  - Range helpers from `qemu/range.h` (`Range`, `range_list_insert`, bounds helpers).
  - Utility formatting (`size_to_str` from `qemu/cutils.h`).
- **Integration role:** Adapter used where QAPI values must be rendered as compact CLI/monitor-style strings rather than JSON structures.
- **Risks / caveats:**
  - `print_type_uint64()` casts to `int64_t`; explicit `FIXME` notes incorrect behavior above `INT64_MAX`.
  - Struct printing is intentionally incomplete (`TODO actually print struct fields`), so nested object detail is lost.
  - List traversal assumptions are enforced via `assert`; misuse can abort.
  - Range formatting logic assumes ordered/adjacent list elements for interval coalescing semantics.
- **Study notes:** Follow `start_list`/`next_list`/`end_list` with `print_type_int64` to understand how repeated options become comma-separated ranges and optional hex mirror output.

---

### FILE: `sources/virtualization-containers/qemu/qapi/tpm.json`

- **Purpose:** Declares QAPI schema for TPM models/types/backends and related QMP query commands.
- **Important symbols/configuration:**
  - Enums: `TpmModel` (`tpm-tis`, `tpm-crb`, `tpm-spapr`), `TpmType` (`passthrough`, `emulator`).
  - Backend option structs: `TPMPassthroughOptions`, `TPMEmulatorOptions`.
  - Tagged union: `TpmTypeOptions` discriminated by `type`.
  - Top-level info struct: `TPMInfo`.
  - Commands: `query-tpm-models`, `query-tpm-types`, `query-tpm`.
  - Build gating: all entries guarded by `if: CONFIG_TPM`.
- **Dependencies:** Relies on QAPI codegen and TPM backend/frontend implementations elsewhere.
- **Integration role:** Management-plane contract for introspecting TPM support and active TPM configuration via QMP.
- **Risks / caveats:**
  - Optional fields (`*path`, `*cancel-path`) require clients to handle partial data.
  - Wrapper structs (`...OptionsWrapper`) add one-level nesting that clients must parse correctly.
- **Study notes:** Track discriminator handling (`type`) to map returned `options.data` to correct backend schema.

---

### FILE: `sources/virtualization-containers/qemu/qapi/trace-events`

- **Purpose:** Defines tracepoints for QAPI visitor lifecycle and primitive type visitation.
- **Important symbols/configuration:**
  - Event families: `visit_start_*`, `visit_end_*`, `visit_type_*`, policy events (`visit_policy_reject/skip`).
  - Format strings capture pointers, names, and sizes for runtime debugging.
- **Dependencies:** Consumed by QEMU tracing infrastructure (`docs/devel/tracing.rst`, generated trace backends).
- **Integration role:** Low-level observability for serialization/deserialization flow and visitor policy behavior.
- **Risks / caveats:** Pointer-heavy logs can be noisy and low semantic value without correlated higher-level context.
- **Study notes:** Useful when diagnosing malformed QMP payload handling or visitor traversal mismatch.

---

### FILE: `sources/virtualization-containers/qemu/qapi/trace.h`

- **Purpose:** Thin include bridge to generated trace declarations for QAPI (`trace/trace-qapi.h`).
- **Important symbols/configuration:** No local symbols; relies on generated header.
- **Dependencies:** Build-time trace code generation pipeline.
- **Integration role:** Central include point for qapi trace users.
- **Risks / caveats:** Breaks if trace generation step/path changes.
- **Study notes:** Treat as glue, not logic.

---

### FILE: `sources/virtualization-containers/qemu/qapi/trace.json`

- **Purpose:** QAPI schema for runtime trace event introspection/control via QMP.
- **Important symbols/configuration:**
  - `TraceEventState` enum: `unavailable`, `disabled`, `enabled`.
  - `TraceEventInfo` struct.
  - Commands: `trace-event-get-state` (glob query), `trace-event-set-state` (toggle; optional `ignore-unavailable`).
- **Dependencies:** QMP command dispatch + tracing subsystem dynamic controls.
- **Integration role:** External tooling interface for live trace toggling without restart.
- **Risks / caveats:** Pattern-based operations may affect many events unexpectedly; clients should scope globs carefully.
- **Study notes:** Compare dynamic state with compile-time availability to explain “unavailable” responses.

---

### FILE: `sources/virtualization-containers/qemu/qapi/transaction.json`

- **Purpose:** Defines transactional block operations API (`transaction`) and action union types.
- **Important symbols/configuration:**
  - Includes `block-core.json`.
  - `TransactionActionKind` enum with multiple block/snapshot/bitmap ops (`drive-backup` marked deprecated).
  - Wrapper structs per action + discriminated union `TransactionAction`.
  - `TransactionProperties` with `completion-mode` (`individual`/`grouped`).
  - Command `transaction` accepts list of actions and optional properties.
- **Dependencies:** Block layer command schemas/types from `block-core.json` and backend transactional execution.
- **Integration role:** Atomic-or-abort orchestration for multi-step storage operations in QMP workflows.
- **Risks / caveats:**
  - Aborts on first failure; later actions are not attempted.
  - `grouped` completion mode may be unsupported by some actions.
  - External snapshot file reuse places correctness burden on operator.
- **Study notes:** Key area for failure semantics and rollback expectations in orchestration software.

---

### FILE: `sources/virtualization-containers/qemu/qapi/uefi.json`

- **Purpose:** Schema for persistent UEFI variable store JSON format used by QEMU firmware variable storage.
- **Important symbols/configuration:**
  - `UefiVariable` struct (`guid`, `name`, `attr`, `data`, optional `time`, `digest`).
  - `UefiVarStore` struct (`version`, `variables` list).
  - Documented as interoperable with external tools/projects.
- **Dependencies:** UEFI variable store implementation (`hw/uefi/`) and JSON serialization.
- **Integration role:** On-disk interchange format contract for non-volatile UEFI vars.
- **Risks / caveats:**
  - `data`/`time`/`digest` are encoded hex strings; malformed encoding handling depends on consumers.
  - `version` noted as “currently always 2”; version migration compatibility matters.
- **Study notes:** Good anchor for firmware tooling interoperability checks.

---

### FILE: `sources/virtualization-containers/qemu/qapi/ui.json`

- **Purpose:** Large QAPI surface for display remoting, input injection, UI configuration, VNC/SPICE events, and related runtime controls.
- **Important symbols/configuration:**
  - Includes `common.json`, `sockets.json`.
  - Password ops: `set_password`, `expire_password` with protocol-discriminated option unions.
  - Screen capture: `screendump` with optional device/head/format.
  - SPICE/VNC info structs, query commands, and connection lifecycle events.
  - Input model: `QKeyCode`, `InputEvent` union, `send-key`, `input-send-event`.
  - Display startup/runtime config: `DisplayType`, `DisplayOptions`, `query-display-options`, `display-reload`, `display-update`, `client_migrate_info`.
  - Extensive compile guards (`CONFIG_VNC`, `CONFIG_SPICE`, `CONFIG_GTK`, etc.).
- **Dependencies:** Display backends, input subsystem, socket/address schemas, QMP event system.
- **Integration role:** Primary control/telemetry interface for graphical consoles and injected user input in management stacks.
- **Risks / caveats:**
  - Very broad/legacy API surface; client compatibility handling across versions is non-trivial.
  - Many optional fields and backend-specific behavior branches.
  - Security-sensitive operations (password changes, client endpoints) require strict access control in callers.
- **Study notes:** Partition study by domain (auth/password, telemetry/events, input injection, display config) rather than reading linearly.

---

### FILE: `sources/virtualization-containers/qemu/qapi/vfio.json`

- **Purpose:** QAPI definitions for VFIO migration state reporting and event emission.
- **Important symbols/configuration:**
  - Enum `QapiVfioMigrationState`, including transitional `pre-copy-p2p-prepare`.
  - Event `VFIO_MIGRATION` carrying `device-id`, `qom-path`, `device-state`.
- **Dependencies:** VFIO migration state machine in device layer + QMP event delivery.
- **Integration role:** Observability hook for orchestration during passthrough device migration.
- **Risks / caveats:**
  - “Prepare” states are advisory; next state is not guaranteed due to possible transition failure.
  - Consumers must not assume monotonic linear progression.
- **Study notes:** Build state-transition tolerant logic around event streams.

---

### FILE: `sources/virtualization-containers/qemu/qapi/virtio.json`

- **Purpose:** Debug/introspection-focused QAPI for virtio and vhost device status, queues, features, and selected config structs.
- **Important symbols/configuration:**
  - Discovery/status commands: `x-query-virtio`, `x-query-virtio-status`.
  - Queue introspection: `x-query-virtio-queue-status`, `x-query-virtio-vhost-queue-status`, `x-query-virtio-queue-element`.
  - Core structs: `VirtioStatus`, `VhostStatus`, `VirtQueueStatus`, `VirtVhostQueueStatus`, `VirtioDeviceFeatures`, `VirtioDeviceStatus`.
  - Additional config types: `IOThreadVirtQueueMapping`, `VirtIOGPUOutput`, `GranuleMode`, `VMAppleVirtioBlkVariant`.
  - Multiple commands marked `features: ['unstable']`.
- **Dependencies:** Virtio core, vhost backends, QOM path addressing, feature decode helpers.
- **Integration role:** Deep runtime diagnostics for developers/operators; not stable management API.
- **Risks / caveats:**
  - `x-` namespace and `unstable` feature indicate interface may change; fragile for long-term automation.
  - Heavy low-level detail (bitmaps/addresses) can be architecture/backend sensitive.
- **Study notes:** Map each command to intended diagnostic level: device-wide, queue metadata, vhost queue internals, per-element ring inspection.

---

### FILE: `sources/virtualization-containers/qemu/qapi/yank.json`

- **Purpose:** Defines emergency “yank” mechanism for forcibly breaking hung I/O/control paths.
- **Important symbols/configuration:**
  - `YankInstanceType`: `block-node`, `chardev`, `migration`.
  - `YankInstance` union currently has data variants for `block-node` and `chardev`; `migration` is type-only.
  - Commands: `yank` and `query-yank`, both `allow-oob: true`.
- **Dependencies:** Block/chardev/migration subsystems implementing yank hooks; QMP out-of-band execution support.
- **Integration role:** Last-resort recovery tool when graceful cancellation paths are ineffective.
- **Risks / caveats:**
  - Forceful teardown may escalate to failed states (not graceful cancel semantics, especially migration).
  - Incorrect target selection can disrupt active workloads.
- **Study notes:** Distinguish `yank` from normal cancel/stop APIs; this is operational break-glass behavior.

