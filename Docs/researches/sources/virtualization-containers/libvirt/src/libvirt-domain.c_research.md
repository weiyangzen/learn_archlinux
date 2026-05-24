# Research: sources/virtualization-containers/libvirt/src/libvirt-domain.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/libvirt-domain.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/libvirt-domain.c/chunk-ad7cd8afda82-00001-of-00002_research.md` |
| 2 | 262144-462614 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/libvirt-domain.c/chunk-ad7cd8afda82-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ad7cd8afda82-00001-of-00002`

## CHUNK Notes: [libvirt-domain.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/libvirt-domain.c) (bytes 0–262144, part 1/2)

### Purpose
- This file is the main public API dispatch layer for `virDomainPtr` operations in libvirt.
- It validates inputs, enforces connection/domain policy (especially read-only restrictions), normalizes arguments, then calls hypervisor-specific driver callbacks in `conn->driver->...`.
- It centralizes error handling (`virResetLastError`, `virReport...`, `virDispatchError`) so frontend API behavior is consistent across drivers.

### Important symbols/configuration
- Core guard/error pattern: `virCheck*` macros + `goto error/done` + `virDispatchError`.
- Driver capability gating: `VIR_DRV_SUPPORTS_FEATURE(...)` (e.g., fd passing, migration protocol level, typed string params, offline migration).
- Flag validation helpers: `VIR_EXCLUSIVE_FLAGS_GOTO`, `VIR_REQUIRE_FLAG_GOTO`.
- Typed parameter APIs: `virTypedParamsCopy/GetString/ReplaceString/Check/ValidateSet/Free`.
- Path canonicalization before out-of-process operations: `g_canonicalize_filename(...)` for save/restore/dump/image paths.
- Logging/debug macros: `VIR_DOMAIN_DEBUG`, `VIR_DEBUG`, `VIR_TYPED_PARAMS_DEBUG`, `VIR_LOG_INIT("libvirt.domain")`.

### Dependencies
- Internal libvirt headers: `datatypes.h`, `virtypedparam.h`, `viralloc.h`, `virutil.h`, `virfile.h`, `virlog.h`.
- GLib utilities and cleanup attrs: `g_autofree`, `g_autoptr`, `g_steal_pointer`, `g_canonicalize_filename`.
- Heavy dependency on driver vtable completeness (`domainCreateXML`, `domainMigrate*`, `domainSetMemory*`, `domainPin*`, etc.).

### Integration role
- Public lifecycle/control surface: create/destroy/shutdown/reset/suspend/resume/define/undefine, lookup/list/getters.
- Resource and tuning surface: memory/NUMA/blkio/interface/scheduler/vCPU/pinning APIs, stats and peek APIs.
- Migration orchestrator:
  - Managed source+destination flows via protocol v1/v2/v3.
  - Unmanaged direct/p2p flows (`virDomainMigrateToURI*`) with compatibility adapters.
  - Protocol selection based on source/destination feature probes.
  - Internal “not for public use” helpers expose migration stages for remote driver plumbing.

### Risks and sharp edges
- Inherent race APIs still present (documented): split count/list calls for domains.
- Migration logic is complex state-machine code (cookies, prepare/perform/finish/confirm, cancel semantics, error preservation); high regression risk.
- Many APIs depend on strict flag combinations; incorrect flag mixing yields immediate failures.
- Remote/path-sensitive operations rely on canonicalized host paths; wrong path context can fail unexpectedly.
- Potential defect visible in this chunk: `virDomainRestoreParams()` canonicalizes into `params_copy` but calls driver with original `params`; it also reports unsupported unconditionally after the driver block. This should be verified against later chunk/history before concluding.

### Study notes
- Read this file as an API contract layer, not business logic; real behavior lives in driver backends.
- Reusable pattern for nearly every API:
  - reset error
  - validate args/state/RO
  - feature/flag checks
  - dispatch to `conn->driver`
  - unify error return path
- For migration understanding, trace only v3 full flow first (`virDomainMigrateVersion3Full`), then map wrappers (`virDomainMigrate*`, `...ToURI*`, internal stage helpers).

### Chunk 2: `chunk-ad7cd8afda82-00002-of-00002`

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
