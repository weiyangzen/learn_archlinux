# Research: sources/virtualization-containers/libvirt/src/conf/node_device_event.h

Source group: `group-029590-3e6975984b66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/conf/node_device_conf.c`
- **Purpose:** Core XML parse/format + runtime refresh logic for libvirt node devices (`<device>`), including PCI/USB/SCSI/net/DRM/mdev/s390/AP/vDPA/VPD capability trees.
- **Important symbols/config:** `VIR_ENUM_IMPL(...)` tables (must match header enums), `virNodeDeviceDefParse*`, `virNodeDeviceDefFormat`, `virNodeDeviceUpdateCaps`, `virNodeDeviceCapsListExport`, `VIR_NODE_DEVICE_XML_INACTIVE` behavior (hides runtime-only fields).
- **Dependencies:** `virxml`/XPath helpers, `virbuffer`, `viruuid`, PCI/VPD helpers (`virpci*`, `virpcivpd`), FC/vHBA helpers (`virfcp`, `virvhba`), network link/features helpers, GLib alloc/autoptr patterns.
- **Integration role:** This is the normalization layer between persisted XML, driver-specific post-parse/validate callbacks, and dynamic sysfs-derived state before APIs/events expose device data.
- **Risks:**  
  - `virNodeDevCapMdevTypesParseXML()` checks `if (nmdev_types == 0)` (pointer check) where intent appears to be checking parsed count; likely a logic bug.  
  - `virNodeDevCapMdevParseXML()` calls `virNodeDevCapMdevAttributeParseXML()` in a loop without checking return value, so malformed attrs may be silently ignored.  
  - Dynamic-cap refresh failures return `-1` and can block capability export paths.
- **Study notes:** Focus on capability flag semantics (`*_FLAG_*`) and nested capability expansion (e.g., PCI -> `mdev_types`/`vpd`, SCSI host -> `fc_host`/`vports`) since many APIs consume flattened capability views.

### `sources/virtualization-containers/libvirt/src/conf/node_device_conf.h`
- **Purpose:** Type system and public/internal API contract for node-device definitions and capabilities.
- **Important symbols/config:** `virNodeDevCapType`, per-capability structs in `virNodeDevCapData` union, flags enums (`virNodeDevPCICapFlags`, `virNodeDevCCWCapFlags`, etc.), `CREATE_DEVICE`/`EXISTING_DEVICE`.
- **Dependencies:** `virbitmap`, `virccw`, `virpci`, `virpcivpd`, `virvhba`, `virscsihost`, `device_conf`, libxml types.
- **Integration role:** Shared schema between parser/formatter (`node_device_conf.c`), drivers, and APIs listing/filtering node device capabilities.
- **Risks:** Enum order must stay synchronized with `VIR_ENUM_IMPL` in `.c`; drift breaks string<->enum mapping and XML compatibility.
- **Study notes:** The top-level filter macros (`VIR_CONNECT_LIST_NODE_DEVICES_FILTERS_*`) mirror API query flags and are useful when tracing list/filter behavior end-to-end.

### `sources/virtualization-containers/libvirt/src/conf/node_device_event.c`
- **Purpose:** Node-device event class definitions, callback registration wrappers, and default dispatch to libvirt public callbacks.
- **Important symbols/config:** `virNodeDeviceEventStateRegisterID`, `virNodeDeviceEventStateRegisterClient`, `virNodeDeviceEventLifecycleNew`, `virNodeDeviceEventUpdateNew`, event IDs `LIFECYCLE` and `UPDATE`.
- **Dependencies:** Generic object event framework (`object_event.*`, `object_event_private.h`), connection/device datatypes (`datatypes.h`).
- **Integration role:** Bridges generic event queue/state machinery with node-device-specific callback signatures and object lookup (`virGetNodeDevice`).
- **Risks:** Dispatch depends on name lookup at event time; if object no longer resolvable, callback is skipped.
- **Study notes:** Server vs client registration differs mainly by the final `remote/client` flag in `virObjectEventStateRegisterID`.

### `sources/virtualization-containers/libvirt/src/conf/node_device_event.h`
- **Purpose:** Public prototypes for node-device event registration and event object constructors.
- **Important symbols/config:** `virNodeDeviceEventStateRegisterID`, `virNodeDeviceEventStateRegisterClient`, lifecycle/update event constructors.
- **Dependencies:** `internal.h`, `object_event.h`.
- **Integration role:** Header boundary used by drivers/RPC layers to enqueue and subscribe to node-device events.
- **Risks:** Type safety relies on caller passing callback type matching `eventID`; mismatch risks runtime misuse.
- **Study notes:** Compare with other `*_event.h` modules to understand common object-event API patterns.

### `sources/virtualization-containers/libvirt/src/conf/node_device_util.c`
- **Purpose:** Utility helpers for node-device operations around FC vHBA/vport creation/deletion and parent discovery.
- **Important symbols/config:** `virNodeDeviceCreateVport`, `virNodeDeviceDeleteVport`, `virNodeDeviceGetParentName`; selection paths via parent name, parent WWNN/WWPN, or fabric WWN.
- **Dependencies:** Node-device lookup APIs, SCSI host helpers, vHBA helpers (`virVHBA*`, `virVHBAManageVport`), `virWaitForDevices`.
- **Integration role:** Operational glue used by storage/node-device workflows to manage NPIV-style virtual HBAs against host adapters.
- **Risks:** Racy timing around udev/sysfs visibility after create/delete; creation has rollback attempt, deletion is best-effort without post-delete verification.
- **Study notes:** Parent inference intentionally avoids persisting an auto-selected host, favoring future “best available” selection behavior.

### `sources/virtualization-containers/libvirt/src/conf/node_device_util.h`
- **Purpose:** Declares node-device utility entry points for parent lookup and vport lifecycle.
- **Important symbols/config:** `virNodeDeviceGetParentName`, `virNodeDeviceCreateVport`, `virNodeDeviceDeleteVport`.
- **Dependencies:** `conf/storage_adapter_conf.h` for `virStorageAdapterFCHost`.
- **Integration role:** Small interface consumed by higher-level storage or node-device drivers.
- **Risks:** API assumes valid libvirt connection / adapter fields; error handling is entirely return-value based.
- **Study notes:** Pair with storage adapter parsing code to see where `managed`, parent, and WWN fields are set.

### `sources/virtualization-containers/libvirt/src/conf/numa_conf.c`
- **Purpose:** Domain NUMA topology + NUMA tuning implementation: parse/format XML, validate constraints, query/set helpers, and ABI stability checks.
- **Important symbols/config:**  
  - Constants: `LOCAL_DISTANCE=10`, `REMOTE_DISTANCE=20`, `UNREACHABLE=255`.  
  - Enums via `VIR_ENUM_IMPL`: mem mode, placement, memory access, cache associativity/policy, latency type.  
  - Core APIs: `virDomainNumatuneParseXML/FormatXML`, `virDomainNumaDefParseXML/FormatXML/Validate`, plus many getters/setters.
- **Dependencies:** `domain_conf` parsing helpers, `virbitmap`, `virnuma`, `virstring`, XML/XPath formatting/parsing utilities.
- **Integration role:** Central config model used by domain XML handling and placement/runtime checks (including HMAT-like cache/interconnect metadata).
- **Risks:**  
  - `virDomainNumaGetNodeCache()` outputs `unsigned int` for fields stored as wider types; potential truncation on large values.  
  - Auto-symmetry of distances during parse may hide intentional asymmetric input unless explicitly specified both directions.  
  - `virDomainNumaFillCPUsInNode()` can replace a node cpumask with “all remaining CPUs,” so call ordering matters.
- **Study notes:** Distinguish two layers: `<numatune>` (host memory policy/binding) vs `<cpu><numa>` (guest topology, distances, cache, interconnects). Many validations enforce consistency across both.

### `sources/virtualization-containers/libvirt/src/conf/numa_conf.h`
- **Purpose:** Public/internal NUMA configuration API for domains.
- **Important symbols/config:** `virDomainNuma` opaque type, tuning/topology enums, `virNumaDistance`, `virNumaCache`, `virNumaInterconnect`, parse/format/validate and accessor APIs.
- **Dependencies:** libxml XPath, `virbitmap`, `virbuffer`, enum helpers.
- **Integration role:** Stable interface used by domain config parser/formatter and drivers to inspect or mutate NUMA policy/topology.
- **Risks:** API is broad and partly low-level; incorrect call sequencing (e.g., node count/setup before setters) can trigger internal errors.
- **Study notes:** Use this header as the map of capabilities, then trace behavior in `numa_conf.c` for defaulting and validation semantics (especially placement/mode interactions).

