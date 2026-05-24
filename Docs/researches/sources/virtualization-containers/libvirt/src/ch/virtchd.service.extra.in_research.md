# Research: sources/virtualization-containers/libvirt/src/ch/virtchd.service.extra.in

Source group: `group-029584-c22af6de2ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch.conf`
- **Purpose:** Default config template for the Cloud Hypervisor (`ch`) libvirt driver.
- **Important symbols/config:** `log_level` (`0` warn/error, `1` info, `2` debug), commented out so defaults apply.
- **Dependencies:** Parsed by `virCHDriverConfigLoadFile()` and Augeas lens `libvirtd_ch.aug`.
- **Integration role:** Operator-facing knob controlling CH process verbosity (`-v`/`-vv` mapping in monitor launch path).
- **Risks:** Invalid `log_level` values are rejected at runtime.
- **Study notes:** Minimal surface now; useful anchor for future driver tunables.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_alias.c`
- **Purpose:** Assigns stable device aliases for CH-supported devices.
- **Important symbols/config:** `CH_NET_ID_PREFIX="net"`, `chAssignDeviceDiskAlias()`, `chAssignDeviceNetAlias()`, `chAssignDeviceAliases()`.
- **Dependencies:** `virDiskNameToIndex`, domain defs from `domain_conf.h`, string helpers.
- **Integration role:** Called before start/hotplug so monitor APIs can refer to devices by `id`/alias.
- **Risks:** Disk alias generation depends on `disk->dst` parsing; unsupported disk naming fails start/hotplug.
- **Study notes:** Network aliases are allocated by scanning existing aliases; monotonic but not gap-filling.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_alias.h`
- **Purpose:** Public API for CH alias helpers.
- **Important symbols/config:** Declares disk/net/all-device alias assignment functions.
- **Dependencies:** `domain_conf.h` types.
- **Integration role:** Shared by process startup and hotplug paths.
- **Risks:** None in header; behavior risk lives in `ch_alias.c`.
- **Study notes:** Small but central to CH monitor JSON `id` consistency.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_capabilities.c`
- **Purpose:** Builds CH feature bitmap from detected cloud-hypervisor version.
- **Important symbols/config:** `virCHCapsInitCHVersionCaps(version)` gates flags at v18/v22/v28/v36/v40.
- **Dependencies:** `virBitmap`, `virCHCapsFlags`.
- **Integration role:** Runtime feature gating used in validation/build paths (serial+console, add-net multifd, restore behavior, kernel API mode).
- **Risks:** Version threshold errors would mis-gate major behavior.
- **Study notes:** Uses packed integer version format (`major*1e6 + ...`) from common parser.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_capabilities.h`
- **Purpose:** Defines CH capability flags and initializer interface.
- **Important symbols/config:** Enum values like `CH_MULTIFD_IN_ADDNET`, `CH_SOCKET_BACKEND_SERIAL_PORT`, `CH_RESTORE_WITH_NEW_TAPFDS`.
- **Dependencies:** `virbitmap.h`.
- **Integration role:** Cross-module contract for version-gated logic.
- **Risks:** Typo in enum name `CH_KERNEL_API_DEPRCATED` is baked into ABI/source usage.
- **Study notes:** `CH_CAPS_LAST` sentinel drives bitmap sizing.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_conf.c`
- **Purpose:** Driver config/capability bootstrap, XML option setup, CH binary version detection.
- **Important symbols/config:** `virCHDriverCapsInit`, `virCHDriverConfigLoadFile`, `virCHDriverConfigNew`, `chExtractVersion`, `MIN_VERSION` (v15.0).
- **Dependencies:** libvirt capability stack, config parser, command runner, host path/user/group helpers.
- **Integration role:** Early init path for `virtchd`; populates driver dirs, caps, and parsed config used by monitor/process modules.
- **Risks:** Version string parsing is format-sensitive; unsupported output causes startup failure. Invalid config blocks daemon init.
- **Study notes:** Privileged vs session mode path layout is clearly split; good place to trace runtime filesystem expectations.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_conf.h`
- **Purpose:** Core CH driver structs/constants and configuration interfaces.
- **Important symbols/config:** `virCHDriver`, `virCHDriverConfig`, `virCHLogLevel`, `CH_CMD`, save header constants (`CH_SAVE_MAGIC`, `CH_SAVE_XML`).
- **Dependencies:** domain object list, hostdev, threads, bitmap caps, event infra.
- **Integration role:** Central state contract shared by all CH modules.
- **Risks:** Concurrency correctness depends on documented lock/ref patterns in struct comments.
- **Study notes:** Tracks immutable-vs-locked ownership semantics inline, useful for thread-safety review.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_domain.c`
- **Purpose:** Domain object private lifecycle, XML post-parse/device validation, vCPU thread metadata, helper lookups.
- **Important symbols/config:** `virCHDriverDomainDefParserConfig`, `chValidateDomainDeviceDef`, `virCHDomainRefreshThreadInfo`, `virCHDomainValidateActualNetDef`.
- **Dependencies:** monitor thread info, capabilities bitmap, domain validation/common infra, systemd machine name helper.
- **Integration role:** Enforces CH device/support constraints before launch/hotplug and maintains VM-private runtime metadata.
- **Risks:** Strict device limits (single console/serial/rng) can reject otherwise valid generic libvirt XML; version-gated serial behavior can surprise users.
- **Study notes:** Parser config enables `VIR_DOMAIN_DEF_FEATURE_USER_ALIAS`, matching alias-driven CH APIs.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_domain.h`
- **Purpose:** Defines CH domain private structs and helper APIs.
- **Important symbols/config:** `virCHDomainObjPrivate`, `virCHDomainVcpuPrivate`, macros `CH_DOMAIN_PRIVATE`/`CH_DOMAIN_VCPU_PRIVATE`.
- **Dependencies:** monitor, cgroup, chrdev, domain job headers.
- **Integration role:** Shared runtime state access across driver/process/monitor/events.
- **Risks:** Macro casts assume valid private data wiring.
- **Study notes:** Holds monitor pointer and pidfile/machineName lifecycle-critical fields.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_driver.c`
- **Purpose:** Main libvirt hypervisor driver implementation for CH (`connect`, domain lifecycle, save/restore, CPU/NUMA tuning, hotplug dispatch, event registration).
- **Important symbols/config:** global `ch_driver`, `chStateInitialize/chStateCleanup`, large `virHypervisorDriver` table, managed save helpers, attach/detach handlers.
- **Dependencies:** Nearly all CH modules plus libvirt ACL, domain list/jobs/events, cgroup/cpu/memory helpers.
- **Integration role:** Entry point from libvirt RPC/API to CH backend behavior.
- **Risks:** Large surface area with many state transitions; save/restore + managed-save paths are complex and sensitive to partial failure cleanup.
- **Study notes:** Feature growth history visible in method version comments; good map for API support timeline.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_driver.h`
- **Purpose:** Exposes CH driver registration function.
- **Important symbols/config:** `int chRegister(void);`
- **Dependencies:** none beyond compile unit inclusion.
- **Integration role:** Hook for driver/module registration in libvirt startup.
- **Risks:** Minimal.
- **Study notes:** Tiny header; behavior is all in `ch_driver.c`.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_events.c`
- **Purpose:** Parses CH event stream JSON and maps it to libvirt domain events/state changes.
- **Important symbols/config:** `VIR_ENUM_IMPL(virCHEvent, ...)`, `virCHProcessEvents`, `virCHReadProcessEvents`, event handler thread loop.
- **Dependencies:** monitor event FIFO, JSON parser, process stop/update helpers, domain event queue.
- **Integration role:** Asynchronous bridge from CH runtime events to libvirt lifecycle signaling.
- **Risks:** Manual brace-count JSON framing is fragile if event payload format changes; read loop error handling may stop event processing.
- **Study notes:** Handles both `vmm:*` and `vm:*` sources; only subset emits libvirt events.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_events.h`
- **Purpose:** Event enum/API declarations and event buffer sizing.
- **Important symbols/config:** `CH_EVENT_BUFFER_SZ = PIPE_BUF`, `virCHEvent` enum, start/stop event handler APIs.
- **Dependencies:** `ch_monitor.h`.
- **Integration role:** Contract between monitor/event-thread and event parser.
- **Risks:** Fixed buffer strategy depends on event volume/fragmentation behavior.
- **Study notes:** Enum string mapping must stay aligned with CH event naming.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_hostdev.c`
- **Purpose:** Host device preparation for CH, mainly PCI passthrough driver checks/defaulting.
- **Important symbols/config:** `virCHHostdevPrepareDomainDevices`, `virCHDomainPrepareHostdev`, `virCHDomainPrepareHostdevPCI`.
- **Dependencies:** `virHostdev*` manager and host capability probes (VFIO support).
- **Integration role:** Pre-start hostdev validation/allocation before VM launch.
- **Risks:** Unsupported passthrough modes fail hard; only PCI path has explicit CH-specific preparation.
- **Study notes:** Enforces VFIO-only modern passthrough policy.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_hostdev.h`
- **Purpose:** Declares CH hostdev preparation APIs.
- **Important symbols/config:** domain-level prepare and manager-level prepare functions.
- **Dependencies:** `ch_conf.h`, `domain_conf.h`.
- **Integration role:** Used by process startup.
- **Risks:** None in header.
- **Study notes:** Separation between per-device normalization and batch host resource prep.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_hotplug.c`
- **Purpose:** Live device attach/detach implementation for CH.
- **Important symbols/config:** supports live disk/net attach/detach; `chDomainAttachDeviceLiveAndUpdateConfig`, `chDomainDetachDeviceLiveAndUpdateConfig`.
- **Dependencies:** alias helpers, monitor add/remove APIs, network process helper, domain device parsing/compat checks.
- **Integration role:** Backend for `domainAttachDevice*` and `domainDetachDevice*` in driver.
- **Risks:** Persistent (`AFFECT_CONFIG`) changes explicitly unsupported; attach/detach failures can leave host-side networking setup concerns if partial.
- **Study notes:** Device matching for detach uses disk `dst` and net `ifname`, not generic alias-first matching.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_hotplug.h`
- **Purpose:** Declares CH live hotplug orchestration APIs.
- **Important symbols/config:** attach/detach live+config update function signatures.
- **Dependencies:** `ch_conf.h`.
- **Integration role:** Called from `ch_driver.c`.
- **Risks:** None in header.
- **Study notes:** Naming suggests config update, but current implementation rejects persistent updates.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_interface.c`
- **Purpose:** Connects guest NIC definitions to host backends and tracks NIC indices.
- **Important symbols/config:** `virCHConnetNetworkInterfaces` (typo in name preserved), backend handling for ethernet/bridge/network/direct.
- **Dependencies:** domain interface helpers, network connection APIs, ebtables context, netdev index lookup.
- **Integration role:** Used by process start/restore/hotplug network add to create TAP/backing connectivity.
- **Risks:** Unsupported net types error out; queue count assumptions impact tapfd allocation.
- **Study notes:** For `type=network`, allocates actual backend device before connect.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_interface.h`
- **Purpose:** Declares CH network interface connect helper.
- **Important symbols/config:** `virCHConnetNetworkInterfaces` API with tapfd/nicindex outputs.
- **Dependencies:** `ch_conf.h`, `virconftypes.h`.
- **Integration role:** Shared by monitor/process hot paths.
- **Risks:** API name typo can propagate confusion but is source-stable.
- **Study notes:** Output contract is central for later cgroup network setup.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_monitor.c`
- **Purpose:** Manages CH process control plane: VM JSON construction, UNIX-socket HTTP calls (libcurl + raw FD passing), event FIFO setup, thread discovery.
- **Important symbols/config:** URL constants usage, `virCHMonitorNew/Close`, `virCHMonitorCreateVM/Boot/Save/...`, `virCHMonitorBuildVMJson`, `virCHMonitorBuildNetJson`, restore JSON helpers.
- **Dependencies:** libcurl, JSON utilities, process/pid/fs helpers, domain interface helpers, CH capabilities.
- **Integration role:** Core adapter between libvirt domain model and CH API protocol.
- **Risks:** Mixed transport styles (curl + manual socket HTTP) increase complexity; many format/field assumptions against CH API schema.
- **Study notes:** Capability-gated payload format switch (`kernel/cmdline/initramfs` vs `payload`) is key compatibility logic.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_monitor.h`
- **Purpose:** Monitor object definition, API endpoint constants, and monitor operation prototypes.
- **Important symbols/config:** `URL_*` endpoints, `virCHMonitor` struct fields (socket/event paths, thread cache), thread info structs.
- **Dependencies:** curl, virobject, virjson, domain logcontext/conf.
- **Integration role:** Shared interface for process/driver/events modules.
- **Risks:** Endpoint string drift from CH upstream would break runtime operations.
- **Study notes:** `CH_NET_ID_PREFIX` duplicated here and in alias module; consistency matters for restore/network paths.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_process.c`
- **Purpose:** Full VM start/stop/restore orchestration, host prep, network FD passing, cgroup/affinity/thread tuning setup.
- **Important symbols/config:** `virCHProcessStart`, `virCHProcessStop`, `virCHProcessStartRestore`, `chProcessAddNetworkDevice`, `virCHProcessSetupPid`.
- **Dependencies:** monitor, alias, interface, hostdev, cgroup/domain tuning, process affinity/scheduler helpers.
- **Integration role:** Execution engine invoked by driver lifecycle operations.
- **Risks:** Highly stateful failure paths (monitor, netdev, cgroup, pidfile, hostdev) require robust rollback; FD passing and manual HTTP parsing are sensitive to protocol/runtime quirks.
- **Study notes:** Enforces KVM/MSHV availability by virt type and prepares transient domain def before launch.

## FILE: `sources/virtualization-containers/libvirt/src/ch/ch_process.h`
- **Purpose:** Declares CH process lifecycle APIs.
- **Important symbols/config:** start/stop/restore/update functions and `VIR_CH_PROCESS_STOP_FORCE` flag.
- **Dependencies:** `ch_conf.h`, `internal.h`.
- **Integration role:** Driver/event modules call these for lifecycle control.
- **Risks:** None in header.
- **Study notes:** `chProcessAddNetworkDevice` exposed for hotplug reuse.

## FILE: `sources/virtualization-containers/libvirt/src/ch/libvirtd_ch.aug`
- **Purpose:** Augeas lens for parsing/editing `/etc/libvirt/ch.conf`.
- **Important symbols/config:** grammar supports comments/empty lines and `log_level` integer entry.
- **Dependencies:** Augeas runtime (`Util.stdexcl`, transform/filter pattern).
- **Integration role:** Enables config tooling and tests to manipulate CH daemon config safely.
- **Risks:** Lens only models `log_level`; new config keys require lens update to remain editable via Augeas tools.
- **Study notes:** Structured in reusable entry combinators, easy to extend.

## FILE: `sources/virtualization-containers/libvirt/src/ch/meson.build`
- **Purpose:** Build and packaging definition for CH driver, daemon, config, Augeas/test artifacts, and systemd units.
- **Important symbols/config:** `ch_driver_sources`, `virt_driver_ch_impl`, `virtchd` daemon/unit/conf registration under `WITH_CH`.
- **Dependencies:** build deps `access_dep`, `curl_dep`, `log_dep`, `src_dep`; template inputs for systemd service/socket extras.
- **Integration role:** Wires CH implementation into libvirt module/daemon install pipeline.
- **Risks:** Conditional compilation on `WITH_CH`; missing deps disable feature silently at build-time.
- **Study notes:** Installs CH-specific state/log/run dirs and Augeas tests with conf sample.

## FILE: `sources/virtualization-containers/libvirt/src/ch/test_libvirtd_ch.aug.in`
- **Purpose:** Augeas lens test fixture for `ch.conf`.
- **Important symbols/config:** Verifies parsing of `log_level = 0`.
- **Dependencies:** `Libvirtd_ch.lns`, build-time `@CONFIG@` substitution.
- **Integration role:** Regression test for config lens correctness.
- **Risks:** Very narrow coverage (single key/value).
- **Study notes:** Expand when new config keys are introduced.

## FILE: `sources/virtualization-containers/libvirt/src/ch/virtchd.service.extra.in`
- **Purpose:** Systemd service fragment merged into `virtchd` unit.
- **Important symbols/config:** `Wants/After=systemd-machined.service`, `After=remote-fs.target`, `KillMode=process`.
- **Dependencies:** Base service template merge in build system.
- **Integration role:** Adjusts startup ordering and process-kill semantics for CH daemon.
- **Risks:** `KillMode=process` can leave child processes if daemon supervision assumptions change.
- **Study notes:** Minimal but operationally significant for shutdown behavior.

## FILE: `sources/virtualization-containers/libvirt/src/ch/virtchd.socket.extra.in`
- **Purpose:** Placeholder for socket unit merge customization.
- **Important symbols/config:** None currently.
- **Dependencies:** Merged by meson/unit generator.
- **Integration role:** Reserved extension point for CH socket unit tuning.
- **Risks:** No explicit socket overrides; behavior comes entirely from base templates.
- **Study notes:** Good location for future socket limits/policies if needed.

