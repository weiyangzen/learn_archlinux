## CHUNK Notes: `sources/virtualization-containers/libvirt/src/conf/domain_conf.c` (bytes `1048576-1070880`)

### Purpose
This chunk primarily covers:
- Translating `<disk type='volume'>` sources into concrete storage sources (`path`, `protocol`, `hosts`, `auth`, `actualtype`) via storage-pool introspection.
- Capability/presence predicates over domain config (managed PR, NVMe disks, PCI/mdev hostdevs, graphics/OpenGL, timers).
- Block I/O tuning utility checks/copy/compare helpers.
- Aggregation of runtime domain messages (taint, deprecation, disk/loader I/O errors).

### Important symbols and configuration behavior
- `virDomainStorageSourceTranslateSourcePool()`
  - Core dispatcher by `virStoragePoolType`.
  - Requires pool active; fetches vol info + pool XML + parsed pool def.
  - Enforces `srcpool->mode` only for iSCSI pools.
  - Sets `srcpool->pooltype`, `srcpool->voltype`, `srcpool->actualtype`.
  - Rejects unsupported backing-from-volume pool types (`MPATH`, `RBD`, `SHEEPDOG`, `GLUSTER`).
- `virDomainDiskTranslateISCSIDirect()`
  - Converts to network iSCSI source, copies auth/initiator, fills default iSCSI secret usage type.
- `virDomainDiskTranslateSourcePool()`
  - Walks backing chain, lazily opens storage connection, translates unresolved volume sources.
  - Re-validates startup policy only for top-level disk source.
- `virDomainDiskGetDetectZeroesMode()`
  - Compatibility rule: `detect_zeroes=unmap` degrades to `on` unless discard is `unmap`.
- Feature predicates:
  - `virDomainDefHasManagedPR`, `virDomainDefHasNVMeDisk`
  - PCI hostdev checks incl. IOMMUFD split:
    - `virDomainDefHasPCIHostdevWithIOMMUFD`
    - `virDomainDefHasPCIHostdevWithoutIOMMUFD`
  - Graphics/OpenGL/rendernode checks:
    - `virDomainGraphicsDefHasOpenGL`
    - `virDomainGraphicsSupportsRenderNode`
    - `virDomainGraphicsNeedsAutoRenderNode`
- Block I/O tune helpers:
  - `virDomainBlockIoTuneInfoHasBasic/HasMax/HasMaxLength/HasAny`
  - `virDomainBlockIoTuneInfoCopy` (duplicates `group_name`)
  - `virDomainBlockIoTuneInfoEqual` (field-wise numeric equality)
- Message collection:
  - `virDomainObjGetMessages()` collects taint/deprecation/ioerror entries into `GPtrArray`.

### Dependencies
- libvirt storage APIs: `virStoragePoolLookupByName`, `virStorageVolLookupByName`, `virStorageVolGetInfo`, `virStorageVolGetPath`, `virStoragePoolDefParse`.
- libvirt config/device helpers: storage auth/initiator copy/free, hostdev type checks, domain device address comparison.
- GLib memory/utilities: `g_strdup`, `g_strdup_printf`, `g_ptr_array_add`, `g_strsplit`, auto-cleanup macros (`g_autoptr`, `g_autofree`).
- Enum/string conversion + error reporting infrastructure (`virReportError`, `*_ToString`).

### Integration role
- This is a normalization/validation layer between domain XML intent (`volume`, `mode`, auth) and runtime-resolved storage semantics used by drivers/qemu.
- Predicate helpers feed scheduling/feature gating logic elsewhere (e.g., whether VFIO/IOMMUFD paths are needed, whether rendernode auto-selection is required).
- Message aggregation surfaces domain health/status to management APIs.

### Risks and edge cases
- iSCSI assumptions are strict (`volume` name tokenized as 4 fields like `unit:0:0:1`); malformed names hard-fail.
- `srcpool->mode` defaulting/fallthrough in iSCSI path is subtle; behavior depends on pool type and mode.
- Unsupported pool types for volume-backed disks return config errors; callers must handle gracefully.
- Graphics type switches and hostdev checks are enum-sensitive; new enum values require updates to avoid silent capability misclassification.
- IOMMUFD detection is tied to VFIO PCI driver + explicit tristate; non-VFIO paths are treated as no-IOMMUFD.

### Study notes
- Follow call sites of `virDomainDiskTranslateSourcePool()` to see when translation occurs (parse-time vs runtime re-validate).
- Cross-check storage pool XML schemas for iSCSI auth/initiator fields to understand why defaults are injected here.
- Review tests for:
  - iSCSI `mode=host` vs `mode=direct`
  - unsupported pool-type failures
  - rendernode auto-selection behavior for SPICE/DBus/EGL headless.
