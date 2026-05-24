## `sources/virtualization-containers/libvirt/src/libvirt-domain.c` (chunk `00002/00002`)

### Purpose
This chunk is the public domain-API dispatch layer for libvirt: it validates inputs/flags, enforces connection constraints, calls the hypervisor driver vtable (`conn->driver->...`), and normalizes error handling.

### Important symbols and configuration patterns
- `virCheck*` guards: argument/domain/connection validation (`virCheckDomainReturn`, `virCheckNonNullArgGoto`, `virCheckReadOnlyGoto`, `virCheckPositiveArgGoto`, etc.).
- Flag validators:
  - `VIR_EXCLUSIVE_FLAGS_GOTO/RET` for mutual exclusion.
  - `VIR_REQUIRE_FLAG_GOTO` for dependency flags.
- Capability probes: `VIR_DRV_SUPPORTS_FEATURE(...)` for features like `VIR_DRV_FEATURE_FD_PASSING` and typed string params.
- Typed parameter support:
  - `virTypedParameterValidateSet(...)` for setters.
  - `VIR_TYPED_PARAM_STRING_OKAY` toggled when supported.
- Standard error flow:
  - `virResetLastError()` on entry.
  - `virReportUnsupportedError()` when driver hook missing.
  - `virDispatchError(conn)` on failure.
- Memory ownership helpers:
  - `virDomainIOThreadInfoFree`, `virDomainFSInfoFree`, `virDomainInterfaceFree`, `virDomainStatsRecordListFree`.

### Major API groups in this chunk
- vCPU/IOThread control and info (`virDomainGetMaxVcpus`, IOThread add/del/pin/params).
- Metadata/security labels (`virDomainSet/GetMetadata`, label APIs).
- Device hotplug/update/detach (sync and async alias-based detach).
- Domain lifecycle and identity (`IsActive`, `IsPersistent`, `Rename`, lifecycle actions).
- Events registration (`virConnectDomainEventRegister*`, `...Deregister*`).
- Job/migration controls (`GetJobStats`, `AbortJob*`, migration speed/downtime/cache, post-copy start).
- Managed save APIs and XML manipulation.
- Console/channel/graphics FD-based access.
- Block job family (`BlockPull/Rebase/Copy/Commit`, speed/info/abort, threshold).
- Stats APIs (`virConnectGetAllDomainStats`, `virDomainListGetStats`, CPU/block IO/perf stats).
- Guest-agent mediated APIs (hostname, fs freeze/thaw/trim, time set/get, user password, guest vCPU/info, SSH keys).
- Backup and launch-security flows.
- Newer resource-control APIs (FD associate, graphics reload, throttle groups).

### Dependencies and integration role
- Depends heavily on libvirt core infra/macros and driver backends; this file itself does not implement hypervisor logic.
- Serves as ABI-stable frontend boundary between applications and per-hypervisor implementations (QEMU/Xen/etc.), including consistent behavior for unsupported features and error semantics.

### Risks and pitfalls
- Many operations are driver-optional; unsupported paths are common and must be handled by callers.
- Async behavior is explicit in several APIs (device detach alias, block jobs, post-copy, backup/job events); success often means “request accepted,” not “state finalized.”
- Read-only connection restrictions apply even to some seemingly “get” APIs (notably guest-agent related), which can surprise API consumers.
- Two-step “query size then fetch data” patterns (`nparams`, `retStats`, arrays) have race windows and require robust retry logic.
- Unit/overflow concerns are called out for bandwidth and size-related APIs; callers must respect bytes vs MiB flags and bounds.

### Study notes
- This chunk is best read as repeated wrapper templates plus API-specific contract docs in comments.
- For behavior, the authoritative logic is in driver implementations; this layer defines validation and call semantics.
- Event-driven completion (`VIR_DOMAIN_EVENT_*`) is essential for correct handling of async/block/migration/backup workflows.
