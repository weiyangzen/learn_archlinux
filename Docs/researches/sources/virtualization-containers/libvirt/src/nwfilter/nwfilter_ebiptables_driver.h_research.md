# Research: sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_ebiptables_driver.h

Source group: `group-029621-89e44a831b7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/meson.build`
- **Purpose:** Declares build wiring for libvirt’s `nwfilter` driver sources and related daemon/service packaging.
- **Important symbols/configuration:** `nwfilter_driver_sources`; feature gate `conf.has('WITH_NWFILTER')`; static lib target `virt_driver_nwfilter_impl`; module entry `virt_driver_nwfilter`; daemon `virtnwfilterd`; install dirs under `RUNSTATEDIR/libvirt`.
- **Dependencies:** Build-time deps include `access_dep`, `libnl_dep`, `libpcap_dep`, and `src_dep`.
- **Integration role:** Registers nwfilter code into both shared driver source lists and daemon/module registries; installs service unit/socket/openrc fragments and config/runtime directories.
- **Risks:** Feature-gated build means runtime behavior differs significantly when `WITH_NWFILTER` is off; missing deps can disable/filter functionality silently at packaging time.
- **Study notes:** Start here to see which C files define the nwfilter subsystem and when `virtnwfilterd` exists.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_dhcpsnoop.c`
- **Purpose:** Implements DHCP snooping-based IP learning for VM interfaces, then applies/updates nwfilter rules using learned leases.
- **Important symbols/configuration:** Global `virNWFilterSnoopState`; per-interface `virNWFilterSnoopReq`; lease records `virNWFilterSnoopIPLease`; lease files `nwfilter.leases`/`nwfilter.ltmp`; packet limits (`DHCP_PKT_RATE`, `DHCP_PKT_BURST`, queue caps); compile-time `#ifdef WITH_LIBPCAP`.
- **Dependencies:** `libpcap` capture API; libvirt infra (`virthreadpool`, `virHash`, `virMutex`, `virCond`, `virNetDev*`, `virSocketAddr*`); nwfilter hooks (`virNWFilterInstantiateFilterLate`, `applyDHCPOnlyRules`, IP map helpers).
- **Integration role:** Called by generic instantiation when IP var is unresolved with learning mode `dhcp`; keeps lease state across reloads; installs DHCP-only pre-rules, then promotes to full instantiated rules as ACKs arrive.
- **Risks:** Complex lock/refcount/thread lifecycle (global lock + per-request lock ordering) is sensitive to deadlocks/races; lease-file append/refresh model can keep stale entries until compaction; packet flood handling can drop learning events under load; behavior hard-depends on pcap availability.
- **Study notes:** Trace lifecycle in this order: `virNWFilterDHCPSnoopReq` -> `virNWFilterDHCPSnoopThread` -> decode worker -> lease add/del -> `virNWFilterInstantiateFilterLate` -> end/shutdown (`virNWFilterDHCPSnoopEnd`, `...Shutdown`). Also compare fallback stubs in `#else /* WITH_LIBPCAP */`.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_dhcpsnoop.h`
- **Purpose:** Public API surface for DHCP snooping module.
- **Important symbols/configuration:** `virNWFilterDHCPSnoopInit`, `virNWFilterDHCPSnoopShutdown`, `virNWFilterDHCPSnoopReq`, `virNWFilterDHCPSnoopEnd`.
- **Dependencies:** Uses `virNWFilterTechDriver`, `virNWFilterBindingDef`, `virNWFilterDriverState`.
- **Integration role:** Consumed by core driver and generic tech driver to start/stop snoop subsystem and request per-interface learning.
- **Risks:** Thin interface; semantics (thread ownership, async completion, lease persistence) are hidden in C implementation and easy to misuse if call ordering changes.
- **Study notes:** Read with `nwfilter_dhcpsnoop.c` to understand required init/shutdown sequencing.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_driver.c`
- **Purpose:** Core nwfilter libvirt driver: lifecycle, API handlers, config load/save, binding operations, and reload behavior.
- **Important symbols/configuration:** Global `driver`; `driverMutex` and `driver->updateLock`; state hooks `nwfilterStateInitialize/Cleanup/Reload`; DBus firewalld signal subscriptions under `WITH_FIREWALLD`.
- **Dependencies:** nwfilter subsystems (`...IPAddrMap`, `...Learn`, `...DHCPSnoop`, `...TechDrivers`, `...ConfLayer`), virDBus, ACL checks, object lists, pidfile/state/config dirs.
- **Integration role:** Entry point registered via `nwfilterRegister`; exposes nwfilter/binding APIs to libvirt clients and coordinates subsystem startup/shutdown/rebuild.
- **Risks:** Coarse locking is intentionally used in some paths to avoid deadlocks but reduces concurrency; reload path interrupts learn/snoop flows and can transiently affect enforcement.
- **Study notes:** Focus on init order and reload order; both are critical for consistent firewall state.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_driver.h`
- **Purpose:** Minimal header exposing nwfilter driver registration.
- **Important symbols/configuration:** `int nwfilterRegister(void);`
- **Dependencies:** None beyond registration call sites.
- **Integration role:** Hook for driver registration into libvirt core.
- **Risks:** None intrinsic; correctness depends on registration sequencing elsewhere.
- **Study notes:** Mostly a linkage boundary marker.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_ebiptables_driver.c`
- **Purpose:** Technology driver that translates nwfilter rules into ebtables/iptables/ip6tables commands and applies atomic-ish chain swaps.
- **Important symbols/configuration:** Chain naming macros/prefixes; base chains (`libvirt-in`, `libvirt-out`, `libvirt-in-post`, `libvirt-host-in`); rule builders (`_iptablesCreateRuleInstance`, `ebtablesCreateRuleInstance`); apply/teardown entrypoints in `ebiptables_driver`.
- **Dependencies:** `virFirewall` transaction engine; nwfilter rule/var APIs; Linux bridge/netfilter behavior (`bridge-nf-call-iptables*` proc toggles).
- **Integration role:** Selected by generic tech driver (`EBIPTABLES_DRIVER_ID`) to enforce filters on interfaces; supports staged update (`applyNewRules`, `tearOldRules`) and special basic/DHCP/drop-all rule sets.
- **Risks:** Heavy reliance on external command behavior/output parsing; chain-name length limits can truncate/collide for long interface names; many compatibility cleanup paths suggest legacy drift and edge-case fragility.
- **Study notes:** Study update mechanics in this order: create temp chains -> populate -> link -> rollback plan -> swap/remove old; this explains failure safety model.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_ebiptables_driver.h`
- **Purpose:** Header for ebiptables tech driver definitions/constants.
- **Important symbols/configuration:** `MAX_CHAINNAME_LENGTH`, `EBIPTABLES_DRIVER_ID`, `IPTABLES_MAX_COMMENT_LENGTH`, `extern virNWFilterTechDriver ebiptables_driver`.
- **Dependencies:** `nwfilter_tech_driver.h`.
- **Integration role:** Shared constants for rule-generation limits and driver identification.
- **Risks:** Compile-time constants enforce hard limits that can surface as runtime truncation/compatibility issues.
- **Study notes:** Keep this handy when reading chain-formatting code and driver lookup by name.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_gentech_driver.c`
- **Purpose:** Generic orchestration layer: resolves filter trees, variables, learning strategies, and dispatches concrete enforcement to tech drivers.
- **Important symbols/configuration:** `filter_tech_drivers[]` registry; instantiation modes `INSTANTIATE_ALWAYS` / `INSTANTIATE_FOLLOW_NEWFILTER`; recursive expansion (`virNWFilterDefToInst`); missing-var detection; learning policy handling (`none`/`dhcp`/`any`).
- **Dependencies:** Tech driver API, DHCP snoop module, IP learning module, IP addr map, netdev validation/locking, nwfilter object/binding structures.
- **Integration role:** Central glue between XML-defined filters and backend command realization; handles update rollout (`apply new`, rollback, switch old), late instantiation, teardown, and rebuild-all.
- **Risks:** Recursive include/variable resolution is complex; unresolved-variable path can block instantiation; hardcoded preference for `ebiptables` backend limits extensibility; correctness depends on careful lock and interface-state checks.
- **Study notes:** Best path to follow is `virNWFilterInstantiateFilter` -> `...InstantiateFilterUpdate` -> `virNWFilterDoInstantiate`, then `virNWFilterBuildAll` for update transaction semantics.

## FILE: `sources/virtualization-containers/libvirt/src/nwfilter/nwfilter_gentech_driver.h`
- **Purpose:** Public interface for generic tech-driver orchestration and build/teardown operations.
- **Important symbols/configuration:** Driver init/shutdown, instantiate APIs, late instantiate, teardown, build-all, and `enum instCase`.
- **Dependencies:** `virnwfilterobj.h`, `virnwfilterbindingdef.h`.
- **Integration role:** Contract used by core nwfilter driver and other nwfilter modules.
- **Risks:** API is small but semantics are stateful; incorrect call timing (without update lock or proper subsystem init) can break rule consistency.
- **Study notes:** Read alongside `nwfilter_driver.c` to understand who owns lifecycle and locking.

