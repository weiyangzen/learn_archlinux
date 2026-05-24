# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_capabilities.h

Source group: `group-029628-03454c63ba9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_capabilities.h`
- Purpose: Public capability model/API for QEMU in libvirt; defines feature flags and query/fill helpers used by command building, domain caps, CPU/machine selection, and security-feature exposure.
- Important symbols/configuration: `virQEMUCapsFlags` (large serialized enum; `X_` prefix marks deprecated/internal legacy flags), `QEMU_CAPS_LAST`, `virQEMUCaps*` lifecycle (`New`, `Set/Clear/Get`), cache APIs (`virQEMUCapsCache*`), domain-capability fillers (`virQEMUCapsFillDomain*`), CPU feature translation helpers.
- Dependencies: `qemu_monitor.h`, `domain_capabilities.h`, `virfilecache.h`, `virfirmware.h`, `virobject.h`.
- Integration role: Central compatibility gate; other QEMU modules branch behavior on these caps instead of raw version checks.
- Risks: Enum ordering/name stability is critical because flags are serialized into runtime XML; accidental rename/removal can break backward compatibility.
- Study notes: Track where specific `QEMU_CAPS_*` checks are consumed; verify transitions from `X_` flags to active flags when old QEMU support is dropped.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_capspriv.h`
- Purpose: Private/internal capability APIs restricted to `qemu_capabilities.c` and tests.
- Important symbols/configuration: Internal constructors (`virQEMUCapsNewForBinaryInternal`), cache load/format (`virQEMUCapsLoadCache`, `virQEMUCapsFormatCache`), QMP init helpers, host CPU/model internals, machine/accel presence probes.
- Dependencies: Internal `virQEMUCaps`, monitor types, CPU data types.
- Integration role: Separates stable public header from internal probing/caching mechanics.
- Risks: Private API misuse outside intended units is compile-blocked by include guard macro.
- Study notes: Read alongside `qemu_capabilities.c` for actual probing/control flow.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_cgroup.c`
- Purpose: Implements QEMU domain cgroup device allow/deny setup/teardown for disks, hostdevs, char devices, input, memory devices, RNG, graphics/video, firmware, and SEV.
- Important symbols/configuration: `defaultDeviceACL`, helpers `qemuCgroupAllowDevicePath`/`qemuCgroupDenyDevicePath`, `qemuSetupDevicesCgroup`, top-level `qemuSetupCgroup`, per-device setup/teardown functions.
- Dependencies: `virCgroup*`, domain defs (`qemu_domain.h`), hostdev helpers, storage source helpers, devmapper helpers, audit logging (`domain_audit.h`), driver config (`cgroupDeviceACL`, audio toggles).
- Integration role: Security boundary enforcement for VM processes at launch and hotplug/unplug events.
- Risks: Over-deny can break runtime I/O; over-allow weakens isolation. Teardown deliberately avoids naive devmapper target deny to prevent affecting shared backing devices.
- Study notes: Follow call sites from device hotplug and VM startup paths; pay attention to VFIO/NVMe/PR special cases and controller-presence checks.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_cgroup.h`
- Purpose: Public interface for QEMU cgroup setup/teardown operations.
- Important symbols/configuration: Prototypes for image chain, hostdev, memory, RNG, chardev, full cgroup setup; exported `defaultDeviceACL`.
- Dependencies: `vircgroup.h`, `qemu_conf.h`.
- Integration role: Contract used by QEMU driver orchestration and device lifecycle code.
- Risks: Interface changes ripple across startup/hotplug code.
- Study notes: Pair with `qemu_cgroup.c` to map each API to startup vs dynamic-device flows.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_chardev.c`
- Purpose: Builds QEMU chardev backend properties for command-line and QMP forms.
- Important symbols/configuration: `qemuChardevGetBackendProps`, `qemuChardevBuildCommandline`, socket address builders (inet/fd/unix), cap-gated reconnect milliseconds (`QEMU_CAPS_CHARDEV_RECONNECT_MILISECONDS`), optional logfile/logappend wiring.
- Dependencies: `virJSONValue`, `qemu_fd` (FD passing/direct FD), `qemu_capabilities.h`, `vircommand`.
- Integration role: Canonical translation from libvirt `virDomainChrSourceDef` into QEMU `-chardev`/`chardev-add` syntax.
- Risks: Dual encoding paths (legacy commandline vs QMP wrapper) can diverge; alias/type mapping mistakes break device creation.
- Study notes: Validate behavior by chr type (`UNIX`, `TCP`, `UDP`, `QEMU_VDAGENT`, `DBUS`, etc.) and whether `commandline` toggles field naming/wrapping.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_chardev.h`
- Purpose: Header for chardev property/argument builders.
- Important symbols/configuration: `qemuChardevBuildCommandline`, `qemuChardevGetBackendProps`.
- Dependencies: `domain_conf.h`, `qemu_capabilities.h`, `vircommand.h`.
- Integration role: Shared API for command generation and monitor-side chardev operations.
- Risks: Minimal; correctness tied to implementation logic in `.c`.
- Study notes: Useful entry point when tracing serial/channel device creation.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_checkpoint.c`
- Purpose: QEMU checkpoint lifecycle implementation (create/redefine/delete/metadata/update XML size, bitmap operations).
- Important symbols/configuration: `qemuCheckpointCreateXML`, `qemuCheckpointDelete`, `qemuCheckpointWriteMetadata`, bitmap transaction helpers (`qemuCheckpointAddActions`, `qemuCheckpointDiscardDiskBitmaps`), current-checkpoint tracking (`qemuCheckpointSetCurrent`).
- Dependencies: QMP monitor transactions, block layer helpers (`qemu_block.h`), checkpoint/moment objects, XML format/parse utilities.
- Integration role: Bridges libvirt checkpoint metadata tree with actual per-disk QEMU block bitmap state.
- Risks: Metadata/bitmap divergence on partial failures; relies on careful rollback/relabel flows and active-domain constraints.
- Study notes: Focus on transactional sequencing (prepare actions -> monitor transaction -> metadata finalize) and delete semantics with children/current-parent handling.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_checkpoint.h`
- Purpose: Public checkpoint API surface for QEMU driver code.
- Important symbols/configuration: create/delete/get-XML APIs, common/finalize/rollback helpers, bitmap discard helper, metadata writer.
- Dependencies: `qemu_conf.h`, domain/checkpoint object types.
- Integration role: Exposes checkpoint operations to driver entrypoints and tests.
- Risks: Incorrect external use of “common/finalize” split could leave inconsistent metadata if finalize is skipped.
- Study notes: Understand which functions are high-level RPC handlers vs lower-level reusable building blocks.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_command.h`
- Purpose: Central declarations for QEMU command-line and device/property builder functions.
- Important symbols/configuration: `qemuBuildCommandLine`, many `qemuBuild*Props` helpers (net, disk, memory, hostdev, rng, TPM, input, vsock, etc.), constants like `QEMU_CONFIG_FORMAT_ARGV`, `QEMU_BLOCK_IOTUNE_MAX`.
- Dependencies: Domain config types, JSON builder types, block attach abstractions, capabilities, driver config/private state.
- Integration role: Aggregates command assembly APIs used across launch/hotplug code paths.
- Risks: Large shared surface; capability mismatches or property-generation regressions affect multiple device classes.
- Study notes: Use as map of command-generation responsibilities before diving into implementation files.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_conf.c`
- Purpose: QEMU driver configuration construction, load/validate/defaulting, and capability object creation.
- Important symbols/configuration: `virQEMUDriverConfigNew`, `virQEMUDriverConfigLoadFile`, `virQEMUDriverConfigValidate`, `virQEMUDriverConfigSetDefaults`, sectioned loaders (`LoadVNCEntry`, `LoadSecurityEntry`, etc.), capability builders (`virQEMUDriverCreateCapabilities`).
- Dependencies: conf parser (`virConf`), filesystem helpers, security stack, firmware parsing, cgroup/ns checks, host CPU probing, caps cache.
- Integration role: Defines runtime policy and paths (ports, TLS, cgroup ACL, helpers, namespaces, migration/backup ranges, auto-shutdown), then feeds driver startup and domain capability exposure.
- Risks: Misconfig validation can silently weaken security (if not validated) or hard-fail startup; many interdependent defaults (TLS/certs/verify) require consistent precedence.
- Study notes: Follow lifecycle: construct defaults -> load file overrides -> validate -> set derived defaults -> consume via `virQEMUDriverGetConfig`.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_conf.h`
- Purpose: Declares QEMU driver config/state structs and related configuration/capability APIs.
- Important symbols/configuration: `virQEMUDriverConfig` (immutable config snapshot), `virQEMUDriver` (global driver state, lock/immutable semantics), enums `virQEMUSchedCore` and `virQEMUDeprecatedFeatures`.
- Dependencies: broad core headers (domain, security, caches, lock manager, nbdkit caps).
- Integration role: Core type contract for nearly all QEMU driver modules.
- Risks: Struct field changes are high impact; comments enforce lock/ref discipline that callers must respect.
- Study notes: Treat comments on immutability/locking as behavioral spec, not just documentation.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_dbus.c`
- Purpose: Manages per-domain auxiliary `dbus-daemon` lifecycle, config generation, connection, cgroup PID attachment, and tracked VMState IDs.
- Important symbols/configuration: `qemuDBusStart/Stop/Connect`, socket/config/pid path builders, `qemuDBusWriteConfig`, `qemuDBusSetupCgroup`, `qemuDBusVMStateAdd/Remove`.
- Dependencies: driver config (`dbusStateDir`, `dbusDaemonName`), security labeling, `virCommand` daemonization, pidfile utilities, GLib DBus connection APIs.
- Integration role: Enables QEMU DBus-based features with isolated per-domain bus/socket.
- Risks: Startup race/timeout handling around socket appearance; permissive generated policy (`allow *`) relies on isolation and labeling controls.
- Study notes: Inspect teardown cleanup paths for robustness after partial startup failure.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_dbus.h`
- Purpose: Header for DBus helper lifecycle/API.
- Important symbols/configuration: address/query/connect/start/stop APIs, VMState list mutators, cgroup setup hook.
- Dependencies: `qemu_conf.h`, `qemu_domain.h`.
- Integration role: Public interface used by domain lifecycle code that opts into DBus support.
- Risks: API misuse (start/connect ordering) could cause stale connection or orphan daemon.
- Study notes: Read with `.c` to confirm expected call order and idempotency behavior (`Start`/`Connect` short-circuit on existing state).

