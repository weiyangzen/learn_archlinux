# Research: sources/virtualization-containers/libvirt/src/util/virlockspace.c

Source group: `group-029659-a8ef066b0d9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/util/virkmod.c`
- **Purpose:** Thin wrapper around `modprobe`/`rmmod` for module load/unload and prohibition checks.
- **Key symbols/config:** `doModprobe()`, `doRmmod()`, `virKModLoad()`, `virKModUnload()`, `virKModIsProhibited()`. Uses `modprobe -b` (honor blacklist), `modprobe -c` (dump config), and `rmmod` (non-recursive unload).
- **Dependencies:** `virCommand` process API, GLib auto cleanup helpers.
- **Integration role:** Used by higher-level device flows (e.g., driver/module probing) to report actionable module-load failures.
- **Risks:** `virKModIsProhibited()` does substring search over full `modprobe -c` output (format-sensitive). The `for (i = 0; i < drvmatch[i]; i++)` loop is unusual and should be reviewed for correctness/readability.

## `sources/virtualization-containers/libvirt/src/util/virkmod.h`
- **Purpose:** Public utility interface for kernel module operations.
- **Key symbols:** `virKModLoad`, `virKModUnload`, `virKModIsProhibited`; non-null argument annotations.
- **Integration role:** Shared header for callers needing module lifecycle/prohibition checks.
- **Study note:** Return contract is string error buffer on failure, `NULL` on success for load/unload.

## `sources/virtualization-containers/libvirt/src/util/virlease.c`
- **Purpose:** Read/update/print dnsmasq lease state stored as JSON and convert to dnsmasq leasefile text format.
- **Key symbols/config:** `VIR_NETWORK_DHCP_LEASE_FILE_SIZE_MAX` (32 MiB), `virLeaseReadCustomLeaseFile`, `virLeasePrintLeases`, `virLeaseNew`.
- **Dependencies:** `virFileReadAll`, `virJSONValue*`, `virTrimSpaces`, env vars (`DNSMASQ_LEASE_EXPIRES`, `DNSMASQ_OLD_HOSTNAME`), `virReportError`.
- **Integration role:** Bridges libvirt-managed lease metadata and dnsmasq helper protocol (`init` output format, IPv4/IPv6 handling, `server-duid` migration).
- **Risks:** Invalid JSON may trigger rewrite behavior; lease parsing assumes required keys; mixed IPv4/IPv6 logic depends on `ip-address` string containing `:`.

## `sources/virtualization-containers/libvirt/src/util/virlease.h`
- **Purpose:** API for lease-file read/print/create utilities.
- **Key symbols:** `virLeaseReadCustomLeaseFile`, `virLeasePrintLeases`, `virLeaseNew`.
- **Integration role:** Consumed by network/dnsmasq helper paths.
- **Study note:** API is JSON-centric (`virJSONValue` arrays/objects), not raw text-centric.

## `sources/virtualization-containers/libvirt/src/util/virlockspace.c`
- **Purpose:** File-backed lockspace manager with per-resource ownership tracking and restart serialization.
- **Key symbols/config:** `virLockSpace`, `virLockSpaceResource`, acquire flags (`SHARED`, `AUTOCREATE`), JSON restart helpers `virLockSpacePreExecRestart`/`virLockSpaceNewPostExecRestart`.
- **Dependencies:** `virfile` (locking/touch), `virhash`, `virthread` mutex guard, `virjson`.
- **Integration role:** Provides cross-process resource coordination; supports shared ownership and owner-based bulk release.
- **Risks:** Autocreate cleanup/unlink semantics are subtle (shared lock upgrade before delete); fd/lock state restoration across exec must remain consistent; owner list integrity is critical.

## `sources/virtualization-containers/libvirt/src/util/virlockspace.h`
- **Purpose:** Public lockspace API and acquire flag definitions.
- **Key symbols:** create/delete resource, acquire/release single or by owner, restart serialization methods.
- **Integration role:** Used by components needing lightweight file lock orchestration.
- **Study note:** `owner` is `pid_t` tracked per lock holder; shared mode allows multiple owners.

## `sources/virtualization-containers/libvirt/src/util/virlog.c`
- **Purpose:** Internal logging core: priorities, filters, outputs, formatting, runtime config parsing, backends (`stderr`, `file`, `syslog`, `journald`).
- **Key symbols/config:** `virLogDefaultPriority`, filter/output lists, `virLogVMessage`, `virLogSetDefaultOutput`, env parsing (`LIBVIRT_DEBUG`, `LIBVIRT_LOG_FILTERS`, `LIBVIRT_LOG_OUTPUTS`), log regex detection.
- **Dependencies:** GLib (`GRegex`, patterns, strings), threading mutex, file/syslog/journald sockets, `virtime`, `virbuffer`.
- **Integration role:** Central cross-module logging path used by `VIR_DEBUG/INFO/WARN/ERROR` macros via `virLogMessage`.
- **Risks:** Intentional unlocked reads in hot path may transiently drop/emit messages during concurrent reconfiguration; backend availability is platform/build dependent; journald large-message fallback uses tmpfs temp file.

## `sources/virtualization-containers/libvirt/src/util/virlog.h`
- **Purpose:** Logging types/macros/public utility API for internal consumers.
- **Key symbols:** `virLogPriority`, `virLogDestination`, `virLogSource`, `VIR_LOG_INIT`, `VIR_DEBUG/...` macros, metadata/output/filter APIs.
- **Integration role:** Contract between modules and logging core; every module declares its source via `VIR_LOG_INIT("...")`.
- **Study note:** Priority values are 1..4 (`DEBUG`..`ERROR`), default is `WARN`.

## `sources/virtualization-containers/libvirt/src/util/virmacaddr.c`
- **Purpose:** Core MAC parsing/formatting/comparison/generation utilities.
- **Key symbols:** `virMacAddrParse`, `virMacAddrFormat`, `virMacAddrParseHex`, `virMacAddrGenerate`, multicast/unicast/broadcast checks.
- **Dependencies:** GLib char helpers, `virrandom`.
- **Integration role:** Used broadly by network, device, and config persistence code.
- **Risks:** `virMacAddrCompare` compares textual forms with normalization rules (leading-zero/case behavior) that differ from binary compare; callers must choose appropriate comparator.

## `sources/virtualization-containers/libvirt/src/util/virmacaddr.h`
- **Purpose:** MAC address type/constants/API declarations.
- **Key symbols/config:** `VIR_MAC_BUFLEN=6`, `VIR_MAC_STRING_BUFLEN=18`, `G_STATIC_ASSERT(sizeof(virMacAddr)==6)`.
- **Integration role:** Shared struct ABI for packet overlays and interface utilities.
- **Study note:** Some functions are `ATTRIBUTE_MOCKABLE` for tests (e.g., generator).

## `sources/virtualization-containers/libvirt/src/util/virmacmap.c`
- **Purpose:** In-memory + on-disk JSON mapping of domain name -> list of MAC strings.
- **Key symbols/config:** `virMacMap` (lockable object), `VIR_MAC_MAP_FILE_SIZE_MAX` (32 MiB), load/dump/write helpers, sorted dump via `virHashForEachSorted`.
- **Dependencies:** `virobject` locking, `virjson`, `virfile`, `virhash`.
- **Integration role:** Persistent state helper for dnsmasq/network tracking.
- **Risks:** `virMacMapLookup` returns internal list pointer (documented as invalidatable); duplicate domain entries in file are hard-fail.

## `sources/virtualization-containers/libvirt/src/util/virmacmap.h`
- **Purpose:** Public API for MAC map creation/mutation/lookup/persistence.
- **Key symbols:** `virMacMapFileName`, `virMacMapNew`, add/remove/lookup/write/dump.
- **Integration role:** Consumable state manager for network subsystems.
- **Study note:** Lifetime is reference-counted (`virObjectUnref` autoptr cleanup).

## `sources/virtualization-containers/libvirt/src/util/virmdev.c`
- **Purpose:** Utility layer for mediated device (mdev) discovery, validation, ownership tracking, and type attribute reads.
- **Key symbols/config:** `MDEV_SYSFS_DEVICES`, enum mapping `virMediatedDeviceModelType`, device/list structs, Linux-gated sysfs readers (`device_api`, `iommu_group`, `mdev_supported_types`).
- **Dependencies:** `virfile`, `virstring`, `viralloc`, `virobject` lockable list, `virDir*` directory helpers.
- **Integration role:** Supports hostdev/mdev assignment logic and conflict detection (`used_by` driver/domain metadata).
- **Risks:** Strong Linux/sysfs dependency; rollback logic in `virMediatedDeviceListMarkDevices` is correctness-critical; non-Linux stubs return errors.

## `sources/virtualization-containers/libvirt/src/util/virmdev.h`
- **Purpose:** Public types/APIs for mdev operations.
- **Key symbols:** device/list/type/config structs and helpers, list management, sysfs/type enumeration.
- **Integration role:** Header contract for drivers managing mediated devices.
- **Risks/study note:** `virMediatedDeviceIsUsed` is declared twice (harmless but noisy; worth cleanup).

## `sources/virtualization-containers/libvirt/src/util/virmodule.c`
- **Purpose:** Runtime module loader wrapper (`dlopen` + required registration symbol call).
- **Key symbols/config:** `virModuleLoad(path, regfunc, required)`, `RTLD_NOW|RTLD_GLOBAL` (+`RTLD_NODELETE` if present), `virUpdateSelfLastChanged`.
- **Dependencies:** `dlfcn` (build-gated), `virfile`, `virerror`, `virlog`.
- **Integration role:** Enables optional extension modules with explicit registration hook.
- **Risks:** Module remains loaded by design (thread-safety of unload); error quality depends on module registration function reporting correctly.

## `sources/virtualization-containers/libvirt/src/util/virmodule.h`
- **Purpose:** Minimal declaration for module loading entrypoint.
- **Key symbols:** `virModuleLoad`.
- **Integration role:** Used by components that conditionally load plugin-like modules.
- **Study note:** Return tri-state is important: success `0`, missing optional module `1`, error `-1`.

## `sources/virtualization-containers/libvirt/src/util/virnetdev.c`
- **Purpose:** Large cross-platform network device control layer (ioctl/netlink/sysfs/ethtool helpers, SR-IOV VF config/state, multicast tables, naming, feature discovery).
- **Key symbols/config:**  
  - Core device ops: `virNetDevExists`, `Set/GetMAC`, `Set/GetMTU`, flags (`online/promisc/multicast`), rename, namespace move.  
  - SR-IOV/VF: `virNetDevSetVfMac/Vlan/Config`, `SaveNetConfig/ReadNetConfig/SetNetConfig`, VF stats parsing from netlink.  
  - Feature probing: ethtool legacy + `ETHTOOL_GFEATURES`, RDMA detection via sysfs resource matching, switchdev via devlink family query.  
  - Generated names: `virNetDevReserveName`, `virNetDevGenerateName` with mutex-protected counters.
- **Dependencies:** `virnetlink`, `virpci`, `virmacaddr`, `virjson`, `virfile`, ioctl constants and Linux headers, optional `libnl`.
- **Integration role:** Foundational utility used by bridge/macvtap/hostdev/network drivers for both runtime network setup and reversible state persistence.
- **Risks:** Heavy compile-time/platform branching (`ENOSYS` fallbacks); VF rebind/retry paths are timing-sensitive; persisted net config supports legacy + JSON formats (migration complexity); many kernel-driver-specific behaviors are handled via best-effort heuristics.

## `sources/virtualization-containers/libvirt/src/util/virnetdev.h`
- **Purpose:** Public API/types for network device utilities and feature/state structures.
- **Key symbols/config:** enums for RX filter mode, link state, feature bitmap; structs (`virNetDevRxFilter`, `virNetDevIfLink`, `virNetDevCoalesce`, name-generation state); sysfs constants.
- **Integration role:** Primary interface layer consumed by higher network/device modules.
- **Study note:** Many APIs are marked `ATTRIBUTE_MOCKABLE`, indicating high test coupling and abstraction boundary importance.

