# Research: sources/virtualization-containers/libvirt/src/conf/virstorageobj.c

Source group: `group-029594-28f6eeaaaee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/conf/virsecretobj.c`

- **Purpose**: Implements in-memory/object-lifecycle management for libvirt `<secret>` definitions and values, including lookup, add/remove, persistence (`.xml` + value file), import from disk, ACL-filtered listing/export, and secure cleanup.
- **Important symbols/configuration**:
  - `struct _virSecretObj`: `def`, `value`, `value_size`, `configFile`, `secretValueFile`.
  - `struct _virSecretObjList`: UUID-keyed hash table (`objs`) with RW lock.
  - `schemeInfo[]`: storage schemes ordered by preference (`.aes256cbc` using `VIR_CRYPTO_CIPHER_AES256CBC`, fallback `.base64`).
  - `virSecretObjListAdd`, `virSecretObjSetValue`, `virSecretLoadAllConfigs`, `virSecretObjSaveData`, `virSecretLoadValue`.
- **Dependencies**:
  - libvirt object/locking (`virObjectLockable`, `virObjectRWLockable`, `VIR_ONCE_GLOBAL_INIT`), hash/file/string helpers, XML secret parsing/formatting (`virSecretDefParse/Format`), crypto/random (`virCrypto*`, `virRandomBytes`), secure erase.
- **Integration role**:
  - Core backing store for secret driver logic: provides synchronized CRUD + enumeration APIs consumed by RPC/driver layers.
  - Bridges runtime and on-disk state; supports migration between encoding schemes by writing one format and deleting others.
- **Risks / edge cases**:
  - Encryption path requires valid `secretsEncryptionKey`; misconfiguration can make persisted data unreadable.
  - `virSecretLoadValue` iterates all known suffixes; if multiple files exist unexpectedly, later matches can overwrite earlier loaded value.
  - Manual wipe uses `memset` in some paths and `virSecureErase` in others; consistency depends on compiler/runtime behavior.
  - Error cleanup loops in listing functions use decrement patterns that are easy to get wrong during future edits.
- **Study notes**:
  - Locking contract is explicit: many APIs return **locked + ref’d** objects and must be closed with `virSecretObjEndAPI`.
  - Pay attention to “ephemeral vs persistent” branching: persistent writes/deletes touch filesystem; ephemeral skips it.
  - Good file for understanding libvirt object patterns (class init, refcounting, RW lock + per-object lock).

---

## `sources/virtualization-containers/libvirt/src/conf/virsecretobj.h`

- **Purpose**: Public internal header exposing secret object/list APIs to other libvirt modules.
- **Important symbols/configuration**:
  - Opaque types: `virSecretObj`, `virSecretObjList`.
  - ACL callback type: `virSecretObjListACLFilter`.
  - API groups: lookup (`FindByUUID/Usage`), mutation (`ListAdd/Remove`, `SetValue`), persistence (`SaveConfig/SaveData`, `LoadAllConfigs`, delete helpers), enumeration/export.
- **Dependencies**:
  - `internal.h`, `secret_conf.h`, and libvirt core pointer types (`virConnectPtr`, `virSecretPtr`).
- **Integration role**:
  - Defines the contract between secret backend implementation and higher-level secret driver/RPC code.
- **Risks**:
  - Lock ownership/ref semantics are not encoded in types; callers must follow conventions from `.c` implementation/comments.
- **Study notes**:
  - Read alongside `virsecretobj.c`; header alone hides critical lock/lifetime expectations.

---

## `sources/virtualization-containers/libvirt/src/conf/virstorageobj.c`

- **Purpose**: Implements internal storage pool/volume object model: lifecycle, indexing, duplicate/conflict detection, load/save from config/state dirs, ACL-aware listing/export, and pool-volume mappings.
- **Important symbols/configuration**:
  - Objects:
    - `virStoragePoolObj` (pool state: `def`, `newDef`, `active`, `starting`, `autostart`, paths, async job count, volume list).
    - `virStorageVolObj` (`voldef`).
    - Lists: pool list (`objs` by UUID, `objsName`), volume list (`objsKey`, `objsName`, `objsPath`).
  - Key APIs:
    - Pool add/update/remove/search: `virStoragePoolObjListAdd`, `virStoragePoolObjRemove`, `FindByUUID/Name`, `ListSearch/ForEach`.
    - Volume add/remove/find/iterate/export.
    - Persistence: `LoadAllConfigs`, `LoadAllState`, `SaveDef`, `DeleteDef`.
  - Matching/conflict logic:
    - `virStoragePoolObjIsDuplicate` (UUID/name/live-state checks).
    - `virStoragePoolObjSourceFindDuplicate*` and adapter helpers (`matchFCHostToSCSIHost`, `getSCSIHostNumber`) for source-level conflicts.
- **Dependencies**:
  - libvirt object + hash + file subsystems, XML parse path, storage/node-device/SCSI/vHBA helpers (`node_device_util.h`, `virscsihost.h`, `virvhba.h`), ACL filter callbacks, public object creation (`virGetStoragePool`, `virGetStorageVol`).
- **Integration role**:
  - Central state manager for storage driver; mediates between parsed XML/state files, runtime pool activation status, and API-visible storage pool/volume handles.
  - Enforces uniqueness and source conflict rules before pool registration.
- **Risks / edge cases**:
  - Complex lock choreography (pool-list RW lock + pool lock + volume-list RW lock + volume lock) is correctness-critical; small changes can introduce deadlocks/races.
  - Duplicate-source detection is heuristic per pool type and adapter mapping; unusual hardware/topology may create false negatives/positives.
  - `asyncjobs` increments/decrements are raw and assume balanced call paths.
  - Several iteration/export flows continue despite partial issues; good for robustness, but can hide inconsistent underlying state.
- **Study notes**:
  - Focus first on `virStoragePoolObjListAdd` and duplicate-source helpers; they encode most policy.
  - Volume indexing in three hash tables is a key invariant; add/remove must keep all three synchronized.
  - `newDef` vs `def` split is important for active-pool redefinition semantics.

---

## `sources/virtualization-containers/libvirt/src/conf/virstorageobj.h`

- **Purpose**: Header contract for storage pool/volume object subsystem and storage driver state.
- **Important symbols/configuration**:
  - `virStorageDriverState`: global driver state (`lock`, `pools`, config/autostart/state dirs, privilege flag, event/caps pointers).
  - Flags for add semantics: `VIR_STORAGE_POOL_OBJ_LIST_ADD_LIVE`, `VIR_STORAGE_POOL_OBJ_LIST_ADD_CHECK_LIVE`.
  - Callback types for ACL/filter/iteration/search over pools and volumes.
  - API surface for lifecycle, lookup, persistence, enumeration/export, volume management.
- **Dependencies**:
  - `internal.h`, `storage_conf.h`, plus standard libvirt handle types.
- **Integration role**:
  - Shared API between storage backend internals and storage driver control paths.
- **Risks**:
  - Similar to secrets header: lock/ref ownership is semantic, not type-safe; misuse can leak refs or unlock incorrectly.
- **Study notes**:
  - Treat this as the map of callable operations; pair each call with `.c` lock expectations before modifying call sites.

