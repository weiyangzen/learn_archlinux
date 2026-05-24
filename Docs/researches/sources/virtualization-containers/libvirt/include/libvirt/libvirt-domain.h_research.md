# Research: sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h/chunk-7e43a9d654fe-00001-of-00002_research.md` |
| 2 | 262144-297923 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h/chunk-7e43a9d654fe-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e43a9d654fe-00001-of-00002`

## CHUNK Notes: `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h` (bytes 0-262144)

### Purpose
This chunk is the public C API surface for libvirt **domain (VM) management**. It defines opaque domain handles, lifecycle/state enums, feature flags, typed-parameter keys, structs, and function prototypes used by clients (`virsh`, management daemons, orchestration layers) to control and observe VMs.

### Important symbols and configuration
- Core handles/types: `virDomain`, `virDomainPtr`, `virDomainInfo`, `virDomainControlInfo`, `virVcpuInfo`, block/net/memory stats structs.
- Lifecycle/state model: `virDomainState` plus reason enums (`RunningReason`, `PausedReason`, `ShutoffReason`, etc.).
- Modification scope flags reused across APIs: `VIR_DOMAIN_AFFECT_{CURRENT,LIVE,CONFIG}` and aliases (`virDomainMemoryModFlags`, `virDomainVcpuFlags`, device modify flags).
- High-impact operation flags:
  - Create/start: `virDomainCreateFlags`
  - Migration: `virDomainMigrateFlags` + many `VIR_MIGRATE_PARAM_*` typed keys
  - Save/restore/dump: `virDomainSaveRestoreFlags`, `virDomainCoreDumpFlags`, dump format enums
  - Block operations/jobs: rebase/copy/commit/pull flags and job info structures
- Extensive telemetry schema via typed parameter names:
  - CPU, balloon, vCPU, net, block, perf, dirty-rate, iothread, monitor groups
  - Many keys are prefix/suffix composition patterns (e.g., `VIR_DOMAIN_STATS_BLOCK_PREFIX` + indexed suffixes).
- Event subsystem:
  - Event IDs, lifecycle/detail enums, callback typedefs for many domain events (I/O error, graphics, migration iteration, job completed, agent/channel lifecycle, etc.).
- ABI/versioning cues:
  - `Since:` annotations on almost every symbol.
  - Optional sentinel enum tails under `#ifdef VIR_ENUM_SENTINELS`.

### Dependencies
- Hard include guard dependency: must be included via `libvirt/libvirt.h` (`__VIR_LIBVIRT_H_INCLUDES__` check).
- Uses shared libvirt core types from other headers:
  - `virConnectPtr`, `virStreamPtr`, `virTypedParameterPtr`, `virSecurityLabelPtr`, `virFreeCallback`, etc.
- String-keyed typed-parameter system is central; callers must match exact key names and expected value types.

### Integration role
This header is the contract between application code and hypervisor drivers behind libvirt. It standardizes:
- Domain lifecycle control
- Resource tuning (CPU/memory/blkio/NUMA)
- Migration orchestration
- Stats collection interfaces
- Async event delivery model

It is effectively one of the largest API “hubs” for VM runtime orchestration in libvirt.

### Risks and pitfalls
- Flag compatibility pitfalls: some flags require/forbid others (e.g., tunnelled migration constraints, mutually exclusive disk migration modes).
- Unit mismatches are common (MiB/s vs bytes/s, KiB vs bytes, ns/ms/sec across fields).
- Typed-parameter misuse risk: wrong key/type pairs fail at runtime.
- Feature availability varies by hypervisor and libvirt version; `Since:` does not guarantee backend support.
- Sentinel and enum growth can break hardcoded assumptions in client code.
- Event callback ownership/lifetime rules matter (`params` often not caller-owned in callbacks).
- Chunk is truncated near event ID enum (`VIR_DOMAIN_E...`), so full event list and trailing APIs are not visible here.

### Study notes
- Best reading strategy: group APIs by domain lifecycle, migration, stats, block jobs, events.
- Build a local compatibility matrix: `symbol -> Since version -> backend support`.
- Treat all `VIR_*_PARAM_*` string constants as schema definitions; validate types at call boundaries.

### Chunk 2: `chunk-7e43a9d654fe-00002-of-00002`

## CHUNK Notes: `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain.h` (bytes 262144-297923)

### Purpose
This chunk is the late/public-API portion of `libvirt-domain.h`, defining domain-management interfaces for guest interaction, lifecycle controls, launch security, backup, telemetry, and newer event IDs. It is mostly ABI-stable declarations (enums, macros, structs, function prototypes) rather than implementation.

### Important Symbols and Configuration
- `virDomainEventID` tail adds newer events: memory failure, memory device size change, NIC MAC change, vCPU removed, channel lifecycle; sentinel `VIR_DOMAIN_EVENT_ID_LAST` under `VIR_ENUM_SENTINELS`.
- Event registration API: `virConnectDomainEventRegisterAny`, `virConnectDomainEventDeregisterAny`.
- Console/channel/graphics access flags and calls:
  - `virDomainConsoleFlags`, `virDomainOpenConsole`
  - `virDomainChannelFlags`, `virDomainOpenChannel`
  - `virDomainOpenGraphicsFlags`, `virDomainOpenGraphics`, `virDomainOpenGraphicsFD`
- Guest FS/time APIs: `virDomainFSTrim`, `virDomainFSFreeze`, `virDomainFSThaw`, `virDomainGetFSInfo`, `virDomainGetTime`, `virDomainSetTime`.
- Back-compat typed parameter aliases:
  - `virSchedParameterType`, `virBlkioParameterType`, `virMemoryParameterType`
  - macros mapping to `virTypedParameter*` (`_vir...Parameter`, `...FIELD_LENGTH`).
- Guest interface info:
  - `virDomainInterfaceAddressesSource`
  - structs `virDomainInterfaceIPAddress`, `virDomainInterface`
  - `virDomainInterfaceAddresses`, `virDomainInterfaceFree`.
- Domain control additions: `virDomainSetUserPassword`, `virDomainRename`, guest vCPU setters/getters, `virDomainSetBlockThreshold`.
- Lifecycle policy enums and API: `virDomainLifecycle`, `virDomainLifecycleAction`, `virDomainSetLifecycleAction`.
- Launch security (SEV/SEV-SNP) typed-parameter keys:
  - measurement/API/build/policy/secret-related `#define` keys
  - `virDomainGetLaunchSecurityInfo`, `virDomainSetLaunchSecurityState`.
- Guest info schema keys (`VIR_DOMAIN_GUEST_INFO_*`) for users/OS/timezone/hostname/fs/disks/interfaces/load; retrieval via `virDomainGetGuestInfo` with `virDomainGuestInfoTypes` bitmask.
- Operational/observability APIs:
  - agent timeout (`virDomainAgentSetResponseTimeout`)
  - backup begin/XML (`virDomainBackupBegin`, `virDomainBackupGetXMLDesc`)
  - SSH key management (`virDomainAuthorizedSSHKeysGet/Set`)
  - messages (`virDomainMessageType`, `virDomainGetMessages`)
  - dirty-rate measurement (`virDomainDirtyRateStatus`, `virDomainDirtyRateCalcFlags`, `virDomainStartDirtyRateCalc`)
  - FD association (`virDomainFDAssociate`)
  - graphics reload (`virDomainGraphicsReloadType`, `virDomainGraphicsReload`)
  - throttle groups (`virDomainSetThrottleGroup`, `virDomainDelThrottleGroup`).

### Dependencies
- Heavy dependence on core libvirt opaque types and typed-parameter subsystem:
  - `virDomainPtr`, `virConnectPtr`, `virStreamPtr`, `virTypedParameterPtr`, `virFreeCallback`.
- ABI/versioning conventions embedded via `Since:` comments and sentinel guards.
- Many APIs assume guest-agent or hypervisor support (implied by API shape and info-source enums), not guaranteed by declaration alone.

### Integration Role
- Acts as the contract layer consumed by libvirt clients (C bindings and higher-level language bindings).
- Encodes extensible “key/value typed parameter” protocols for advanced features (launch security, guest info, throttle groups), enabling forward-compatible feature growth without changing function signatures.
- Bridges host-side domain control with in-guest introspection and maintenance workflows.

### Risks and Edge Cases
- Feature availability/version drift: newer enums/flags/keys can compile but fail at runtime on older daemons/hypervisors.
- Typed-parameter key construction is error-prone (prefix/suffix concatenation and index formatting for guest info trees).
- Security-sensitive APIs (`SetUserPassword`, SEV secret injection, SSH key management, FD association seclabel flags) require strict caller hygiene and privilege handling.
- Backward-compat aliases may confuse new code; mixing legacy and preferred typed-parameter names can reduce clarity.
- Event ID growth means consumers must not hardcode terminal values unless handling `..._LAST` carefully.

### Study Notes
- Treat this chunk as a capability map: group APIs by domain eventing, guest-agent introspection, launch security, backup, and QoS.
- Prefer `virTypedParameter` mental model first; legacy `vir*Parameter` typedefs here are compatibility veneers.
- For guest info macros, document an internal helper for building parameter names to avoid string-format bugs.
- Cross-check runtime support paths in corresponding libvirt driver/daemon docs before relying on these declarations alone.
