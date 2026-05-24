# Research: sources/virtualization-containers/libvirt/src/libvirt-domain-snapshot.c

Source group: `group-029577-c7f7643a7060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/libvirt-domain-snapshot.c`
- **Purpose:** Public `virDomainSnapshot*` API entrypoints: create/list/query/revert/delete/refcount snapshots.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_DOMAIN_SNAPSHOT`, `VIR_LOG_INIT("libvirt.domain-snapshot")`, heavy use of flag guards (`VIR_REQUIRE_FLAG_GOTO`, `VIR_EXCLUSIVE_FLAGS_GOTO`) for snapshot semantics.
- **Dependencies:** `datatypes.h` object layout (`snapshot->name`, `snapshot->domain`), common error/arg macros, and `conn->driver->domainSnapshot*` callbacks.
- **Integration role:** Thin API layer that validates inputs/flags, enforces read-only restrictions, then dispatches to hypervisor driver; centralizes user-visible error dispatch.
- **Risks:** Many operations are intentionally racy in legacy list-by-name APIs; complex flag combinations can fail early; behavior differences across hypervisors are explicitly expected.
- **Study notes:** Good reference for libvirt’s standard wrapper pattern and snapshot lifecycle contracts (metadata vs disk state vs runtime state).

### `sources/virtualization-containers/libvirt/src/libvirt-host.c`
- **Purpose:** Core `virConnect*`/`virNode*` host-level APIs (identity, versions, host info/capabilities, CPU/memory stats, keepalive, CPU model/baseline, node tuning/security).
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_DOMAIN`, `VIR_TYPED_PARAMS_DEBUG`, `VIR_DRV_SUPPORTS_FEATURE` feature-gating (e.g., typed-param string support).
- **Dependencies:** `datatypes.h`, `virtypedparam.h`, `viralloc.h`, driver hooks (`connect*`, `node*`), URI formatting and common error macros.
- **Integration role:** Main control-plane facade for host introspection/tuning, including compatibility fallbacks (e.g., local `LIBVIR_VERSION_NUMBER` when remote callback absent).
- **Risks:** API surface is broad; many calls require two-phase buffer sizing and careful caller memory handling; read-only checks gate mutating calls.
- **Study notes:** Contains at least one apparent bug/typo in `virNodeGetMemoryStats` error path (`virReportInvalidArg(cpuNum, ...)` uses `cpuNum` instead of `cellNum`).

### `sources/virtualization-containers/libvirt/src/libvirt-interface.c`
- **Purpose:** Public `virInterface*` APIs for host network interface discovery, XML define/undefine, activation/deactivation, and transactional change control.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_INTERFACE`; transaction APIs `virInterfaceChangeBegin/Commit/Rollback`.
- **Dependencies:** `datatypes.h`, interface driver table `conn->interfaceDriver->*`, common validation/error dispatch macros.
- **Integration role:** Exposes interface management consistently across backends while isolating driver-specific implementations.
- **Risks:** Legacy list APIs are racy; transactional semantics depend on backend support and correct Begin/Commit/Rollback usage.
- **Study notes:** Standard wrapper style; docs include minor naming typo (`virStorageInterfaceFree()` mention likely meant `virInterfaceFree()`).

### `sources/virtualization-containers/libvirt/src/libvirt-lxc.c`
- **Purpose:** LXC-specific extensions (namespace FD open/enter, security label enter, cgroup enter).
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_NONE`; conditional security support via `WITH_SELINUX` / `WITH_APPARMOR`.
- **Dependencies:** `virprocess` namespace helpers, SELinux/AppArmor APIs, `virCgroup` APIs, and LXC-capable driver callbacks.
- **Integration role:** Escape hatch for container-host integration tasks not covered by generic domain APIs.
- **Risks:** Privilege-sensitive operations; namespace/security transitions can strand process context if caller mishandles `oldfdlist`/rollback paths.
- **Study notes:** `virDomainLxcEnterNamespace` performs local process namespace switching directly (not driver-mediated), including best-effort cleanup on failure.

### `sources/virtualization-containers/libvirt/src/libvirt-lxc.pc.in`
- **Purpose:** Dummy `pkg-config` template for building language bindings against a source/build tree.
- **Important symbols/config:** `prefix/libdir/includedir/source_includedir` from `@abs_top_*@`; exports `libvirt_lxc_api` doc path.
- **Dependencies:** Build-system substitution (`@VERSION@`, absolute tree vars).
- **Integration role:** Developer/build tooling metadata, not runtime logic.
- **Risks:** Mis-set `PKG_CONFIG_PATH` or builddir/srcdir substitutions can break out-of-tree binding builds.
- **Study notes:** Intentionally minimal: `Requires:` empty, `Libs: -lvirt-lxc`, dual include paths.

### `sources/virtualization-containers/libvirt/src/libvirt-network.c`
- **Purpose:** Public `virNetwork*` and `virNetworkPort*` APIs: lifecycle, listing, XML I/O, events, DHCP leases, metadata, and per-port controls.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_NETWORK`; compatibility shim in `virNetworkUpdate` for historical swapped `command/section` argument ordering.
- **Dependencies:** `networkDriver` callbacks, UUID helpers, typed parameter helpers, feature probing via `VIR_DRV_SUPPORTS_FEATURE`.
- **Integration role:** Unified network control facade across backends, including newer port-level APIs and metadata APIs.
- **Risks:** Legacy list APIs are racy; mutable operations require writable connection; backward-compat code path in `virNetworkUpdate` is subtle and driver-feature dependent.
- **Study notes:** Good example of API evolution without breaking old daemons (feature-detected argument order correction).

### `sources/virtualization-containers/libvirt/src/libvirt-nodedev.c`
- **Purpose:** Public node device APIs: enumerate/lookup/introspect, detach/reattach/reset, create/define/update lifecycle, autostart, and events.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_NODEDEV`; both legacy `virNodeDeviceDettach` (typo-preserved API name) and newer `virNodeDeviceDetachFlags`.
- **Dependencies:** `nodeDeviceDriver` callbacks, generic `conn->driver` for some detach/reset paths, UUID/validation helpers.
- **Integration role:** Bridge between libvirt clients and host device management (PCI passthrough, vHBA/mdev workflows).
- **Risks:** Device detach/reset operations are disruptive and privilege-sensitive; mixed callback tables (`conn->driver` vs `conn->nodeDeviceDriver`) increase maintenance complexity.
- **Study notes:** Includes modern persistent-device lifecycle (`DefineXML/Undefine/Create/Update`) added long after original transient APIs.

### `sources/virtualization-containers/libvirt/src/libvirt-nwfilter.c`
- **Purpose:** Public NWFilter and NWFilterBinding APIs: list/lookup/define/undefine/filter XML + runtime binding management.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_NWFILTER`; separation of filter definition objects vs binding objects.
- **Dependencies:** `nwfilterDriver` callback table, UUID helpers, common object refcount/error macros.
- **Integration role:** Exposes host/guest network filtering policy management and live binding mutation through a stable client API.
- **Risks:** Deleting or redefining filters/bindings can impact running guest traffic immediately; legacy list APIs remain racy.
- **Study notes:** Binding APIs (`...BindingCreateXML/Delete`) are designed for live guest port filter changes without reboot.

### `sources/virtualization-containers/libvirt/src/libvirt-qemu.c`
- **Purpose:** QEMU-specific extension APIs: monitor command execution, FD-passing monitor commands, attach external QEMU, guest-agent command, monitor event registration.
- **Important symbols/config:** `VIR_FROM_THIS VIR_FROM_NONE`; monitor flags include HMP/QMP translation; timeout semantics for agent command (`-2/-1/0/+`).
- **Dependencies:** Generic driver table’s QEMU-specific callbacks (`domainQemu*`, `connectDomainQemuMonitorEvent*`), feature probe for FD passing.
- **Integration role:** Advanced/vendor-specific control surface when generic libvirt APIs are insufficient.
- **Risks:** Explicitly unsafe if commands mutate libvirt-tracked state; monitor passthrough can desynchronize daemon state; requires write access.
- **Study notes:** `virDomainQemuMonitorCommandWithFiles` gates FD passing via `VIR_DRV_FEATURE_FD_PASSING`, showing capability-aware extension design.

### `sources/virtualization-containers/libvirt/src/libvirt-qemu.pc.in`
- **Purpose:** Dummy `pkg-config` template for `libvirt-qemu` consumers in source-tree builds.
- **Important symbols/config:** Builddir/srcdir substitutions; exports `libvirt_qemu_api` doc XML path.
- **Dependencies:** Autotools/CMake substitution variables (`@abs_top_builddir@`, `@VERSION@`).
- **Integration role:** Build-time integration metadata for bindings/tools linking `-lvirt-qemu`.
- **Risks:** Wrong path substitution breaks local development/linking discovery.
- **Study notes:** Mirrors `libvirt-lxc.pc.in` structure; deliberately sparse with no extra `Requires`.

