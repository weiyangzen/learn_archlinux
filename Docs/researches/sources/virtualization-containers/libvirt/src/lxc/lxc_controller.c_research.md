# Research: sources/virtualization-containers/libvirt/src/lxc/lxc_controller.c

Source group: `group-029615-a8e59b126b25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/lxc/libvirtd_lxc.aug`
- **Purpose:** Augeas lens for `/etc/libvirt/lxc.conf`; defines parse/serialize rules for LXC driver config.
- **Important symbols/config:** `log_entry` supports only `log_with_libvirtd`, `security_driver`, `security_default_confined`, `security_require_confined`; `str_val` requires quoted strings; booleans are `0|1`.
- **Dependencies:** Augeas primitives (`transform`, `incl`, `Util.stdexcl`, `counter`, `store`, `del`).
- **Integration role:** Enables config management tools to edit LXC config safely while preserving comments/empty lines.
- **Risks:** Strict grammar may reject unexpected formatting or unknown keys; string values must be quoted; array grammar exists but is not used by current `entry`.
- **Study notes:** Keep this in sync with `virLXCLoadDriverConfig()` key set in `lxc_conf.c`.

## `sources/virtualization-containers/libvirt/src/lxc/lxc.conf`
- **Purpose:** Sample/default config for libvirt LXC driver behavior.
- **Important symbols/config:** Documents `log_with_libvirtd`, `security_driver`, `security_default_confined`, `security_require_confined`.
- **Dependencies:** Parsed by `virConf` via `virLXCLoadDriverConfig()`.
- **Integration role:** Operator-facing control over logging and confinement defaults.
- **Risks:** Misconfiguring confinement flags can unintentionally allow unconfined guests; comments imply defaults are used when options absent.
- **Study notes:** This file is documentation + optional overrides, not a full mandatory config.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_cgroup.c`
- **Purpose:** LXC cgroup setup and memory stats helpers.
- **Important symbols/config:** `virLXCCgroupCreate`, `virLXCCgroupSetup`, `virLXCCgroupSetupDeviceACL`, `virLXCCgroupGetMeminfo`; device policy constants from `lxc_container.h`.
- **Dependencies:** `virCgroup*` APIs, domain tuning structures (`cputune`, `blkio`, `mem`, NUMA), USB device iteration, storage source helpers.
- **Integration role:** Called by controller after container PID exists to apply CPU/cpuset/memory/blkio/device rules and expose meminfo.
- **Risks:** Device ACL is security-critical and easy to regress; capability-driven `mknod` allowance changes attack surface; hostdev/disk path handling must stay strict.
- **Study notes:** Read `virLXCCgroupSetup()` call order and how `virLXCControllerSetupCgroupLimits()` feeds NUMA nodesets.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_cgroup.h`
- **Purpose:** Public interface for LXC cgroup operations and memory stats struct.
- **Important symbols/config:** `struct virLXCMeminfo`; setup/create APIs; USB cgroup callback hooks.
- **Dependencies:** `vircgroup.h`, `domain_conf.h`, `virusb.h`.
- **Integration role:** Shared contract between controller/container code and cgroup implementation.
- **Risks:** ABI-like struct/layout coupling; field semantic changes affect monitoring consumers.
- **Study notes:** Pair with `virLXCCgroupGetMeminfo()` implementation for exact field source.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_conf.c`
- **Purpose:** Driver config lifecycle and capability construction for libvirt LXC.
- **Important symbols/config:** `virLXCDriverCapsInit`, `virLXCDriverGetCapabilities`, `virLXCDriverConfigNew`, `virLXCLoadDriverConfig`, `lxcDomainXMLConfInit`.
- **Dependencies:** capability subsystem (`virCapabilities*`), security manager labels/model/DOI, `virConf` parser, host UUID/power/NUMA/page probes.
- **Integration role:** Initializes driver-global behavior and XML parser callbacks used by controller/daemon.
- **Risks:** Capability probing failures can partially degrade behavior; mismatch between conf keys and lens/docs causes silent operator confusion.
- **Study notes:** Note lock usage pattern in `virLXCDriverGetCapabilities()` (`refresh` outside and inside lock).

## `sources/virtualization-containers/libvirt/src/lxc/lxc_conf.h`
- **Purpose:** Core LXC driver structs/macros and config/caps API declarations.
- **Important symbols/config:** `virLXCDriverConfig`, `virLXCDriver`; path macros (`LXC_CONFIG_DIR`, `LXC_STATE_DIR`, `LXC_LOG_DIR`, `LXC_AUTOSTART_DIR`).
- **Dependencies:** broad driver subsystems (security manager, hostdev, events, sysinfo, inhibitor, threading).
- **Integration role:** Central header tying LXC driver state across modules.
- **Risks:** Shared mutable state (`driver->config`, `driver->caps`) depends on documented locking discipline.
- **Study notes:** Use comments in struct as concurrency contract when tracing bugs.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_container.c`
- **Purpose:** Child/container-side setup: namespaces, rootfs pivot, mounts, devices, capabilities, and `init` exec.
- **Important symbols/config:** `lxcContainerStart`, `lxcContainerChild`, `lxcContainerSetupPivotRoot`, `lxcContainerMount*`, `lxcContainerSetupFDs`, `lxcContainerDropCapabilities`, handshake helpers.
- **Dependencies:** Linux syscalls (`clone`, `mount`, `pivot_root`, `sethostname`, `setsid`), optional `cap-ng`/`blkid`/SELinux/FUSE, libvirt net/file/security/cgroup helpers.
- **Integration role:** Executes inside cloned process after controller preps resources; turns domain definition into running container init process.
- **Risks:** Very high complexity in mount/namespace transitions; ordering bugs can break isolation; FD remapping/close-all logic is fragile; userns/netns combinations are subtle.
- **Study notes:** Trace critical sequence in `lxcContainerChild()` and handshake points with controller before modifying behavior.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_container.h`
- **Purpose:** Exported constants and APIs for container bootstrap logic.
- **Important symbols/config:** device major/minor constants (`LXC_DEV_*`), start/handshake/chown/basic-mount helpers.
- **Dependencies:** `lxc_domain.h`, security manager header.
- **Integration role:** Shared by controller and cgroup code for consistent device policy and startup calls.
- **Risks:** Constant drift would break device ACL or `/dev` population expectations.
- **Study notes:** Keep constants aligned with actual `/dev` creation in controller and ACL in cgroup.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_controller.c`
- **Purpose:** Parent/controller process (`libvirt_lxc`) orchestrating setup, IPC, monitor server, cgroups, consoles, and lifecycle events.
- **Important symbols/config:** `virLXCController`/`virLXCControllerConsole` structs; `virLXCControllerRun`; `main`; handshake/control socketpairs; RPC event senders.
- **Dependencies:** net daemon/RPC stack, cgroup setup (`virLXCCgroup*`), security labels, veth/netdev, loop/NBD helpers, FUSE, epoll, signal handling.
- **Integration role:** Glue between libvirtd and container child; performs privileged host-side prep then supervises runtime.
- **Risks:** Multi-phase handshake can deadlock if sequence changes; cleanup paths are long and error-prone; EPOLL/PTY relay edge cases can stall consoles; privilege dropping timing is security-sensitive.
- **Study notes:** Best entrypoint is `virLXCControllerRun()` ordered pipeline, then `virLXCControllerMain()` for steady-state IO/event loop.

## `sources/virtualization-containers/libvirt/src/lxc/lxc_domain.c`
- **Purpose:** LXC domain-specific XML/private-data handling and helper operations.
- **Important symbols/config:** namespace enums and XML namespace (`http://libvirt.org/schemas/domain/lxc/1.0`), parser/formatter callbacks, private data callbacks, `virLXCDomainGetMachineName`, `virLXCDomainSetRunlevel`.
- **Dependencies:** domain parser framework, systemd machine naming, initctl FIFOs, mount-namespace execution helper.
- **Integration role:** Extends generic domain model with LXC namespace semantics and runtime metadata (`init pid`).
- **Risks:** Namespace XML parse errors directly reject domain configs; runlevel logic must avoid touching host initctl FIFOs (device/inode checks are safety-critical).
- **Study notes:** Inspect callback registration path from `lxc_conf.c` (`virLXCDriverDomainDefParserConfig`, `virLXCDriverDomainXMLNamespace`).

## `sources/virtualization-containers/libvirt/src/lxc/lxc_domain.h`
- **Purpose:** Declarations for LXC domain enums, private state, parser hooks, and helper APIs.
- **Important symbols/config:** `virLXCDomainNamespace*` enums; `lxcDomainDef`; `virLXCDomainObjPrivate` (includes `monitor`, `initpid`, `cgroup`, `machineName`).
- **Dependencies:** cgroup, monitor, driver config, enum/job infrastructure.
- **Integration role:** Shared type contract for domain runtime state across LXC modules.
- **Risks:** Private struct fields are coordination points for monitor/cgroup lifecycle; inconsistent updates can create stale state.
- **Study notes:** Use this header as the map of LXC-specific state attached to generic `virDomainObj`.

