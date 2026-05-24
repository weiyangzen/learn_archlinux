## CHUNK: `sources/virtualization-containers/libvirt/src/conf/domain_conf.c` (bytes `0-262144`, partial file)

### Purpose
This chunk is the core of libvirt domain XML marshalling for many VM/device types. It defines string↔enum mappings, parses XML into internal `virDomain*`/`virStorage*` structures, formats selected structures back to XML, and owns a large part of object lifecycle/free logic.

### Important symbols and configuration
- `VIR_ENUM_IMPL(...)` blocks: massive canonical mapping layer for XML tokens (domain type, device type, bus/model, lifecycle actions, hostdev/storage protocols, etc.).  
- `virDomainXMLOption*` API (`virDomainXMLOptionNew`, getters/setters): parser behavior injection point via callbacks (`privateData.*`, save cookies, namespace, ABI, job config).
- Object classes/init:
  - `virDomainObjOnceInit`, `VIR_ONCE_GLOBAL_INIT(virDomainObj)`
  - `virDomainObjNew`, `virDomainObjDispose`
- Domain state/config switching:
  - `virDomainObjAssignDef`
  - `virDomainObjSetDefTransient` / `virDomainObjRemoveTransientDef`
  - `virDomainObjUpdateModificationImpact`, `virDomainObjGetDefs`, `virDomainObjGetOneDef*`
- Device/address iteration and helpers:
  - `virDomainDeviceInfoIterateFlags`
  - `virDomainDefHasDeviceAddress`
  - `virDomainDiskDefAssignAddress`, `virDomainSCSIDriveAddressIsUsed`
- Parse-heavy paths:
  - Hostdev (`virDomainHostdevDefParseXMLSubsys`, USB/PCI/SCSI/iSCSI/mdev variants)
  - Storage source (`virDomainStorageSourceParse`, network/NVMe/vhostuser/backing/dataStore/slices)
  - Disk (`virDomainDiskDefParseXML`, driver/iotune/throttle/mirror)
  - Security labels (`virSecurityLabelDefParseXML`, `virSecurityDeviceLabelDefParseXML`)

### Dependencies
- XML/XPath and formatting: `virxml.h`, `virXPath*`, `virXMLProp*`, `virBuffer*`.
- Core infra: `viralloc.h`, `virerror.h`, `virbitmap.h`, `virObject*`, condition vars.
- Storage/network/device subsystems: `storage_source_conf.h`, `storage_conf.h`, `network_conf.h`, `netdev_*`, `device_conf.h`.
- Security/secret: `virsecret.h`, security label helpers.
- Snapshot/checkpoint/job infrastructure: `virdomainsnapshotobjlist.h`, `virdomaincheckpointobjlist.h`, `virdomainjob.h`.

### Integration role
This file is a central contract boundary between domain XML and runtime domain definitions used by hypervisor drivers. It normalizes compatibility behavior (e.g., console/serial backcompat), validates policy constraints, and ensures all device sub-objects are allocated/freed consistently so downstream drivers consume coherent `virDomainDef` trees.

### Risks and sharp edges
- High ownership complexity: many `*Free/*Clear` paths; easy to leak/double-free if new fields are added inconsistently.
- Parse semantics depend on flags (`INACTIVE`, `STATUS`, `VOLUME_TRANSLATED`, etc.), so behavior changes by call context.
- Backcompat console aliasing (`virDomainDefAddConsoleCompat`) can silently rewrite/renumber structures.
- Enum/token drift risk: adding enum values requires synchronized parser/formatter/iterator updates.
- Recursive backing store parsing can be deep and error-prone.
- Validation is strict but fragmented; some constraints are context-specific and easy to miss when extending schema.

### Study notes (for continuing chunks)
- Track unfinished context: chunk ends at start of `virDomainControllerDefParseXML`; controller parsing/formatting likely continues.
- When researching changes, follow triad for each device family: parse function, format function, free/clear function.
- Pay attention to callback hooks in `virDomainXMLOption` because drivers can extend behavior without touching core parser paths.
