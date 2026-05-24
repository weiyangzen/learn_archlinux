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
