# Research: sources/virtualization-containers/libvirt/src/storage/storage_backend_iscsi_direct.c

Source group: `group-029649-59df11269817`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/storage/meson.build`
- **Purpose:** Declares storage driver/core sources, backend modules, helper binaries, and daemon packaging for libvirt storage.
- **Important symbols/config:** `WITH_STORAGE*` feature gates; `virt_modules` entries map module names (`virt_storage_backend_*`) to source files; `virtstoraged` daemon/unit/init wiring; `libvirt_parthelper` helper built only with `WITH_STORAGE_DISK`.
- **Dependencies:** Core uses `access_dep`, `blkid_dep`, `secdriver_dep`, `src_dep`; optional deps include `glusterfs_dep`, `libiscsi_dep`, `devmapper_dep`, `rbd_dep`, `libparted_dep`.
- **Integration role:** Build-time switchboard that determines which storage backends are compiled/installed and where runtime-loadable backend modules live.
- **Risks:** Name mismatches between module names and runtime loader prefixes can break backend loading; disabled feature flags silently remove capabilities.
- **Study notes:** Track this file alongside `storage_backend.c` to map `WITH_*` macros to runtime registration calls.

---

### `sources/virtualization-containers/libvirt/src/storage/parthelper.c`
- **Purpose:** Standalone helper (license boundary with GPL `parted`) to output partition layout/geometry in NUL-delimited machine-parseable format.
- **Important symbols/config:** `DISK_LAYOUT`/`DISK_GEOMETRY`; `-g` for geometry, `-p` to force devmapper `p` separator behavior; protected partition fallback via `PED_PARTITION_PROTECTED`.
- **Dependencies:** libparted API, libvirt utility/error helpers (`virFileResolveLink`, `virIsDevMapperDevice`, gettext/error init).
- **Integration role:** Invoked by disk backend to discover partitions reliably without linking `libvirt.so` against parted.
- **Risks:** Tight coupling with `virStorageBackendDiskDeleteVol` naming algorithm; any separator logic drift causes partition delete failures.
- **Study notes:** Output token order (path/type/content/start/end/length) is contract-critical for `virCommandRunNul(..., ntok=6, ...)`.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend.c`
- **Purpose:** Central backend registry and dynamic module loader for storage pool backend implementations.
- **Important symbols/config:** `virStorageBackends[]` registry, `VIR_STORAGE_BACKENDS_MAX`; `STORAGE_BACKEND_MODULE_DIR`; `virStorageBackendDriversRegister` loads enabled modules with `virModuleLoad`.
- **Dependencies:** compile-time `WITH_STORAGE_*` macros, module loader (`virmodule`), resource lookup (`virFileFindResourceFull`), capabilities API.
- **Integration role:** Bridges build outputs (`libvirt_storage_backend_*` modules) into runtime backend availability and capability reporting.
- **Risks:** Hard cap (`20`) can fail registration if expanded backend count grows; missing module files/env path issues produce runtime backend-not-found.
- **Study notes:** Registration is order-dependent only for enumeration; lookup is type-based (`virStorageBackendForType`).

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend.h`
- **Purpose:** Defines backend callback contract (`virStorageBackend`) used by all storage backends.
- **Important symbols/config:** Function pointer typedefs for pool lifecycle, volume lifecycle, stream upload/download, wipe, resize; async job comments for stream/wipe callbacks.
- **Dependencies:** storage object model (`virstorageobj.h`, `storage_driver.h`), internal libvirt types.
- **Integration role:** ABI-like internal interface every backend implements partially.
- **Risks:** Some callbacks optional, but `refreshPool` explicitly must be non-NULL; backend authors must obey cleanup semantics (notably `buildVol` error rollback).
- **Study notes:** Start here before reading any backend implementation; callback expectations explain many error-path patterns.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_disk.c`
- **Purpose:** Implements disk-partition storage pool backend using external `parted` and `libvirt_parthelper`.
- **Important symbols/config:** Partition parsing/build/deletion flow; `SECTOR_SIZE`; DOS-specific logic for primary/logical/extended; `part_separator` handling; LUKS +2MB header adjustment.
- **Dependencies:** helper binary lookup (`virFileFindResource`), external `parted` command, storage utility layer, devmapper helpers.
- **Integration role:** Supports pool build/check/start/refresh and partition volume create/delete/wipe within raw disk pools.
- **Risks:** Complex name reconciliation between stable path/devmapper/parthelper; geometry alignment and free-extent math sensitive to off-by-one/cylinder math.
- **Study notes:** `virStorageBackendDiskMakeDataVol` and `virStorageBackendDiskDeleteVol` are paired invariants; read together with `parthelper.c`.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_disk.h`
- **Purpose:** Declares disk backend registration entrypoint.
- **Important symbols/config:** `virStorageBackendDiskRegister(void)`.
- **Dependencies:** none beyond common include flow.
- **Integration role:** Included by central registrar when `WITH_STORAGE_DISK` is enabled.
- **Risks:** Minimal; mostly module linkage glue.
- **Study notes:** Pattern repeats across backend `*.h` files.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_fs.c`
- **Purpose:** Backend for `dir`, `fs`, and `netfs` pools; mounts/unmounts filesystems and discovers network filesystem sources.
- **Important symbols/config:** `WITH_STORAGE_FS` gated code; NFS source discovery via `showmount`; gluster source discovery reuse; XML namespace `fs:mount_opts`.
- **Dependencies:** mount table parsing (`mntent`), external `mount`/`umount`/`mkfs`, storage XML parsing/formatting, gluster discovery utility.
- **Integration role:** Default local-file backend and shared-filesystem backend; registers XML namespace hooks for mount options.
- **Risks:** Command-based mount/mkfs behavior depends on host tools and flags; mount-state checks rely on path comparisons and mtab correctness.
- **Study notes:** Distinguish `DIR` (no mount) vs `FS/NETFS` (mount lifecycle); namespace plumbing is easy to miss but affects XML compatibility.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_fs.h`
- **Purpose:** Declares filesystem backend registration.
- **Important symbols/config:** `virStorageBackendFsRegister(void)`.
- **Dependencies:** none significant.
- **Integration role:** Hook for central loader/module registration.
- **Risks:** none beyond module wiring.
- **Study notes:** Header-only glue.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_gluster.c`
- **Purpose:** Implements Gluster storage backend using `glfs` API.
- **Important symbols/config:** `virStorageBackendGlusterState` (URI/vol/dir/session state); source discovery; refresh logic using `glfs_readdirplus_r`; network volume metadata extraction.
- **Dependencies:** glusterfs API, storage metadata probe (`virStorageSourceGetMetadataFromBuf`), URI utilities.
- **Integration role:** Enables network-backed gluster pools with refresh/list/delete support.
- **Risks:** `readdir_r` buffer sizing workaround is brittle; URI/path normalization and delete paths (`glfs_unlink` vs `glfs_rmdir`) are type-sensitive.
- **Study notes:** Refresh path is primary complexity (directory iteration + format probing + statvfs accounting).

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_gluster.h`
- **Purpose:** Declares gluster backend registration.
- **Important symbols/config:** `virStorageBackendGlusterRegister(void)`.
- **Dependencies:** none major.
- **Integration role:** registration glue.
- **Risks:** minimal.
- **Study notes:** standard backend header pattern.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_iscsi.c`
- **Purpose:** iSCSI backend built around host iscsiadm-style helpers (`virISCSI*`) and sysfs LU discovery.
- **Important symbols/config:** portal formatting (`[ipv6]:port,1`), CHAP auth setup via secrets, session login/logout/check, target discovery.
- **Dependencies:** `viriscsi`, `virsecret`, identity elevation, SCSI backend LU finder (`virStorageBackendSCSIFindLUs`), sysfs scanning.
- **Integration role:** Manages iSCSI target session lifecycle and exposes discovered LUNs as volumes.
- **Risks:** External iSCSI tooling/state drift can desync pool status; credential handling must preserve secure erase paths.
- **Study notes:** Compare with `iscsi_direct` for same functional domain but different transport stack.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_iscsi.h`
- **Purpose:** Declares iSCSI backend registration.
- **Important symbols/config:** `virStorageBackendISCSIRegister(void)`.
- **Dependencies:** none notable.
- **Integration role:** module registration interface.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_iscsi_direct.c`
- **Purpose:** iSCSI-direct backend using `libiscsi` + SCSI low-level commands (no host iscsiadm session management).
- **Important symbols/config:** discovery vs normal session handling; CHAP auth injection; LUN reporting; wipe implementation supports only ZERO.
- **Dependencies:** `libiscsi`, SCSI task unmarshalling APIs, secret retrieval/secure erase, backoff timing.
- **Integration role:** Provides network-native iSCSI pool discovery/refresh/wipe path independent of host iSCSI node/session records.
- **Risks:** Manual SCSI command flow is error-prone; unsupported wipe algorithms return invalid-arg; volume identity naming (`unit:0:0:<lun>`) is convention-sensitive.
- **Study notes:** Core paths: `virStorageBackendISCSIDirectSetConnection` -> `virISCSIDirectReportLuns` -> per-LUN refresh.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_iscsi_direct.h`
- **Purpose:** Declares iSCSI-direct backend registration.
- **Important symbols/config:** `virStorageBackendISCSIDirectRegister(void)`.
- **Dependencies:** none meaningful.
- **Integration role:** backend loader hook.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_logical.c`
- **Purpose:** LVM logical pool backend for VG/LV lifecycle, refresh, discovery, and volume create/delete.
- **Important symbols/config:** parses `lvs` output with `#` separator regex; source discovery via `pvs`; pool build via `pvcreate`+`vgcreate`; sparse LV limitations for wipe.
- **Dependencies:** external LVM commands (`vgscan/pvs/vgs/lvs/vgchange/vgremove/lvcreate/lvremove/lvchange`), storage util helpers.
- **Integration role:** Maps LVM metadata and commands to libvirt pool/volume model.
- **Risks:** Heavy regex parsing contract with command output; partial build failures require pv cleanup; sparse LV wipe explicitly unsupported.
- **Study notes:** `virStorageBackendLogicalParseVolExtents` is key for multi-device striped/mirror/raid extent mapping.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_logical.h`
- **Purpose:** Declares logical backend registration.
- **Important symbols/config:** `virStorageBackendLogicalRegister(void)`.
- **Dependencies:** none major.
- **Integration role:** registration glue.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_mpath.c`
- **Purpose:** Multipath backend that enumerates device-mapper maps and exposes multipath devices as volumes.
- **Important symbols/config:** `virStorageBackendIsMultipath` checks DM target type; minor number lookup; volume naming `dm-<minor>`.
- **Dependencies:** `libdevmapper`, storage util for volume info.
- **Integration role:** Read-only-ish discovery backend for multipath devices (`check` + `refresh`, no build/create/delete).
- **Risks:** Device-mapper iteration uses pointer arithmetic over `dm_names`; backend assumes `/dev/mapper`/`/dev/mpath` presence for active checks.
- **Study notes:** Good example of lightweight backend with discovery-only callbacks.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_mpath.h`
- **Purpose:** Declares multipath backend registration.
- **Important symbols/config:** `virStorageBackendMpathRegister(void)`.
- **Dependencies:** none significant.
- **Integration role:** loader hook.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_rbd.c`
- **Purpose:** Ceph RBD backend: connect to RADOS, list/refresh/create/clone/delete/resize/wipe RBD images, parse custom XML config options.
- **Important symbols/config:** `virStorageBackendRBDState`; XML namespace `rbd:config_opts`; cephx secret flow; fast-diff allocation optimization; snapshot-protect/clone logic.
- **Dependencies:** `librados`, `librbd`, secret/identity APIs, random/UUID utilities, version-gated APIs (`rbd_list2`, `rbd_diff_iterate2`).
- **Integration role:** Full-featured network block backend with advanced clone/snapshot handling.
- **Risks:** Many version-dependent code paths; timeout/config options can materially alter behavior; snapshot cleanup/protection failures can block deletes/clones.
- **Study notes:** Separate mental model into connection lifecycle, pool refresh, volume CRUD, and snapshot/clone subroutines.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_rbd.h`
- **Purpose:** Declares RBD backend registration.
- **Important symbols/config:** `virStorageBackendRBDRegister(void)`.
- **Dependencies:** none major.
- **Integration role:** module registration.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_scsi.c`
- **Purpose:** SCSI backend for host/FC adapter scanning, LU discovery, and FC vHBA lifecycle integration.
- **Important symbols/config:** sysfs rescan trigger (`/sys/class/scsi_host/hostX/scan`); FC refresh thread after vport create; adapter resolution (`scsi_host` vs `fc_host`).
- **Dependencies:** sysfs, node-device APIs (`virNodeDeviceCreateVport/DeleteVport`), SCSI host utilities, threading.
- **Integration role:** Exposes SCSI LUN-backed volumes and supports dynamic FC virtual HBA provisioning.
- **Risks:** Async refresh timing race with udev; FC parent/WWN validation strictness can reject misconfigured pools; thread lifecycle depends on pool still existing.
- **Study notes:** `createVport` + refresh thread is the special behavior to understand for FC-host pools.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_scsi.h`
- **Purpose:** Declares SCSI backend registration.
- **Important symbols/config:** `virStorageBackendSCSIRegister(void)`.
- **Dependencies:** none special.
- **Integration role:** loader entrypoint.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_vstorage.c`
- **Purpose:** Virtuozzo vstorage backend using mount/unmount semantics and local file volume operations.
- **Important symbols/config:** `vstorage-mount` command invocation with derived uid/gid/mode names; active state via mount table match `vstorage://<cluster>`.
- **Dependencies:** mount table parsing, identity/group name lookups, local storage utility callbacks.
- **Integration role:** Integrates Virtuozzo cluster mounts into libvirt pool lifecycle.
- **Risks:** Relies on external `vstorage-mount` tool; permission translation (IDs -> names) must succeed; mount-state detection string-match sensitive.
- **Study notes:** Thin wrapper around mount lifecycle + generic local volume ops.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_vstorage.h`
- **Purpose:** Declares vstorage backend registration.
- **Important symbols/config:** `virStorageBackendVstorageRegister(void)`.
- **Dependencies:** none notable.
- **Integration role:** module registration glue.
- **Risks:** minimal.
- **Study notes:** header-only.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_zfs.c`
- **Purpose:** ZFS backend handling dataset/zvol pool and volume operations through `zfs`/`zpool` commands.
- **Important symbols/config:** detects need for `volmode=dev`; parses `zpool get` + `zfs list`; creates sparse volumes via `-s` and `refreservation`; supports dataset-subpool creation.
- **Dependencies:** external ZFS CLI tools, string parsing utilities, local volume accounting model.
- **Integration role:** Maps ZFS datasets/zvols to libvirt pool/volume lifecycle.
- **Risks:** CLI output parsing assumptions; `virStorageBackendZFSFindVols` ignores per-line parse failures (continues), which can hide metadata issues.
- **Study notes:** Distinguish top-level zpool vs nested dataset behavior in build/delete/check paths.

---

### `sources/virtualization-containers/libvirt/src/storage/storage_backend_zfs.h`
- **Purpose:** Declares ZFS backend registration.
- **Important symbols/config:** `virStorageBackendZFSRegister(void)`.
- **Dependencies:** none significant.
- **Integration role:** registration entrypoint.
- **Risks:** minimal.
- **Study notes:** header-only.

