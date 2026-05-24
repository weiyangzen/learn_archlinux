# Research: sources/virtualization-containers/libvirt/src/bhyve/test_libvirtd_bhyve.aug.in

Source group: `group-029583-b6ce4982057f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve.conf`
- Purpose: Sample/default config for the bhyve driver; all keys are optional.
- Important config: `firmware_dir`, `uboot_path`, `bhyveload_timeout`, `bhyveload_timeout_kill`.
- Dependencies: Parsed by `virBhyveLoadDriverConfig()` and lens file `libvirtd_bhyve.aug`.
- Integration role: Drives firmware discovery and loader timeout behavior in runtime command building.
- Risks/study notes: Mis-set timeout can kill valid slow boots; `0` bypasses `timeout(1)` and can hang on interactive `bhyveload` failure.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_capabilities.c`
- Purpose: Builds host/guest capabilities and probes runtime bhyve/grub feature flags.
- Important symbols/configuration: `virBhyveCapsBuild`, `virBhyveDomainCapsFill`, `virBhyveDomainCapsBuild`, `virBhyveProbeCaps`, `virBhyveProbeGrubCaps`, `BHYVE_CAP_*` gating.
- Dependencies: `virCommand`, `virDir*` APIs, `virCPUProbeHost`, FreeBSD `sysctlbyname`, binaries `bhyve`, `grub-bhyve`, `rctl`.
- Integration role: Capability bits directly control XML validation and command-line generation paths.
- Risks/study notes: Probe logic relies on help/error-string matching (version/locale fragile); firmware listing is directory-based and not format-validated here.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_capabilities.h`
- Purpose: Public interface and bitflag definitions for bhyve/grub capability probing.
- Important symbols/configuration: `virBhyveCapsFlags`, `virBhyveGrubCapsFlags`, builders/fillers/probe function declarations.
- Dependencies: `capabilities.h`, `domain_capabilities.h`, `bhyve_utils.h`.
- Integration role: Shared contract between probe, driver init, command builder, and domain-caps formatter.
- Risks/study notes: Flag additions require synchronized updates in probe + validators + command generation.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_command.c`
- Purpose: Translates validated `virDomainDef` into `bhyve`, loader, and destroy command objects.
- Important symbols/configuration: `virBhyveProcessBuildBhyveCmd`, `virBhyveProcessBuildLoadCmd`, per-device builders (`bhyveBuild*ArgStr`), passthrough namespace args.
- Dependencies: bhyve caps, network/tap/bridge helpers, port allocator, domain/net/audio/fs abstractions.
- Integration role: Central execution plan for VM boot/run/stop tooling; enforces many runtime compatibility checks.
- Risks/study notes: Many hard constraints (single USB controller/input, strict console/audio/fs types, UEFI requirement for graphics/NUMA). Commandline pass-through can desync libvirt model from actual guest behavior.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_command.h`
- Purpose: Header for command generation entry points.
- Important symbols/configuration: `BHYVE_CONFIG_FORMAT_ARGV`, `virBhyveProcessBuildBhyveCmd`, `virBhyveProcessBuildDestroyCmd`, `virBhyveProcessBuildLoadCmd`.
- Dependencies: `domain_conf.h`, `vircommand.h`, bhyve private types.
- Integration role: Used by driver APIs (`XMLToNative`) and process lifecycle code.
- Risks/study notes: `BHYVE_CONFIG_FORMAT_ARGV` string must stay aligned with driver XML conversion handlers.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_conf.c`
- Purpose: Defines driver config object defaults, file loading, and cmdline-namespace cleanup helper.
- Important symbols/configuration: `virBhyveDriverConfigNew`, `virBhyveLoadDriverConfig`, defaults for firmware/uboot paths and bhyveload timeouts.
- Dependencies: libvirt object/class infra, `virConf` parser, `configmake` path macros.
- Integration role: Provides runtime config consumed by capabilities, firmware fill, and loader command build.
- Risks/study notes: Missing config file is non-fatal by design; invalid key types are fatal and block driver init.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_conf.h`
- Purpose: Exposes config API and bhyve XML namespace commandline data struct.
- Important symbols/configuration: `bhyveDomainCmdlineDef { num_args, args }`, load/get config APIs.
- Dependencies: bhyve connection type.
- Integration role: Shared by domain namespace parser/formatter and command builder passthrough.
- Risks/study notes: Namespace args are raw strings; correctness/safety enforced later only partially.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_device.c`
- Purpose: Assigns PCI and virtio-serial addresses for domain devices.
- Important symbols/configuration: `bhyveDomainAssignAddresses`, `bhyveDomainAssignPCIAddresses`, slot reservation heuristic for LPC at PCI slot `0x1`.
- Dependencies: `domain_addr` address allocators and iterators, bhyve private domain state.
- Integration role: Ensures stable/non-conflicting device addressing before command generation and persistence.
- Risks/study notes: Single-bus allocation assumptions; implicit LPC slot reservation may surprise explicitly packed layouts.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_device.h`
- Purpose: Header for device address assignment utilities.
- Important symbols/configuration: declarations for PCI address set creation and assignment entry points.
- Dependencies: domain/PCI headers and bhyve private types.
- Integration role: Used by parser callbacks and define/create paths.
- Risks/study notes: API expects caller to run after controller defaults are injected.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_domain.c`
- Purpose: bhyve-specific domain XML post-parse/validate/address-assignment and per-domain private data lifecycle.
- Important symbols/configuration: parser callbacks in `virBhyveDriverDomainDefParserConfig`, namespace parser/formatter for `<bhyve:commandline>`, worker thread start/stop.
- Dependencies: driver caps/config, device addressing, XML helpers, event thread infra.
- Integration role: Normalizes domain defs (implicit controllers, arm64 default loader, default video type, NMDM paths) before runtime.
- Risks/study notes: Strong policy constraints (NUMA limits, RNG source fixed to `/dev/random`, one disk per NVMe controller, hard limits on boot devices). Validation messages are key for user-facing compatibility behavior.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_domain.h`
- Purpose: Defines bhyve domain private struct and XML callback externs.
- Important symbols/configuration: `bhyveDomainObjPrivate` fields (`pciaddrs`, `mon`, `agent`, `eventThread`, timeouts).
- Dependencies: monitor, event thread, qemu-agent wrapper, domain address structures.
- Integration role: Shared state hub across driver/process/monitor paths.
- Risks/study notes: Locking discipline around `agent` and `eventThread` is critical to avoid race conditions.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_driver.c`
- Purpose: Main libvirt hypervisor/state driver implementation for bhyve lifecycle, APIs, and initialization.
- Important symbols/configuration: `bhyveStateInitialize/Cleanup`, `bhyveHypervisorDriver` vtable, `bhyveDriverGetBhyveCaps`, domain CRUD/start/stop, metadata, stats, agent hooks, domain capabilities.
- Dependencies: nearly all bhyve modules plus generic libvirt ACL/event/object/process utilities.
- Integration role: Control-plane entrypoint for `bhyve:///system`; wires XML parsing, persistence dirs, reconnect, autostart, and API surface.
- Risks/study notes: Large integration surface; failures in capability probing/config loading disable driver. Some operational limits are hardcoded (max vCPUs=16). NVRAM undefine semantics require explicit flags.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_driver.h`
- Purpose: Public driver-facing declarations for registration and capability accessors.
- Important symbols/configuration: `bhyveRegister`, `bhyveDriverGetBhyveCaps`, `bhyveDriverGetGrubCaps`, `bhyveDriverGetCapabilities`.
- Dependencies: caps and bhyve utility types.
- Integration role: Minimal cross-module API used by command/domain/process paths.
- Risks/study notes: Accessors return raw bitmasks; caller must interpret feature combinations correctly.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_firmware.c`
- Purpose: Auto-selects firmware and ensures per-domain NVRAM backing for EFI/pflash workflows.
- Important symbols/configuration: defaults `BHYVE_UEFI.fd`, `BHYVE_UEFI_VARS.fd`; `bhyveFirmwareFillDomain`; `bhyveFirmwareEnsureNVRAM`.
- Dependencies: config (`firmwareDir`, `nvramDir`), directory scanning, storage source APIs.
- Integration role: Pre-start domain preparation step; sets loader path/type/readonly and NVRAM target path.
- Risks/study notes: x86-only auto-fill path; requires raw loader format. If default firmware names missing, falls back to first non-hidden file, which may be nondeterministic across directory contents.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_firmware.h`
- Purpose: Firmware preparation API declaration.
- Important symbols/configuration: `bhyveFirmwareFillDomain`.
- Dependencies: domain definition and bhyve connection types.
- Integration role: Called from process preparation before VM start.
- Risks/study notes: Caller must invoke before NVRAM file preparation/start.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_monitor.c`
- Purpose: Watches bhyve process exit via `kqueue` and maps exit semantics to restart/stop behavior.
- Important symbols/configuration: `bhyveMonitorOpen/Close`, `bhyveMonitorSetReboot`, event handler `bhyveMonitorIO`.
- Dependencies: FreeBSD `kqueue/kevent`, domain/process modules, libvirt event handle layer.
- Integration role: Runtime lifecycle watcher that triggers `virBhyveProcessRestart` or `virBhyveProcessStop`.
- Risks/study notes: Exit-status interpretation is policy-heavy; incorrect assumptions can misclassify shutdown vs error paths.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_monitor.h`
- Purpose: Monitor object API header.
- Important symbols/configuration: opaque `bhyveMonitor`, open/close/reboot-mark functions.
- Dependencies: internal/domain types.
- Integration role: Used by process start/stop and reboot flows.
- Risks/study notes: Monitor must be closed before destroy to avoid duplicate stop handling.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_parse_command.c`
- Purpose: Parses native bhyve/loader argv text back into libvirt `virDomainDef`.
- Important symbols/configuration: unescape/split helpers, `bhyveParseBhyveCommandLine`, loader/custom-loader parsers, `bhyveParseCommandLineString`.
- Dependencies: FreeBSD `expand_number`, libvirt domain builders, caps flags for parsing context.
- Integration role: Implements `connectDomainXMLFromNative` and round-trip with command generator.
- Risks/study notes: Parser is intentionally narrow and string-shape dependent (binary paths, quoting, delimiters). Unsupported/unknown options can be dropped or treated as custom loader args.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_parse_command.h`
- Purpose: Header for native command parser entrypoint.
- Important symbols/configuration: `bhyveParseCommandLineString`.
- Dependencies: `virDomainXMLOption` and caps bitmask.
- Integration role: Consumed by driver native-to-XML conversion API.
- Risks/study notes: Output quality depends on how closely input command matches expected bhyve conventions.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_process.c`
- Purpose: VM process lifecycle management: prepare, start, stop, restart, reconnect, shutdown, agent connect.
- Important symbols/configuration: `virBhyveProcessStart/Stop/Restart/Shutdown`, `bhyvePrepareNVRAM`, hook integration (`PREPARE/START/STARTED/STOPPED/RELEASE`), network cleanup, PID/device.map/log handling.
- Dependencies: command builder, firmware module, monitor, rctl, netdev/tap/bridge, kvm process queries, hook framework.
- Integration role: Data-plane executor for all start/stop paths invoked by driver APIs/autostart/reconnect.
- Risks/study notes: Complex failure cleanup paths; correctness depends on ordered teardown (monitor, nets, ports, sockets, state files). Resource limits depend on RCTL capability and post-start pid availability.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_process.h`
- Purpose: Process lifecycle API declarations and start flag enum.
- Important symbols/configuration: `VIR_BHYVE_PROCESS_START_AUTODESTROY`, prepare/start/stop/reconnect/agent prototypes.
- Dependencies: bhyve connection/domain types.
- Integration role: Shared interface between driver and process implementation.
- Risks/study notes: Callers must respect sequencing (prepare domain/host before start).

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_rctl.c`
- Purpose: Applies and reads FreeBSD `rctl(8)` resource limits for bhyve VMs.
- Important symbols/configuration: `bhyveRctlGetMemoryHardLimit`, `bhyveRctlSetMemoryHardLimit`, `bhyveRctlSetIoLimits`, macro `BHYVE_APPLY_RCTL_RULE`.
- Dependencies: external `rctl` command invocation, string parsing helpers.
- Integration role: Used by process start and driver memory-parameter APIs for runtime/persistent limits.
- Risks/study notes: Parsing assumes specific `rctl` output rule shape and `deny=` action presence; unit conversion bytes↔KiB must remain consistent.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_rctl.h`
- Purpose: Header for rctl limit get/set helpers.
- Important symbols/configuration: memory hard limit and I/O throttle API declarations.
- Dependencies: `domain_conf.h` for `virBlkioDevice`.
- Integration role: Consumed by driver/process modules when RACCT/RCTL capability is present.
- Risks/study notes: No-op behavior is not in header contract; callers must capability-gate and handle failures.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/bhyve_utils.h`
- Purpose: Shared bhyve constants and core connection/config structs.
- Important symbols/configuration: path macros (`BHYVE_*_DIR`), `virBhyveDriverConfig`, `_bhyveConn` state fields, caps/grub bitmasks.
- Dependencies: libvirt core driver/event/object headers and build-time path macros.
- Integration role: Foundational type/header included across all bhyve modules.
- Risks/study notes: Global path macro choices determine persistence/log/runtime locations; struct field lifetime/locking discipline is central.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/libvirtd_bhyve.aug`
- Purpose: Augeas lens for parsing/editing `/etc/libvirt/bhyve.conf`.
- Important symbols/configuration: entries for `firmware_dir`, `uboot_path`, `bhyveload_timeout`, `bhyveload_timeout_kill`.
- Dependencies: Augeas `Util.stdexcl`, lens transform framework.
- Integration role: Enables config management tooling to manipulate bhyve config safely.
- Risks/study notes: Lens supports only listed keys; new config keys require lens + tests updates.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/meson.build`
- Purpose: Build wiring for bhyve driver sources, daemon, config/lens install, and test registration.
- Important symbols/configuration: `bhyve_sources`, `WITH_BHYVE` conditional static lib/module/daemon `virtbhyved`, install dirs including `.../bhyve/nvram`.
- Dependencies: `libkvm_dep`, `libutil_dep`, libvirt core deps.
- Integration role: Controls compilation/linking and packaging artifacts for bhyve support.
- Risks/study notes: Feature gating by `WITH_BHYVE`; missing deps disable build path.

### FILE: `sources/virtualization-containers/libvirt/src/bhyve/test_libvirtd_bhyve.aug.in`
- Purpose: Augeas lens test fixture validating parse of bhyve config defaults.
- Important symbols/configuration: expected parsed nodes for four supported keys.
- Dependencies: `Libvirtd_bhyve.lns` and injected `@CONFIG@`.
- Integration role: Regression test for config lens correctness.
- Risks/study notes: Test coverage is narrow (only happy-path defaults); key expansion should add cases here.

