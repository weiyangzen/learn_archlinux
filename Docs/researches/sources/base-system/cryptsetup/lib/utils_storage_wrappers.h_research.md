# Research: sources/base-system/cryptsetup/lib/utils_storage_wrappers.h

Source group: `group-001249-08be898110bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/utils_device.c`
- **Purpose:** Core device abstraction for libcryptsetup: open/close, direct I/O probing, loop-file preparation, size/alignment/topology queries, wipe/read/write prerequisites, and lock-aware fd handling.
- **Important symbols/config:** `struct device` (`path`, `file_path`, cached fds, `o_direct`, `init_done`, cached sizes/alignment); `device_ready`, `device_open_internal`, `device_block_adjust`, `device_internal_prepare`, `device_topology_alignment`.
- **Dependencies:** Linux ioctls (`BLKSSZGET`, `BLKPBSZGET`, `BLKGETSIZE64`, `BLKROGET`, `BLKRAGET`, topology ioctls), `utils_loop.*`, `utils_device_locking.*`, `utils_io.*`, and sysfs helpers from `utils_devpath.c`.
- **Integration role:** Entry point used by higher layers before dm target creation, metadata IO, wiping, and activation; normalizes both block devices and regular files (via loop attach).
- **Risks:** Mixed errno style (`-errno`, `-EINVAL`, raw fd returns) can be easy to misuse; cached fds/geometry can become stale after external changes; several stat/open TOCTOU windows are mitigated but not eliminated.
- **Study notes:** Track lifecycle: `device_alloc[_no_check]` → optional loop attach (`init_done`) → open/reuse fds → locks → `device_close`/`device_free`.

## `sources/base-system/cryptsetup/lib/utils_device_locking.c`
- **Purpose:** On-disk/process-level serialization for metadata operations using `flock` with resource files under `DEFAULT_LUKS2_LOCK_PATH`.
- **Important symbols/config:** `struct crypt_lock_handle` (`refcnt`, `flock_fd`, `type`, `mode`); lock modes `DEV_LOCK_FILE/BDEV/NAME`; `acquire_and_verify`, `verify_lock_handle`, `device_locked_verify`.
- **Dependencies:** filesystem primitives (`openat`, `mkdirat`, `flock`, `stat/fstat`), device identity (`major/minor`), and device path helpers.
- **Integration role:** Used by device open paths and global resource locks (`crypt_write_lock`) to prevent concurrent destructive metadata actions across processes.
- **Risks:** Lock resource cleanup relies on inode checks and TOCTOU-sensitive unlink flow; regular-file locking behavior depends on filesystem semantics (explicit NFS workaround present).
- **Study notes:** Refcount supports nested same-handle locks; unlock occurs only at refcount zero.

## `sources/base-system/cryptsetup/lib/utils_device_locking.h`
- **Purpose:** Public internal interface for device/resource locking primitives.
- **Important symbols/config:** `device_read_lock_internal`, `device_write_lock_internal`, `device_unlock_internal`, `crypt_write_lock`, `crypt_unlock_internal`, `device_locked_verify`.
- **Dependencies:** Forward declarations for `crypt_device`, `device`, `crypt_lock_handle`.
- **Integration role:** Contract boundary between device backend (`utils_device.c`) and lock implementation.
- **Risks:** API assumes caller respects lock state assertions and lifecycle ownership.
- **Study notes:** `device_set/get_lock_handle` are intentionally scoped for device allocation/lifecycle internals.

## `sources/base-system/cryptsetup/lib/utils_devpath.c`
- **Purpose:** Resolve device paths and device attributes via sysfs/devfs, with fallback scanning for non-udev systems.
- **Important symbols/config:** `crypt_lookup_dev`, `lookup_dev_old`, `_sysfs_get_uint64/_string`, `crypt_dev_is_rotational/dax/zoned/nop_dif`, partition helpers.
- **Dependencies:** `/sys/dev/block`, `/dev`, DM helpers (`dm_is_dm_device`, `dm_device_path`, `dm_is_dm_kernel_name`), directory traversal.
- **Integration role:** Feeds topology/media classification and path resolution used by device/wipe/integrity logic.
- **Risks:** Sysfs assumptions can fail in containers/chroots; recursive `/dev` scan can be expensive; attribute read failures often map to conservative defaults.
- **Study notes:** For partitions, some checks intentionally pivot to base device (important for integrity profile detection).

## `sources/base-system/cryptsetup/lib/utils_dm.h`
- **Purpose:** Internal dm backend API and capability/flag definitions for crypt, verity, integrity, linear, zero targets.
- **Important symbols/config:** capability bitmasks (`DM_*_SUPPORTED`), action flags (`DM_SUSPEND_*`, `DM_RESUME_PRIVATE`), `struct dm_target`, `struct crypt_dm_active_device`.
- **Dependencies:** device abstraction, volume keys, verity/integrity parameter structs, dm backend implementation.
- **Integration role:** Central interface for creating/querying/reloading/suspending dm mappings across libcryptsetup.
- **Risks:** Dense flag surface; bit reuse (`DM_INTEGRITY_DISCARDS_SUPPORTED` and `DM_INTEGRITY_RESIZE_SUPPORTED` share bit 23 by design) can confuse audits.
- **Study notes:** `single_segment()` shortcut is used by callers that require non-segmented mappings.

## `sources/base-system/cryptsetup/lib/utils_io.c`
- **Purpose:** Robust low-level read/write helpers with EINTR handling plus alignment/block-size aware I/O wrappers.
- **Important symbols/config:** `_read_buffer/_write_buffer`, `read/write_blockwise`, `read/write_lseek_blockwise`.
- **Dependencies:** POSIX I/O (`read`, `write`, `lseek`), `posix_memalign`, `memcpy`.
- **Integration role:** Foundation for direct-I/O safe header/data access and partial-block updates.
- **Risks:** Many failures return `-1` without preserving semantic errno at API level; alignment assumptions rely on caller-provided values.
- **Study notes:** “front hang” handling in `*_lseek_blockwise` is key to writing sub-block offsets safely.

## `sources/base-system/cryptsetup/lib/utils_io.h`
- **Purpose:** Declaration surface for buffered and blockwise I/O utilities.
- **Important symbols/config:** interruptible variants (`*_intr`) and lseek+blockwise APIs.
- **Dependencies:** `size_t`, `ssize_t`, `off_t`.
- **Integration role:** Shared utility header used by device, storage wrapper, and wipe paths.
- **Risks:** Interface does not encode ownership/alignment contracts, so misuse is possible.
- **Study notes:** All offset arguments in lseek helpers are byte offsets.

## `sources/base-system/cryptsetup/lib/utils_keyring.c`
- **Purpose:** Kernel keyring syscall wrappers and parsing/lookup logic for key IDs and key descriptions.
- **Important symbols/config:** compile-time `#if KERNEL_KEYRING`; `key_type_t` mapping; `keyring_find_key_id_by_name`, `keyring_type_and_name`, `keyring_add/read/unlink`.
- **Dependencies:** Linux keyctl syscalls (`request_key`, `add_key`, `keyctl_*`), `/proc/keys` fallback parsing, safe allocation helpers.
- **Integration role:** Enables volume keys to be uploaded/referenced in kernel keyring, including dm-crypt keyring-key workflows.
- **Risks:** `/proc/keys` parsing path is sensitive to format/permissions; fallback stubs return `-ENOTSUP` when feature is compiled out.
- **Study notes:** `%type:desc` and `@<specifier>` parsing is central for CLI/user-specified key references.

## `sources/base-system/cryptsetup/lib/utils_keyring.h`
- **Purpose:** Public internal keyring API and key type enums.
- **Important symbols/config:** `key_serial_t`, `key_type_t`, add/request/read/unlink/lookup functions.
- **Dependencies:** stdint/stddef only.
- **Integration role:** Used by volume key management and any path needing kernel key references.
- **Risks:** Callers must handle `0`, negative values, and `INVALID_KEY` consistently.
- **Study notes:** `keyring_find_keyring_id_by_name` accepts both symbolic and numeric forms.

## `sources/base-system/cryptsetup/lib/utils_loop.c`
- **Purpose:** Loop device allocation/attach/detach/resize and backing-file discovery.
- **Important symbols/config:** `crypt_loop_attach`, `crypt_loop_detach`, `crypt_loop_resize`, `crypt_loop_backing_file`; fallback from `LOOP_CONFIGURE` to legacy ioctls.
- **Dependencies:** loop ioctls (`LOOP_CTL_GET_FREE`, `LOOP_SET_FD`, `LOOP_SET_STATUS64`, `LOOP_SET_CAPACITY`, `LOOP_SET_BLOCK_SIZE`), `/dev/loop-control`, sysfs.
- **Integration role:** Lets regular files participate as block-like devices for cryptsetup workflows.
- **Risks:** Race windows around free-loop selection and open; kernel capability differences require fallback path handling.
- **Study notes:** Autoclear flag is explicitly verified after attach, not assumed.

## `sources/base-system/cryptsetup/lib/utils_loop.h`
- **Purpose:** Loop helper declarations.
- **Important symbols/config:** attach/detach/resize/backing-file/device-check APIs.
- **Dependencies:** `uint64_t`, `size_t`.
- **Integration role:** Consumed mainly by device preparation logic.
- **Risks:** Return conventions are mixed (`int` status vs returned fd in attach).
- **Study notes:** `crypt_loop_attach` returns fd on success, `-1` on failure.

## `sources/base-system/cryptsetup/lib/utils_pbkdf.c`
- **Purpose:** PBKDF default policy, validation, and runtime adjustment of memory/threads/iterations.
- **Important symbols/config:** `default_pbkdf2/default_argon2i/default_argon2id`, `verify_pbkdf_params`, `init_pbkdf_type`, `pbkdf_adjusted_phys_memory_kb`.
- **Dependencies:** crypto backend init, PBKDF limits API, system memory/swap probes, FIPS mode checks.
- **Integration role:** Governs keyslot derivation parameters and benchmark behavior for LUKS1/LUKS2.
- **Risks:** Heuristic memory throttling can diverge from real pressure; strict validation paths may reject borderline configs.
- **Study notes:** `CRYPT_PBKDF_NO_BENCHMARK` flips semantics significantly (forced iterations/memory/threads).

## `sources/base-system/cryptsetup/lib/utils_safe_memory.c`
- **Purpose:** Sensitive-memory allocation, wipe, lock, resize, and size introspection helpers.
- **Important symbols/config:** `crypt_safe_alloc/free/realloc`, `crypt_safe_memzero`, `crypt_safe_memcpy`, internal `safe_allocation` header with `locked` flag.
- **Dependencies:** `mlock/munlock`, backend secure memcpy/memzero hooks.
- **Integration role:** Used by key material paths (keyring reads, volume keys) to reduce secret exposure.
- **Risks:** `mlock` is best-effort (continues unlocked); metadata-header scheme assumes pointer came from safe allocator.
- **Study notes:** Free path wipes payload and marks size sentinel before release.

## `sources/base-system/cryptsetup/lib/utils_storage_wrappers.c`
- **Purpose:** Unified encrypted-storage IO wrapper that can use userspace crypto backend or temporary dm-crypt mapping.
- **Important symbols/config:** `struct crypt_storage_wrapper` (`type` = `NONE/USPACE/DMCRYPT`), `crypt_storage_wrapper_init`, `*_read_decrypt`, `*_encrypt_write`, `crypt_storage_dmcrypt_init`.
- **Dependencies:** device abstraction, dm backend (`dm_create/remove`, target setup), crypto storage backend (`crypt_storage_*`), blockwise IO helpers.
- **Integration role:** Decouples higher-level code from backend choice for encrypted sector reads/writes.
- **Risks:** Temporary dm device lifecycle is failure-sensitive; open flags/read-only propagation must match device state; `DISABLE_USPACE` flag exists in header but is not actively checked here.
- **Study notes:** Offsets in wrapper APIs are relative to `data_offset`; dmcrypt path reads/writes at mapping offset 0.

## `sources/base-system/cryptsetup/lib/utils_storage_wrappers.h`
- **Purpose:** API for storage wrapper init/IO/destroy and backend flags.
- **Important symbols/config:** flags `DISABLE_USPACE`, `DISABLE_KCAPI`, `DISABLE_DMCRYPT`, `OPEN_READONLY`, `LARGE_IV`; type enum.
- **Dependencies:** forward declarations for device/key/crypt_device.
- **Integration role:** Front door for callers needing backend-agnostic encrypted storage access.
- **Risks:** Flag interactions are non-trivial and not encoded by types.
- **Study notes:** Header explicitly documents offsets are relative to `data_offset`.

## `sources/base-system/cryptsetup/lib/utils_wipe.c`
- **Purpose:** Device/file wipe implementation with multiple patterns and optional hardware OPAL erase path.
- **Important symbols/config:** `crypt_wipe_device`, `crypt_wipe`, `wipe_block`, `wipe_zeroout`, `CRYPT_WIPE_SPECIAL` (Gutmann-style multi-pass), `crypt_wipe_hw_opal`.
- **Dependencies:** device abstraction, random generator, blockwise IO, zeroout ioctl, OPAL/LUKS2 internals.
- **Integration role:** Secure erase utility used by API/CLI workflows for metadata/data destruction.
- **Risks:** “special” multi-pass is very expensive and mostly legacy; interruption can leave partial wipe state; zeroout availability cached globally (`static bool`) after first failure.
- **Study notes:** Non-rotational devices auto-downgrade `SPECIAL` to random wipe; progress callback can abort with `-EINTR`.

## `sources/base-system/cryptsetup/lib/volumekey.c`
- **Purpose:** Volume key object lifecycle: allocate, link list management, key description metadata, kernel key upload/drop.
- **Important symbols/config:** `struct volume_key`, `crypt_alloc_volume_key`, `crypt_generate_volume_key`, `crypt_volume_key_set_description[_by_name]`, `crypt_volume_key_upload_kernel_key`.
- **Dependencies:** safe memory helpers, keyring helpers, random source, internal constants (`KEY_NOT_VERIFIED`).
- **Integration role:** Central secret container passed to dm target setup and key management flows.
- **Risks:** Heavy reliance on assertions (invalid usage may abort in debug builds); caller must manage linked-list ownership and kernel key cleanup.
- **Study notes:** Supports adopting external safe-allocated buffers (`crypt_alloc_volume_key_by_safe_alloc` / `pass_safe_alloc`) to avoid extra secret copies.

