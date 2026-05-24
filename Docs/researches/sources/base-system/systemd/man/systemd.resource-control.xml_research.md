# Research: sources/base-system/systemd/man/systemd.resource-control.xml

Source group: `group-008456-a845ff7716a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/man/systemd.resource-control.xml`

**Purpose**
- Canonical man page (`systemd.resource-control(5)`) for cgroup-based resource directives shared by `slice/scope/service/socket/mount/swap` units.
- Defines how systemd maps unit settings to Linux cgroup v2 controllers and related kernel interfaces.

**Important symbols/configuration**
- Controller families and key directives:
- CPU: `CPUWeight=`, `StartupCPUWeight=`, `CPUQuota=`, `CPUQuotaPeriodSec=`, `AllowedCPUs=`, `CPUSetPartition=`.
- Memory: `MemoryAccounting=`, `MemoryMin/Low/High/Max=`, `MemorySwapMax=`, `MemoryZSwapMax=`, `MemoryZSwapWriteback=`, `AllowedMemoryNodes=`.
- PIDs: `TasksAccounting=`, `TasksMax=`.
- IO: `IOAccounting=`, `IOWeight=`, `IODeviceWeight=`, `IO*BandwidthMax=`, `IO*IOPSMax=`, `IODeviceLatencyTargetSec=`.
- Network/security: `IPAccounting=`, `IPAddressAllow/Deny=`, `SocketBindAllow/Deny=`, `RestrictNetworkInterfaces=`, `BindNetworkInterface=`, `NFTSet=`.
- BPF hooks: `IPIngressFilterPath=`, `IPEgressFilterPath=`, `BPFProgram=`.
- Devices/cgroup mgmt: `DeviceAllow=`, `DevicePolicy=`, `Slice=`, `Delegate=`, `DelegateSubgroup=`, `DisableControllers=`.
- OOM/pressure: `ManagedOOM*`, `OOMRules=`, `*PressureWatch=`, `*PressureThresholdSec=`, `OOMPreference=`.
- History marks deprecations of cgroup v1 knobs (since systemd 252) and `CPUAccounting=` (deprecated in 258).

**Dependencies**
- Cross-references many pages: `systemd.unit(5)`, `systemd.exec(5)`, `systemd.slice(5)`, `systemd-oomd.service(8)`, `oomd.conf(5)`, kernel docs.
- Uses `xi:include` snippets (`version-info.xml`, `supported-controllers.xml`, sandboxing/system-only fragments), so final rendered semantics depend on shared include files.

**Integration role**
- Serves as the shared contract layer used by unit-type-specific docs (`service`, `scope`, `slice`, etc.) and by systemd manager behavior for controller enablement, inheritance, delegation, and effective limits.

**Risks**
- Hierarchical side effects are easy to misread: parent/sibling controller enablement, inherited limits, and `DisableControllers=` neutralization.
- Legacy vs unified hierarchy confusion can produce no-op or degraded behavior.
- Network/BPF restrictions may silently be ineffective on kernels/container setups lacking required eBPF cgroup support.
- Device matching by major/minor or complex storage paths is fragile/portability-prone.

**Study notes**
- Read this with cgroup v2 docs open; most directives are thin wrappers around specific files (`cpu.max`, `memory.max`, `io.max`, `pids.max`, etc.).
- Pay special attention to startup-vs-runtime pairs (`Startup*`), delegation model, and effective-* reporting fields for debugging inheritance.

---

## FILE: `sources/base-system/systemd/man/systemd.rr.xml`

**Purpose**
- Man page (`systemd.rr(5)`) defining static local DNS RRset files consumed by `systemd-resolved`.

**Important symbols/configuration**
- Lookup paths (drop-ins): `/etc`, `/run`, `/usr/local/lib`, `/usr/lib` under `systemd/resolve/static.d/*.rr`.
- Format is JSON, either one RR object or array of RR objects.
- Required RR key schema: `key.name` + `key.type` (numeric RR type).
- Supported payloads:
- `A/AAAA`: `address` (string IP or byte-array form).
- `PTR/NS/CNAME/DNAME`: target `name`.
- States serialization matches `resolvectl` output; unsupported RR types currently rejected.

**Dependencies**
- Conditional build/doc visibility via `conditional='ENABLE_RESOLVE'`.
- Runtime consumer: `systemd-resolved.service`.
- Semantic alignment with `hosts(5)` (local overrides) and `resolved.conf(5)`.

**Integration role**
- Provides structured, machine-friendly local DNS overrides beyond `/etc/hosts`, including non-address record types and batch definitions.

**Risks**
- Numeric RR type requirement is easy to misconfigure.
- Limited RR type support can surprise users expecting full DNS zone-file breadth.
- Static local answers may conflict with upstream DNS expectations if not carefully scoped.

**Study notes**
- Good candidate for generated tooling: schema validation + RR type enum helper before deployment.
- Compare behavior with `resolvectl query` to verify synthesis and precedence.

---

## FILE: `sources/base-system/systemd/man/systemd.scope.xml`

**Purpose**
- Man page (`systemd.scope(5)`) for scope units: cgroup-tracked groups of externally created processes.

**Important symbols/configuration**
- Scope units are created programmatically (D-Bus / transient APIs), not primarily via static files.
- Key scope-specific directives:
- `OOMPolicy=` (reused content from `systemd.service` via `xi:include`).
- `RuntimeMaxSec=`, `RuntimeRandomizedExtraSec=`.
- Emphasizes no single “main PID”; lifecycle tied to presence of any process in the scope.

**Dependencies**
- Default deps unless disabled: `Conflicts=` + `Before=` on `shutdown.target`.
- Implicit deps can arise from resource-control directives.
- Includes shared options from `systemd.service.xml` and references `systemd.kill(5)` + `systemd.resource-control(5)`.

**Integration role**
- Operational bridge for grouping non-systemd-spawned processes under systemd accounting/limits (e.g., via `systemd-run --scope`).

**Risks**
- Users expecting service-like failure semantics may misinterpret scope health (process exit codes do not define failure state).
- Missing awareness of default shutdown dependency can break early-boot/late-shutdown special scopes.

**Study notes**
- Pair with `systemd-run(1)` and D-Bus transient unit APIs for practical scope lifecycle control patterns.

---

## FILE: `sources/base-system/systemd/man/systemd.service.xml`

**Purpose**
- Primary man page (`systemd.service(5)`) defining service unit semantics: startup protocol, lifecycle, restart policy, command parsing, and service-specific directives.

**Important symbols/configuration**
- Startup type matrix: `Type=simple|exec|forking|oneshot|dbus|notify|notify-reload|idle`.
- Lifecycle/reliability controls: `ExitType=`, `Restart=`, `RestartMode=`, `RestartSec/Steps/MaxDelay`, timeout family (`Timeout*`), `WatchdogSec=`.
- Process command pipeline: `ExecCondition`, `ExecStartPre/Start/Post`, `ExecReload/Post`, `ExecStop/Post`.
- Status/restart classification: `SuccessExitStatus=`, `RestartPreventExitStatus=`, `RestartForceExitStatus=`.
- IPC/activation/state features: `NotifyAccess=`, `Sockets=`, `FileDescriptorStoreMax/Preserve=`, `OpenFile=`.
- OOM integration: `OOMPolicy=`.
- Detailed command-line mini-language (prefixes `@ - : + ! |`, env expansion semantics, no shell metachar support by default).

**Dependencies**
- Implicit: `Type=dbus` pulls `dbus.socket`; socket-activated services ordered after `.socket` units.
- Default: `Requires/After=sysinit.target`, `After=basic.target`, `Conflicts/Before=shutdown.target` unless disabled.
- Heavy cross-dependence on `systemd.exec(5)`, `systemd.kill(5)`, `systemd.resource-control(5)`, `systemd.unit(5)`.

**Integration role**
- Core behavioral spec most other unit docs compose around; `scope` and others reuse fragments (e.g., `OOMPolicy` text include).
- Defines how service manager coordinates ordering, readiness, reload, failure transitions, and recovery.

**Risks**
- Misusing `Type=` is a common source of ordering races or false-positive successful starts.
- Asynchronous reload/stop commands can produce inconsistent dependency behavior.
- Prefix-based privilege overrides (`+`/`!`) can bypass expected sandboxing assumptions if misunderstood.
- Command parsing differs from shell; assuming shell semantics can silently break units.

**Study notes**
- For production authoring, focus first on `Type=`, readiness protocol, and timeout/restart/OOM interplay.
- Treat examples as migration patterns: legacy forking -> notify/exec; oneshot + `RemainAfterExit` for stateful setup tasks.

---

## FILE: `sources/base-system/systemd/man/systemd.slice.xml`

**Purpose**
- Man page (`systemd.slice(5)`) for slice units: hierarchical cgroup containers used to organize and constrain groups of units/processes.

**Important symbols/configuration**
- Naming encodes tree position (`foo-bar.slice` under `foo.slice`; root is `-.slice`).
- Slice-specific options here are mainly concurrency controls:
- `ConcurrencyHardMax=`
- `ConcurrencySoftMax=`
- Resource controls themselves are delegated to `systemd.resource-control(5)` via `[Slice]`.

**Dependencies**
- Implicit: parent slice `Requires=` + `After=`.
- Default: `Conflicts=` + `Before=` on `shutdown.target` unless `DefaultDependencies=no`.
- References system slices (`system.slice`, `machine.slice`, `user.slice`) and related managers (`machined`, `logind`).

**Integration role**
- Structural backbone of systemd’s resource hierarchy; service/scope placement into slices determines inherited limits and scheduling context.
- New concurrency caps add dispatch-level throttling of unit activation within slice subtrees.

**Risks**
- Concurrency limits are hierarchical and count both payload and structural sub-slices; easy to underprovision and deadlock activation queues.
- Non-template constraint means per-instance slice strategies must be designed differently from service templates.

**Study notes**
- Model slice trees explicitly when setting limits; verify both resource and activation-concurrency behavior across descendants.

