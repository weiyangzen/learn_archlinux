# Research: sources/virtualization-containers/libvirt/src/storage/virtstoraged.service.extra.in

Source group: `group-029650-74f071311f92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/storage/storage_driver.c`

**Purpose**
- Core libvirt storage driver implementation: connection entry points, pool/volume lifecycle APIs, driver state init/reload/cleanup, and event wiring.

**Important symbols / configuration**
- Global `static virStorageDriverState *driver` owns pool list, dirs (`configDir`, `autostartDir`, `stateDir`), capabilities, lock, event state.
- Driver lifecycle: `storageStateInitialize`, `storageStateReload`, `storageStateCleanup`.
- Pool state helpers: `storagePoolRefreshImpl`, `storagePoolRefreshFailCleanup`, `virStoragePoolUpdateInactive`.
- Registration objects: `storageDriver`, `storageHypervisorDriver`, `storageConnectDriver`, `stateDriver`, `storageRegister*`.
- Persistent runtime state file pattern: `stateDir/<pool>.xml`.

**Dependencies**
- Strong coupling to storage backend vtable (`virStorageBackendForType`, `startPool/stopPool/refreshPool/buildPool/...`).
- Uses pool/volume object APIs (`virStoragePoolObj*`, `virStorageVolDef*`) and ACL guards (`*EnsureACL`).
- Uses event subsystem (`virObjectEventState*`, pool lifecycle/refresh events), streams (`virFDStreamSetInternalCloseCb`), file/pid helpers.

**Integration role**
- Acts as the API facade between libvirt public storage APIs and backend-specific implementations.
- Coordinates in-memory pool metadata with on-disk config/state and backend runtime state.
- Handles async-sensitive operations via `starting`, `in_use`, `building`, and `asyncjobs` counters/guards.

**Risks / sharp edges**
- Heavy shared mutable global state (`driver`) with mixed lock/unlock paths; race bugs are possible around async jobs and callbacks.
- Some error paths intentionally continue (e.g., refresh failures) and may leave partial state until next refresh.
- Stream-close callback spawns thread for pool refresh; backend/thread safety assumptions are critical.
- Metadata accounting (`allocation`/`available`) is backend-conditional (notably DISK backend special-cases), easy source of drift.

**Study notes**
- Trace one end-to-end flow each: `storagePoolCreateXML`, `storageVolCreateXMLFrom`, `storageVolUpload`.
- Map all `virStoragePoolObjSetStarting` + cleanup paths to confirm no stuck “starting” states.
- Review backend contracts for functions this file assumes are atomic or lock-safe.

---

## `sources/virtualization-containers/libvirt/src/storage/storage_driver.h`

**Purpose**
- Public/internal header exposing selected storage-driver entry points used outside `storage_driver.c`.

**Important symbols / configuration**
- Exposes:
  - `virStoragePoolObjFindPoolByUUID`
  - `storagePoolLookupByTargetPath`
  - `virStoragePoolObjBuildTempFilePath`
  - `storageRegister`, `storageRegisterAll`
- Uses nonnull/unused-result attributes to enforce call correctness.

**Dependencies**
- Includes `domain_conf.h`, `virstorageobj.h`; depends on storage object and connection types from core libvirt headers.

**Integration role**
- Thin API bridge for other storage modules needing pool lookup and temp-secret file path generation.

**Risks / sharp edges**
- `virStoragePoolObjBuildTempFilePath` relies on global driver state (initialized driver required), though that dependency is implicit here.
- Minimal interface means callers must understand lifecycle/locking contracts from implementation.

**Study notes**
- Find all external callers of the 3 exported helpers to understand cross-module coupling.
- Verify temp file path usage is always followed by secure create/remove patterns.

---

## `sources/virtualization-containers/libvirt/src/storage/storage_util.c`

**Purpose**
- Utility/backend-common implementation for local storage operations: create/build/delete/refresh/resize/wipe/upload/download/probe, plus filesystem mount command construction and SCSI/blkid/parted probing helpers.

**Important symbols / configuration**
- Volume creation paths:
  - Raw/block/ploop direct paths (`storageBackendCreateRaw`, `storageBackendCreateBlockFrom`, `storageBackendCreatePloop`)
  - qemu-img orchestration (`virStorageBackendCreateQemuImgCmdFromVol`, encryption/secret helpers, two-step encrypt convert flow).
- Probe/refresh paths:
  - `virStorageBackendVolOpen`, `virStorageBackendUpdateVolInfo`, `virStorageBackendRefreshVolTargetUpdate`, `virStorageBackendRefreshLocal`.
- Device/disk label checks:
  - blkid (`virStorageBackendBLKIDFindEmpty`) with parted fallback (`virStorageBackendPARTEDValidLabel`).
- SCSI discovery:
  - `virStorageBackendSCSIFindLUs` + LUN/block-device resolution helpers.
- Mount command builder:
  - `virStorageBackendFileSystemMountCmd` with per-protocol option composition and default mount options.

**Dependencies**
- External tools: `qemu-img`, `ploop`, `parted`, `scrub`, `gluster`.
- Optional build features via macros: `WITH_BLKID`, `WITH_SELINUX`, `WITH_STORAGE_DISK`, Linux-specific ioctl/fallocate paths.
- Core libvirt subsystems: command runner, secret API, file/stream helpers, storage metadata probing.

**Integration role**
- Shared implementation used by multiple storage backends; centralizes complex file-format/encryption/probing behavior so backends reuse consistent logic.
- Bridges declarative volume/pool defs to concrete host operations and command lines.

**Risks / sharp edges**
- Security-sensitive temporary secret files are created on disk; cleanup exists but failure windows matter.
- Behavior varies by platform and compile-time options; runtime differences can be significant.
- Many operations shell out to host binaries; missing tools change capabilities or fail operations.
- Probing has “best effort” branches (`-2` ignore codes, fallback raw assumptions) that prioritize pool availability over strict certainty.
- Mixed sparse/preallocation/reflink logic can produce subtle allocation/accounting mismatches if assumptions break.

**Study notes**
- Reconstruct the encryption create/convert state machine and failure cleanup guarantees.
- Audit all places returning `-2` (non-fatal ignore) to see which callers propagate vs suppress.
- Compare pool metadata updates against actual filesystem stats to understand drift correction points.

---

## `sources/virtualization-containers/libvirt/src/storage/storage_util.h`

**Purpose**
- Header for shared storage utility APIs, constants, enums, and helper command builders.

**Important symbols / configuration**
- Mount namespace struct: `virStoragePoolFSMountOptionsDef`.
- Volume open/read behavior flags:
  - `VIR_STORAGE_VOL_OPEN_*`, `VIR_STORAGE_VOL_READ_NOERROR`
  - composite macros `VIR_STORAGE_VOL_OPEN_DEFAULT`, `VIR_STORAGE_VOL_FS_OPEN_FLAGS`, `VIR_STORAGE_VOL_FS_PROBE_FLAGS`.
- Default permission macros:
  - `VIR_STORAGE_DEFAULT_POOL_PERM_MODE` (`0711`)
  - `VIR_STORAGE_DEFAULT_VOL_PERM_MODE` (`0600`)
- Encryption conversion enum: `virStorageVolEncryptConvertStep`.
- Exposes high-value utility entry points (build/refresh/probe/SCSI/mount/qemu-img command creation).

**Dependencies**
- Includes `internal.h`, `vircommand.h`, `storage_backend.h`; tied to core storage object model and backend callbacks.

**Integration role**
- Defines the reusable contract between storage backends and utility implementation in `storage_util.c`.

**Risks / sharp edges**
- Flag-based APIs are powerful but easy to misuse (especially `NOERROR` paths changing failure semantics).
- Permission defaults are centralized; caller assumptions about inherited host perms can diverge.

**Study notes**
- Track where each open/probe flag combo is used to understand intended strictness per code path.
- Review callers of `virStorageBackendCreateQemuImgCmdFromVol` for consistent secret handling.

---

## `sources/virtualization-containers/libvirt/src/storage/virtstoraged.init.in`

**Purpose**
- OpenRC init script template for `virtstoraged` daemon lifecycle.

**Important symbols / configuration**
- `command="@sbindir@/virtstoraged"` with daemon args `-d ${VIRTSTORAGED_OPTS}`.
- `pidfile="@runstatedir@/virtstoraged.pid"`.
- Stop timeout variable plumbing uses `VIRTSTORAGED_TERMTIMEOUT`.
- `reload()` sends `SIGHUP` via `start-stop-daemon`.
- Dependencies: `use ceph dbus iscsid virtlockd`, `after nfs nfsmount`.

**Dependencies**
- OpenRC runtime (`openrc-run`, `start-stop-daemon`) and services named in `depend()`.

**Integration role**
- Service manager entry for non-systemd environments to start/reload storage daemon with proper ordering.

**Risks / sharp edges**
- Variable naming appears inconsistent: defines `VIRTSTORAGED_TIMEOUT` but `retry` uses `VIRTSTORAGED_TERMTIMEOUT`; potential config confusion.
- `command_args` always prepends `-d`; daemonization/logging expectations must match daemon behavior.

**Study notes**
- Validate generated script substitutions for `@sbindir@`/`@runstatedir@`.
- Confirm whether timeout variable mismatch is intentional or a legacy artifact.

---

## `sources/virtualization-containers/libvirt/src/storage/virtstoraged.service.extra.in`

**Purpose**
- systemd unit fragment contributing additional ordering for `virtstoraged`.

**Important symbols / configuration**
- Adds `After=iscsid.service` and `After=remote-fs.target`.

**Dependencies**
- Merged into a base service template by build system (`meson.build` note).

**Integration role**
- Ensures storage daemon starts after iSCSI and remote filesystem targets become available.

**Risks / sharp edges**
- Only ordering (`After`), not hard requirements (`Requires`/`Wants`); startup can still proceed if dependencies fail.

**Study notes**
- Inspect base template to see full dependency model and whether stronger bindings exist there.

---

## `sources/virtualization-containers/libvirt/src/storage/virtstoraged.socket.extra.in`

**Purpose**
- Placeholder socket unit fragment for merge pipeline.

**Important symbols / configuration**
- No additional directives in this fragment.

**Dependencies**
- Relies entirely on base socket template and merge mechanism.

**Integration role**
- Keeps extension point available without currently modifying socket behavior.

**Risks / sharp edges**
- Easy to assume socket customization exists when it does not; behavior is inherited from base unit only.

**Study notes**
- Check merged output/unit generation path in Meson to confirm final socket settings.

