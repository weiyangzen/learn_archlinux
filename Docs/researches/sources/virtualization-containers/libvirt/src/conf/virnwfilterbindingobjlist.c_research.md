# Research: sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingobjlist.c

Source group: `group-029593-f115a408133c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virdomainobjlist.c`
- **Purpose:** Core in-memory registry for `virDomainObj`, with fast lookup by UUID and name, plus load/list/export helpers.
- **Important symbols/config:** `_virDomainObjList` (`objs`, `objsName`), add flags `VIR_DOMAIN_OBJ_LIST_ADD_LIVE` / `...ADD_CHECK_LIVE`, `removing` guard, `virDomainObjMatchFilter`.
- **Dependencies:** `virObjectRWLockable` + per-object locks, `virHash*`, domain XML parse/load helpers, snapshot/checkpoint list APIs for filtering.
- **Integration role:** Backing store for domain lifecycle APIs (define/start/rename/remove), startup config/status loading, and `listAllDomains` style filtered exports.
- **Risks:** Concurrency is lock-order sensitive (list lock vs object lock); refcount semantics are subtle (same object in two hash tables); filters that query snapshots/checkpoints can be non-trivial cost during large listings.
- **Study notes:** Callers must use `virDomainObjEndAPI` on found/added objects; rename/remove paths intentionally drop/reacquire locks to preserve global lock ordering.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virdomainobjlist.h`
- **Purpose:** Public interface for domain object-list operations and filter macro groups.
- **Important symbols/config:** Find/Add/Rename/Remove APIs, iterator/export/convert APIs, filter bitmask groups (`...FILTERS_ACTIVE`, `...FILTERS_ALL`, etc.).
- **Dependencies:** `domain_conf.h` types (`virDomainObj`, `virDomainDef`, ACL filter callbacks, connect/domain pointers).
- **Integration role:** Contract consumed by drivers and higher-level API handlers for domain inventory and filtered listing.
- **Risks/study:** Many APIs assume caller follows lock/ref ownership conventions documented in `.c`; misuse can produce races/leaks.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virdomainsnapshotobjlist.c`
- **Purpose:** Snapshot-object list implementation built on generic `virDomainMomentObjList`.
- **Important symbols/config:** `virDomainSnapshotAssignDef`, `virDomainSnapshotReplaceDef`, `virDomainSnapshotFilter`, flag translation in `virDomainSnapshotObjListGetNames`.
- **Dependencies:** `snapshot_conf.h`, moment-list APIs, `virGetDomainSnapshot` object creation.
- **Integration role:** Domain snapshot tree management (relations/current snapshot/listing/filtering) and export of snapshot handles.
- **Risks:** Flag normalization is easy to misuse; redefining snapshots preserves embedded domain def via pointer stealing; relation consistency depends on explicit `UpdateRelations`/cycle checks.
- **Study notes:** Most logic delegates to moment-list primitives; this layer mainly maps snapshot-specific flags and state semantics.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virdomainsnapshotobjlist.h`
- **Purpose:** Snapshot list API and snapshot-specific filter macros.
- **Important symbols/config:** `VIR_DOMAIN_SNAPSHOT_FILTERS_*`, relation helpers, `virDomainListSnapshots`, inline cast helper `virDomainSnapshotObjGetDef`.
- **Dependencies:** `virdomainmomentobjlist.h`, libvirt snapshot/domain pointer types.
- **Integration role:** Stable typed facade over generic “moment” infrastructure.
- **Risks/study:** Inline cast assumes `obj->def` is actually `virDomainSnapshotDef`; callers must keep object typing consistent.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virinterfaceobj.c`
- **Purpose:** Lockable interface object/list management keyed by interface name, with active-state tracking and export helpers.
- **Important symbols/config:** `_virInterfaceObj` (`active`, `def`), `_virInterfaceObjList` (`objsName`), assign/clone/remove/list/export paths.
- **Dependencies:** `interface_conf` parse/format APIs, `virHash*`, lockable/object infrastructure, `virGetInterface`.
- **Integration role:** Backend store for host network-interface APIs (lookup/count/list/export, MAC matching).
- **Risks:** Clone path does format+parse roundtrip (cost and failure points); lock/relock remove patterns require strict API discipline.
- **Study notes:** `virInterfaceObjEndAPI` follows the common unlock+unref contract used across conf object managers.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virinterfaceobj.h`
- **Purpose:** Interface object/list API surface.
- **Important symbols/config:** find/assign/remove/clone/export/list signatures, ACL-like `virInterfaceObjListFilter`.
- **Dependencies:** `internal.h` and interface-related datatypes.
- **Integration role:** Used by interface drivers and API wrappers to expose `virInterfacePtr` arrays and name lists.
- **Risks/study:** Caller ownership rules (locked/ref’d objects) are implicit in naming (`EndAPI`) and implementation behavior.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnetworkobj.c`
- **Purpose:** Comprehensive network object lifecycle manager (runtime + persistent config, metadata, ports, state/config load/save, listing/export/filtering).
- **Important symbols/config:** `_virNetworkObj` fields (`def/newDef`, `active/persistent/autostart`, `classIdMap`, `floor_sum`, `taint`, `fwRemoval`, `macmap`, `ports`), update flags resolution helpers, port status helpers.
- **Dependencies:** `network_conf`, firewall/macmap/bitmap/xml utilities, `virnetworkportdef`, `virHash*`, object locks/RW locks.
- **Integration role:** Core backing for virtual network APIs including define/start/update/metadata, persistence, and network-port attachment bookkeeping.
- **Risks:** Live vs config (`def` vs `newDef`) transitions are complex; incorrect flag handling can target wrong definition; state/load logic mutates config (UUID/MAC generation) and persists it; port add/delete must keep disk/hash consistency.
- **Study notes:** `virNetworkObjUpdateModificationImpact`, `virNetworkObjGetDefs`, and `virNetworkObjGetOneDef*` are key to understanding update semantics.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnetworkobj.h`
- **Purpose:** Public declarations for network object/list, port operations, update/list/export helpers, metadata APIs.
- **Important symbols/config:** accessors/mutators, assign/update/transient helpers, port iteration/export callbacks, list filter callback typedefs.
- **Dependencies:** `network_conf.h`, `virnetworkportdef.h`, `virfirewall.h`.
- **Integration role:** Primary contract consumed by network driver codepaths and API entrypoints.
- **Risks/study:** APIs assume proper lock/ref context from callers; update flags determine whether live or persistent defs are touched.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnetworkportdef.c`
- **Purpose:** XML parse/format/persist/delete for network-port definitions.
- **Important symbols/config:** `virNetworkPortPlugType` enum mapping, parser for required owner/UUID/MAC/filtering options, plug variants (`network/bridge/direct/hostdev-pci`), status save/delete by UUID filename.
- **Dependencies:** XML/xpath helpers, netdev bandwidth/vlan/vport helpers, PCI/hostdev helpers, `network_conf` option parsing.
- **Integration role:** Serialization layer used by `virnetworkobj` port load/save and API-facing port definition handling.
- **Risks:** Validation is partly deferred (e.g., bandwidth floor accept-then-validate at use time); plug-type-specific required attributes are strict and fail-fast.
- **Study notes:** `virNetworkPortDefFormatBuf` is canonical output shape; `virNetworkPortDefParse` can optionally RNG-validate.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnetworkportdef.h`
- **Purpose:** Network-port definition schema and related parse/format/persistence API.
- **Important symbols/config:** `_virNetworkPortDef` fields (owner, MAC, bandwidth/VLAN, isolation, trustGuestRxFilters, plug union), enum `virNetworkPortPlugType`.
- **Dependencies:** device/netdev/PCI/XML support headers.
- **Integration role:** Shared struct contract between parsers, network objects, and port API layers.
- **Risks/study:** Union member validity is controlled by `plugtype`; consumers must branch correctly before accessing union fields.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnodedeviceobj.c`
- **Purpose:** Node-device object/list management, capability-based search/filter/export, and update-impact resolution.
- **Important symbols/config:** `_virNodeDeviceObj` state (`def`, `active/persistent/autostart`, `skipUpdateCaps`), find-by predicates (sysfs, WWNs, fabric WWN, mediated UUID), capability matcher `virNodeDeviceObjHasCap`.
- **Dependencies:** `node_device_conf` capability APIs, `virHash*`, lockable object infra, `virGetNodeDevice`.
- **Integration role:** Backend inventory for node device driver and list-all/filter APIs; includes NPIV parent-host discovery helpers.
- **Risks:** Capability refresh in match path (`virNodeDeviceUpdateCaps`) can fail and impacts listing behavior; many search predicates depend on up-to-date caps.
- **Study notes:** `virNodeDeviceObjUpdateModificationImpact` mirrors live/config flag-resolution patterns seen in network/domain layers.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnodedeviceobj.h`
- **Purpose:** Node-device object/list API and driver-state definition.
- **Important symbols/config:** `virNodeDeviceDriverState` (mutex/cond/init state, dirs, device list, event state), lookup/assign/remove/export/update-impact APIs.
- **Dependencies:** `node_device_conf.h`, threading/event headers.
- **Integration role:** Glue between generic object management and node-device driver runtime.
- **Risks/study:** Driver state mixes synchronization primitives and shared lists; init/lock discipline is critical.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingdef.c`
- **Purpose:** XML definition handling for network-filter bindings.
- **Important symbols/config:** parse/copy/free/format of owner identity, port/link device names, MAC, filter name, parameter hash.
- **Dependencies:** `nwfilter_params` helpers for parameter hash parse/format/copy, UUID/MAC/XML helpers.
- **Integration role:** Data model used by binding object and binding list persistence/export.
- **Risks:** Required-field parser failures are strict; incorrect filter parameter parsing prevents binding instantiation.
- **Study notes:** `virNWFilterBindingDefCopy` deep-copies parameter hash via `virNWFilterHashTablePutAll`.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingdef.h`
- **Purpose:** Binding definition struct and parser/formatter API.
- **Important symbols/config:** `_virNWFilterBindingDef` fields and cleanup macro.
- **Dependencies:** MAC/hash/buffer/XML utility headers.
- **Integration role:** Shared type contract across nwfilter binding object/list modules.
- **Risks/study:** `filterparams` ownership is hash-table based; consumers must respect deep-copy/free semantics.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingobj.c`
- **Purpose:** Lockable runtime object wrapper for a single nwfilter binding, including on-disk status I/O.
- **Important symbols/config:** `_virNWFilterBindingObj` (`removing`, `def`), save/delete/parse/format with `<filterbindingstatus>` envelope.
- **Dependencies:** binding-def module, XML and filesystem helpers, lockable object class infra.
- **Integration role:** Unit object managed by `virnwfilterbindingobjlist` and exposed to client handles.
- **Risks:** `removing` flag must be honored by list lookup/export to avoid returning transiently deleted bindings.
- **Study notes:** `virNWFilterBindingObjEndAPI` matches standard libvirt object API teardown pattern.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingobj.h`
- **Purpose:** API for binding-object lifecycle, definition access, persistence, and status serialization.
- **Important symbols/config:** getter/setter/steal-def, removing flag accessors, parse/save/delete helpers.
- **Dependencies:** binding-def + object headers.
- **Integration role:** External-facing contract for nwfilter binding list/driver operations.
- **Risks/study:** Callers must distinguish replacing def vs stealing def to avoid double-free/lost ownership.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingobjlist.c`
- **Purpose:** RW-locked list manager for nwfilter binding objects keyed by port device name.
- **Important symbols/config:** add/find/remove/load/export pipelines, `virNWFilterBindingObjListFilter` for ACL filtering, `removing`-aware filtering.
- **Dependencies:** binding object APIs, `virHash*`, directory iteration/file helpers, `virGetNWFilterBinding`.
- **Integration role:** Bulk operations for startup status load and `listAllNWFilterBindings`-style exports.
- **Risks:** Locking + `EndAPI` discipline is crucial during collect/filter; load-all intentionally continues on malformed entries, so partial state is possible.
- **Study notes:** Add path rejects duplicates and “already being removed” states explicitly.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterbindingobjlist.h`
- **Purpose:** Public API for binding list creation, CRUD-like lookup/add/remove, iteration, and export.
- **Important symbols/config:** iterator and ACL filter callback typedefs.
- **Dependencies:** `virnwfilterbindingobj.h`.
- **Integration role:** Used by nwfilter driver state and API handlers.
- **Risks/study:** Export/filter semantics depend on caller-provided ACL callback correctness.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterobj.c`
- **Purpose:** NWFilter definition object/list manager with name+UUID indexing, include-loop detection, rebuild triggering, config loading, and export.
- **Important symbols/config:** `_virNWFilterObj` (`def`, `newDef`, `wantRemoved`, recursive mutex), `_virNWFilterObjList` dual hashes, `virNWFilterObjListAssignDef`, loop-detect helpers.
- **Dependencies:** nwfilter definition parse/format/save, rebuild trigger API (`virNWFilterTriggerRebuild`), glib hash, mutex utilities.
- **Integration role:** Core repository of nwfilter definitions; coordinates updates with runtime rule regeneration.
- **Risks:** Non-refcounted object lifetime relies on dual-hash invariants; loop detection is recursive across includes; update flow temporarily stages `newDef` and depends on rebuild success.
- **Study notes:** Equality check uses formatted XML string compare, which is simple but potentially expensive/format-sensitive.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virnwfilterobj.h`
- **Purpose:** NWFilter object/list API and driver-state struct.
- **Important symbols/config:** `virNWFilterDriverState` includes dirs, filter list, binding list, and recursive `updateLock`.
- **Dependencies:** nwfilter conf types and binding-list module.
- **Integration role:** Defines synchronization and storage model for nwfilter driver.
- **Risks/study:** `updateLock` is central for safe filter mutation/instantiation/deletion sequencing.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virsavecookie.c`
- **Purpose:** Generic helper for optional save-cookie XML parse/format via pluggable callbacks.
- **Important symbols/config:** `virSaveCookieParse`, `virSaveCookieParseString`, `virSaveCookieFormatBuf`, `virSaveCookieFormat`; `<cookie>` wrapper semantics.
- **Dependencies:** XML/xpath parsing, `virBuffer`, opaque `virObject`, callback vtable.
- **Integration role:** Shared utility for save/restore codepaths that need hypervisor-specific opaque cookie payloads.
- **Risks:** Missing callbacks/cookie silently becomes no-op; callers must manage returned object ownership from callback parser.
- **Study notes:** XPath parse path uses node auto-restore guard to avoid context corruption.

### FILE: `sources/virtualization-containers/libvirt/src/conf/virsavecookie.h`
- **Purpose:** Callback type definitions and function declarations for save-cookie handling.
- **Important symbols/config:** `virSaveCookieCallbacks` with `parse`/`format` function pointers.
- **Dependencies:** libxml xpath, `virobject`, `virbuffer`.
- **Integration role:** Small extension point allowing subsystem-specific cookie codecs behind a common wrapper.
- **Risks/study:** Contract is intentionally minimal; parser/formatter implementations carry most validation and memory-lifecycle responsibility.

