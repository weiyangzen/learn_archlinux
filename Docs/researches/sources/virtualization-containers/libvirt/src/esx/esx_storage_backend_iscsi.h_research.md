# Research: sources/virtualization-containers/libvirt/src/esx/esx_storage_backend_iscsi.h

Source group: `group-029602-0b1ab4b34fce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/esx/README`
- **Purpose**: Maintainer-oriented ESX driver notes: API references, VMware behavior quirks, and encoding rules that explain implementation choices in C code.
- **Important configuration/behavior**:
  - `auto_answer={0|1}` controls handling of VM questions that block VI tasks.
  - Driver serializes task flow: if a question/pending task exists, it avoids launching a new task.
- **Integration role**: Conceptual contract for `esx_vi_*` task wait/cancel/answer logic and filename/path escaping in VMX/datastore operations.
- **Key risks**:
  - With `auto_answer=0`, non-cancelable blocked tasks may remain.
  - Datastore item escaping is explicitly non-bijective; reverse conversion can lose information.
  - Multiple escaping schemes (`%XX`, `|XX`, VMware base64 variant) are easy to mix up.
- **Study notes**:
  - Treat this as normative for edge-case behavior not obvious from API names.
  - Cross-check path/escaping assumptions whenever touching VMX parsing/formatting.

## `sources/virtualization-containers/libvirt/src/esx/esx_driver.c`
- **Purpose**: Main ESX hypervisor driver implementation for libvirt domain lifecycle, connection setup, VMX/XML translation, migration, snapshots, memory/CPU tuning, screenshot, and discovery/list APIs.
- **Important symbols/configuration**:
  - Connection and state: `esxPrivate` (`primary/host/vCenter`, cached capability booleans, `maxVcpus`, `usedCpuTimeCounterId`).
  - URI/query handling in `esxConnectOpen`: schemes `vpx|esx|gsx`, defaults for ports, `transport`, `vcenter`, `no_verify`, `auto_answer`, `proxy`.
  - VMX path conversion: `esxParseVMXFileName`, `esxFormatVMXFileName`, `esxAutodetectSCSIControllerModel`.
  - Capability probes/caching: `esxSupportsLongMode`, `esxSupportsVMotion`, `esxSupportsScreenshot`.
  - Driver vtables: `esxHypervisorDriver`, `esxConnectDriver`, entrypoint `esxRegister`.
- **Dependencies**:
  - Heavy use of `esx_vi_methods` and `esx_vi` types for SOAP object/property/task operations.
  - libvirt core subsystems: capabilities, domain XML/VMX conversion, typed params, snapshot defs, URI helpers, stream download.
  - Peer ESX drivers: interface/network/storage modules plugged through `esxConnectDriver`.
- **Integration role**:
  - Central orchestrator translating libvirt API calls into VMware VI tasks and property queries.
  - Chooses host vs vCenter context per operation (notably migration/poweroff semantics).
  - Bridges domain XML ↔ VMX with datastore path logic.
- **Key risks**:
  - Multiple `FIXME` gaps: Windows path handling, edit-existing domain/network patterns, rollback on partial define failures, CPU-time metric disabled.
  - Task/question handling complexity can leave blocked tasks (aligned with README behavior).
  - Broad manual property parsing; unexpected/missing property shapes can cause partial failures.
  - Some “always true” liveness semantics (`connectIsAlive`) are conservative but weak.
- **Study notes**:
  - Read in slices: connect/open path, VM lifecycle path (`Lookup...PrepareForTask` + `WaitForTaskCompletion`), XML/VMX conversion path, snapshot path.
  - Audit all `virCheckFlags`/flag subsets to understand exact API surface support.
  - Track where `priv->primary` vs `priv->vCenter` is intentionally selected.

## `sources/virtualization-containers/libvirt/src/esx/esx_driver.h`
- **Purpose**: Public header exposing ESX driver registration entrypoint.
- **Important symbols**: `int esxRegister(void);`
- **Dependencies/integration**: Consumed by libvirt driver init/registration path.
- **Risks**: Minimal; thin interface.
- **Study notes**: Real behavior lives in `esx_driver.c` static driver structs.

## `sources/virtualization-containers/libvirt/src/esx/esx_driverpriv.h`
- **Purpose**: Private ESX driver declarations shared only with core driver/tests.
- **Important symbols**:
  - include guard policy via `LIBVIRT_ESX_DRIVERPRIV_H_ALLOW`.
  - `esxVMX_Data { esxVI_Context *ctx; char *datastorePathWithoutFileName; }`
  - `esxParseVMXFileName(...)` declaration.
- **Dependencies/integration**:
  - Used by VMX parse/format context plumbing in `esx_driver.c`.
- **Risks**:
  - Private API misuse is prevented by compile-time include restriction.
- **Study notes**:
  - `esxVMX_Data` is the opaque bridge passed into VMX parser callbacks.

## `sources/virtualization-containers/libvirt/src/esx/esx_interface_driver.c`
- **Purpose**: Implements libvirt interface driver against ESX physical NIC data.
- **Important symbols/configuration**:
  - List/count/lookups: `esxConnectNumOfInterfaces`, `esxConnectListInterfaces`, `esxInterfaceLookupByName`, `esxInterfaceLookupByMACString`.
  - XML export: `esxInterfaceGetXMLDesc` maps ESX nic spec to `virInterfaceDef`.
  - `esxInterfaceDriver` vtable wiring.
- **Dependencies**:
  - `esxVI_LookupPhysicalNic*` and NIC spec fields (`ip`, `dhcp`, subnet mask).
  - `virSocketAddr` for netmask→prefix conversion.
- **Integration role**:
  - Host interface view for libvirt users; read-only-ish behavior (interfaces treated as always active).
- **Key risks**:
  - `LookupByName` currently calls `LookupPhysicalNicByMACAddress` using `name` string; naming semantics are easy to misread and may depend on backend expectations.
  - IPv6 explicitly not supported in XML description path.
- **Study notes**:
  - Validate whether interface “name” in lookup semantics aligns with libvirt contract for ESX backend.

## `sources/virtualization-containers/libvirt/src/esx/esx_interface_driver.h`
- **Purpose**: Exposes ESX interface driver vtable symbol.
- **Important symbols**: `extern virInterfaceDriver esxInterfaceDriver;`
- **Dependencies/integration**: Included by core connect driver registration.
- **Risks**: None beyond linkage expectations.
- **Study notes**: Behavior defined entirely in corresponding `.c`.

## `sources/virtualization-containers/libvirt/src/esx/esx_network_driver.c`
- **Purpose**: Implements ESX network management (vSwitch + portgroups) via libvirt network APIs.
- **Important symbols/configuration**:
  - UUID strategy: MD5 of `HostVirtualSwitch.key` (`G_STATIC_ASSERT` size match).
  - Define/undefine: `esxNetworkDefineXMLFlags`, `esxNetworkUndefine`.
  - XML conversion: `esxNetworkGetXMLDesc`.
  - Bandwidth translators: `esxBandwidthToShapingPolicy`, `esxShapingPolicyToBandwidth`.
  - vtable: `esxNetworkDriver`.
- **Dependencies**:
  - ESX VI methods for vSwitch/portgroup/nic operations and policy objects.
  - libvirt `virNetworkDef` parse/format and forwarding/bandwidth models.
  - `vircrypto` MD5 utilities.
- **Integration role**:
  - Maps libvirt network definitions to ESX standard vSwitch constructs and back.
  - Handles list/filter APIs with ESX invariants (always active/persistent/autostart).
- **Key risks**:
  - Limited forward mode support (`none`/`bridge` only); many modes rejected.
  - No edit-existing path; define fails if object exists.
  - Undefine rejects switches with non-VM ports; operational surprise if host uses service/VMkernel ports.
  - UUID derivation is deterministic but synthetic (not native ESX UUID).
- **Study notes**:
  - Review bandwidth unit scaling carefully (KB/s↔bit/s, KB↔bytes).
  - Confirm ownership expectations for returned network objects in error cleanup paths.

## `sources/virtualization-containers/libvirt/src/esx/esx_network_driver.h`
- **Purpose**: Exposes ESX network driver vtable symbol.
- **Important symbols**: `extern virNetworkDriver esxNetworkDriver;`
- **Dependencies/integration**: Referenced by main ESX connect driver registration.
- **Risks**: Minimal.
- **Study notes**: Implementation details are all in `.c`.

## `sources/virtualization-containers/libvirt/src/esx/esx_private.h`
- **Purpose**: Defines per-connection private state shared across ESX modules.
- **Important symbols**:
  - `esxPrivate` fields: contexts (`primary/host/vCenter`), parsed URI, capabilities/XML option, cached feature flags, max vCPU cache, perf counter cache.
- **Dependencies/integration**:
  - Used as `conn->privateData` across hypervisor/network/interface/storage drivers.
- **Key risks**:
  - Cached fields (`maxVcpus`, capability booleans) require correct invalidation assumptions; code currently assumes stable host capabilities for connection lifetime.
- **Study notes**:
  - Understand `primary` aliasing (host or vCenter) before debugging operation routing.

## `sources/virtualization-containers/libvirt/src/esx/esx_storage_backend_iscsi.c`
- **Purpose**: ESX storage backend for iSCSI pools/volumes in libvirt.
- **Important symbols/configuration**:
  - Pool UUID strategy: MD5 of target IQN; volume UUID strategy: MD5 of SCSI LUN UUID/string.
  - Pool ops: list/count/lookup/refresh/info/XML.
  - Volume ops: list/count/lookup/info/XML/path.
  - Unsupported ops explicitly rejected: create/createFrom/delete/wipe.
  - Exported backend driver: `esxStorageBackendISCSI`.
- **Dependencies**:
  - ESX VI lookups for iSCSI HBA, static targets, topology LUNs, SCSI LUNs.
  - libvirt storage pool/vol definition formatters.
  - `vircrypto` MD5 hashing.
- **Integration role**:
  - Plug-in backend selected by storage driver framework for ESX iSCSI entities.
  - Provides read/refresh-oriented management rather than provisioning/destructive lifecycle.
- **Key risks**:
  - Comments note software iSCSI adapter focus (`FIXME`), potentially missing other adapter types.
  - Synthetic UUID hashing can mask source identifier nuance.
  - Some paths return minimal info (`pool` capacity/allocation unavailable).
  - Minor typo-level error strings suggest low-risk polish issues.
- **Study notes**:
  - Distinguish target identity (`iScsiName`) from volume identity (`scsiLun->uuid`/device paths).
  - Rescan behavior is global per HBA, not per target.

## `sources/virtualization-containers/libvirt/src/esx/esx_storage_backend_iscsi.h`
- **Purpose**: Exposes iSCSI storage backend vtable symbol.
- **Important symbols**: `extern virStorageDriver esxStorageBackendISCSI;`
- **Dependencies/integration**: Referenced by ESX storage front-end for backend dispatch.
- **Risks**: None significant.
- **Study notes**: Keep paired with `.c` when tracing storage behavior.

