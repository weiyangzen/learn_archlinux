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
