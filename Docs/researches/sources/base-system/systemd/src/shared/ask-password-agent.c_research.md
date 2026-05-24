# Research: sources/base-system/systemd/src/shared/ask-password-agent.c

Source group: `group-008803-72fec449906a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/acl-util.c`
- **Purpose:** Runtime ACL operations without hard link-time dependency on `libacl`; includes ACL parsing, merge/update helpers, and fd/path permission modifiers.
- **Important symbols/config:** `dlopen_libacl()`, `devnode_acl()`, `parse_acl()`, `acls_for_file()`, `fd_add_uid_acl_permission()`, `fd_acl_make_read_only()/writable()`, `inode_type_can_acl()`, `HAVE_ACL` compile gate, runtime `sym_acl_*` dlsym calls.
- **Dependencies:** `sd-dlopen`, `set`, `strv`, `user-util`, fd/path helpers, libacl ABI.
- **Integration role:** Shared ACL utility used by components that need conditional ACL behavior (device nodes, parsed ACL config application, safe chmod-like ACL edits).
- **Risks:** ACL state can change concurrently; behavior differs with/without ACL support; fallback chmod paths are coarser than ACL edits; text ACL parsing around `X` handling is subtle.
- **Study notes:** `parse_acl()` intentionally splits entries into normal/default/“exec-sensitive” buckets; `calc_acl_mask_if_needed()` avoids overwriting explicit mask entries.

## `sources/base-system/systemd/src/shared/acl-util.h`
- **Purpose:** Public ACL helper API and dlsym declarations.
- **Important symbols/config:** `HAVE_ACL` dual-mode header, `DLSYM_PROTOTYPE(...)` externs, cleanup helpers (`acl_freep`, `acl_free_uid_tpp`, etc.), fallback constants/stubs when ACL is unavailable.
- **Dependencies:** `dlfcn-util.h`, `shared-forward.h`, system ACL headers only when enabled.
- **Integration role:** Lets callers compile regardless of ACL build option while exposing richer ACL API when present.
- **Risks:** Callers must handle `-EOPNOTSUPP` stubs in non-ACL builds.
- **Study notes:** Fallback macro values mirror expected ACL constants to keep callers buildable.

## `sources/base-system/systemd/src/shared/acpi-fpdt.c`
- **Purpose:** Extract firmware/bootloader timing from ACPI FPDT.
- **Important symbols/config:** `acpi_get_boot_usec()`, fast path `acpi_get_boot_usec_kernel_parsed()` via `/sys/firmware/acpi/fpdt/...`, fallback raw parser using `/sys/firmware/acpi/tables/FPDT` + `/dev/mem`.
- **Dependencies:** file I/O helpers, time constants, ACPI packed structs.
- **Integration role:** Provides low-level boot timing source for higher-level boot timestamp reporting.
- **Risks:** `/dev/mem` fallback may be unavailable/restricted; strict validation may reject vendor-quirky tables; assumes sane nanosecond ranges.
- **Study notes:** Fallback is only used on `-ENOENT` from sysfs path (kernel too old for parsed interface).

## `sources/base-system/systemd/src/shared/acpi-fpdt.h`
- **Purpose:** Minimal API surface for FPDT timing.
- **Important symbols/config:** `acpi_get_boot_usec(usec_t *ret_loader_start, usec_t *ret_loader_exit)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Decouples callers from ACPI parsing internals.
- **Risks:** Caller must handle negative errno cases (`-ENODATA`, `-EINVAL`, etc.).
- **Study notes:** Returns microseconds, not nanoseconds.

## `sources/base-system/systemd/src/shared/apparmor-util.c`
- **Purpose:** Runtime AppArmor capability probing and `libapparmor` symbol loading.
- **Important symbols/config:** `mac_apparmor_use()` cached probe, `dlopen_libapparmor()`, `HAVE_APPARMOR` gate, `sym_aa_*` pointers.
- **Dependencies:** `/sys/module/apparmor/parameters/enabled`, `sd-dlopen`, `fileio`.
- **Integration role:** Central toggle for AppArmor-dependent code paths.
- **Risks:** Cached decision is process-lifetime; if kernel module state changes at runtime, cache may stale.
- **Study notes:** Probe requires both kernel “enabled” and successful userspace lib loading.

## `sources/base-system/systemd/src/shared/apparmor-util.h`
- **Purpose:** AppArmor dlsym/API declarations with no-AppArmor fallback.
- **Important symbols/config:** `mac_apparmor_use()`, `dlopen_libapparmor()`, cleanup helpers for `aa_features*` and `aa_policy_cache*`.
- **Dependencies:** `<sys/apparmor.h>` only under `HAVE_APPARMOR`.
- **Integration role:** Compile-time abstraction layer for optional AppArmor.
- **Risks:** In non-AppArmor builds, `mac_apparmor_use()` hard-false.
- **Study notes:** Keeps call sites simple by always exporting same top-level functions.

## `sources/base-system/systemd/src/shared/ask-password-agent.c`
- **Purpose:** Manage lifecycle of background TTY ask-password agent process.
- **Important symbols/config:** static `PidRef agent_pidref`, `ask_password_agent_open()`, `ask_password_agent_close()`, `ask_password_agent_open_if_enabled()`.
- **Dependencies:** `fork_agent()`, `shall_fork_agent()`, bus transport enum.
- **Integration role:** Shared helper used by clients that may need asynchronous password prompt watcher.
- **Risks:** Singleton PID ref in-process; misuse across unusual lifecycle contexts could leak/kill wrong process if not coordinated.
- **Study notes:** Agent only started for local transport and when ask-password feature is enabled.

## `sources/base-system/systemd/src/shared/ask-password-agent.h`
- **Purpose:** API for opening/closing ask-password agent.
- **Important symbols/config:** `ask_password_agent_open[_if_enabled]()`, `ask_password_agent_close()`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Small façade for callers.
- **Risks:** Caller responsible for matching close semantics.
- **Study notes:** `open_if_enabled` encodes common local-transport gate logic.

## `sources/base-system/systemd/src/shared/ask-password-api.c`
- **Purpose:** Full password acquisition framework (credential, keyring cache, TTY, Plymouth, and agent protocol).
- **Important symbols/config:** `AskPasswordFlags` behavior gates, keyring cache env vars (`SYSTEMD_ASK_PASSWORD_KEYRING_TIMEOUT_SEC`, `..._TYPE`), core entrypoints `ask_password_tty()`, `ask_password_plymouth()`, `ask_password_agent()`, `ask_password_auto()`.
- **Dependencies:** keyutils/keyctl, inotify, signalfd/poll, tty termios, unix datagram sockets + SCM_CREDENTIALS, credential API, filesystem/runtime-dir helpers.
- **Integration role:** Core reusable mechanism for interactive/non-interactive secret retrieval across systemd tools/services.
- **Risks:** Complex state machine; multiple timeout/cancel channels; protocol parsing must stay strict; secure erase paths must remain intact.
- **Study notes:** Acquisition precedence in `ask_password_auto()` is deliberate: credential first, then cached/keyring shortcuts, then TTY, then agent.

## `sources/base-system/systemd/src/shared/ask-password-api.h`
- **Purpose:** Public types and entrypoints for password querying.
- **Important symbols/config:** `AskPasswordFlags`, `AskPasswordRequest`, APIs for tty/plymouth/agent/auto plus `acquire_user_ask_password_directory()`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Contract for all password-consuming callers.
- **Risks:** Callers must interpret standard errno contract (`-ETIME`, `-EUNATCH`, `-ECANCELED`, etc.).
- **Study notes:** `AskPasswordRequest` separates mostly-static metadata from runtime flags.

## `sources/base-system/systemd/src/shared/async.c`
- **Purpose:** Run potentially blocking ops asynchronously via fork/clone-based children (no pthread dependency).
- **Important symbols/config:** `asynchronous_sync()`, `asynchronous_fsync()`, `asynchronous_close()`, `asynchronous_rm_rf()`, `NEED_DOUBLE_FORK`.
- **Dependencies:** `pidref_safe_fork[_full]`, `clone_with_nested_stack`, reaper detection, signal/process helpers.
- **Integration role:** Protects main threads/processes (notably pid1-style contexts) from blocking syscalls.
- **Risks:** Clone child constraints (no malloc) are critical; async close semantics are best-effort; detached `rm -rf` failures are only logged.
- **Study notes:** `asynchronous_close()` uses `CLONE_FILES` so child shares fd table and can close parent fd asynchronously.

## `sources/base-system/systemd/src/shared/async.h`
- **Purpose:** Declarations and rationale for async helpers.
- **Important symbols/config:** API list plus cleanup macro `DEFINE_TRIVIAL_CLEANUP_FUNC(int, asynchronous_close)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Shared interface used by modules needing non-blocking side operations.
- **Risks:** Consumers must understand returned fd invalidation contract for `asynchronous_close`.
- **Study notes:** Header comment explains malloc-lock deadlock hazards motivating no-thread design.

## `sources/base-system/systemd/src/shared/barrier.c`
- **Purpose:** FD-based synchronization barrier for parent/child or process peers with abort semantics.
- **Important symbols/config:** `barrier_create/destroy/set_role/place/abort/wait/sync...`, internal `barrier_write/read`, eventfd + pipe pairing.
- **Dependencies:** `eventfd`, `pipe2`, `ppoll_usec`, fd helpers.
- **Integration role:** Low-level IPC synchronization primitive safer across process boundaries than in-memory mutexes.
- **Risks:** Correct role setup after fork/clone is mandatory; fatal I/O errors force abort state; pipe-hup implicit abort semantics are nuanced.
- **Study notes:** Exit-abort handling is intentionally ordered to not overwrite already-queued real barriers.

## `sources/base-system/systemd/src/shared/barrier.h`
- **Purpose:** Barrier struct/state constants and API.
- **Important symbols/config:** `Barrier` struct, abort-state sentinels (`BARRIER_*`), role enum, inline state predicates.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Exposes portable barrier contract to users.
- **Risks:** Requires initialization with `BARRIER_NULL` and lifecycle discipline.
- **Study notes:** Counter is signed with bias values to encode both queue depth and terminal abort states.

## `sources/base-system/systemd/src/shared/base-filesystem.c`
- **Purpose:** Create minimal base rootfs directories/symlinks (including architecture-specific `/lib64` handling).
- **Important symbols/config:** static `table[]` of `BaseFilesystem`, flags `BASE_FILESYSTEM_*`, `base_filesystem_create_fd()` and wrapper `base_filesystem_create()`.
- **Dependencies:** path/fd/user helpers, compile-time architecture macros.
- **Integration role:** Early boot/image prep utility for making incomplete rootfs usable.
- **Risks:** Arch-specific linker-path assumptions are sensitive; partial rootfs/readonly roots produce tolerated failures depending on flags.
- **Study notes:** “Empty filesystem” detection via marker entries controls whether some compatibility links are created.

## `sources/base-system/systemd/src/shared/base-filesystem.h`
- **Purpose:** Public entrypoints for base filesystem creation.
- **Important symbols/config:** `base_filesystem_create_fd()`, `base_filesystem_create()`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Called by setup code operating on root trees.
- **Risks:** Caller chooses ownership uid/gid; wrong values can break boot.
- **Study notes:** FD variant enables operation on pre-opened roots/chroots.

## `sources/base-system/systemd/src/shared/battery-util.c`
- **Purpose:** Determine AC/battery status and low-battery state from udev/sysfs power_supply data.
- **Important symbols/config:** `on_ac_power()`, `battery_is_discharging_and_low()`, threshold `BATTERY_LOW_CAPACITY_LEVEL=5`, helpers for USB-C sink/source and battery filtering.
- **Dependencies:** `sd-device` enumerators, device sysattr helpers.
- **Integration role:** Power-policy decisions (e.g., suspend/hibernate behavior) depend on these signals.
- **Risks:** Firmware/sysfs inconsistencies are common; code intentionally uses conservative assumptions and logs ambiguity.
- **Study notes:** USB power supplies in source mode are excluded to avoid false “on AC” positives.

## `sources/base-system/systemd/src/shared/battery-util.h`
- **Purpose:** Export battery/AC query helpers.
- **Important symbols/config:** `on_ac_power()`, `battery_is_discharging_and_low()`, battery enumeration/capacity helpers.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Shared contract for power-aware modules.
- **Risks:** Return values are heuristic across diverse hardware.
- **Study notes:** `battery_enumerator_new()` already applies filters (`type=Battery`, `present=1`, non-device scope).

## `sources/base-system/systemd/src/shared/binfmt-util.c`
- **Purpose:** Detect writable `binfmt_misc` and disable all handlers safely.
- **Important symbols/config:** `binfmt_mounted_and_writable()`, `disable_binfmt()`.
- **Dependencies:** `/proc/sys/fs/binfmt_misc`, fs-type checks (`BINFMTFS_MAGIC`), write helper.
- **Integration role:** Shutdown/cleanup path to unregister format handlers that may pin filesystems.
- **Risks:** Autofs/read-only/proc-bind edge cases; function intentionally treats many failure modes as “not mounted/writable”.
- **Study notes:** Handles special `-ELOOP` automount behavior explicitly.

## `sources/base-system/systemd/src/shared/binfmt-util.h`
- **Purpose:** Minimal binfmt utility API.
- **Important symbols/config:** function declarations only.
- **Dependencies:** none beyond standard headers.
- **Integration role:** Used where binfmt lifecycle management is needed.
- **Risks:** Caller should treat “false” as normal non-availability.
- **Study notes:** No state, purely probe/action functions.

## `sources/base-system/systemd/src/shared/bitmap.c`
- **Purpose:** Small dynamic bitmap implementation for enum-like sparse sets.
- **Important symbols/config:** `bitmap_set/unset/isset/iterate/equal`, max entry guard `0xffff`, iterator end sentinel `BITMAP_END`.
- **Dependencies:** alloc/memory utils.
- **Integration role:** Lightweight internal set representation where hash/set overhead is unnecessary.
- **Risks:** Hard max entry may surprise callers; no thread safety.
- **Study notes:** Equality ignores trailing zero-extended segments (logical equivalence over storage shape).

## `sources/base-system/systemd/src/shared/bitmap.h`
- **Purpose:** Bitmap type and API plus iteration macros.
- **Important symbols/config:** `Bitmap` struct, `BITMAP_FOREACH`, cleanup helper.
- **Dependencies:** `iterator.h`, `shared-forward.h`.
- **Integration role:** Public utility contract for many shared modules.
- **Risks:** Iterator expects caller-managed `Iterator` lifecycle (or macro use).
- **Study notes:** `_pure_` annotations on query funcs document side-effect-free behavior.

## `sources/base-system/systemd/src/shared/blkid-util.c`
- **Purpose:** Runtime `libblkid` symbol loading plus convenience parsers for UUID/type/field conversion.
- **Important symbols/config:** `dlopen_libblkid()`, `blkid_partition_get_*_id128()`, `blkid_probe_lookup_value_*()`, `HAVE_BLKID` gate.
- **Dependencies:** `sd-dlopen`, `sd-id128`, parse utilities, libblkid ABI.
- **Integration role:** Central optional blkid bridge for storage/probing code.
- **Risks:** Runtime symbol availability mismatch; helpers return `-ENXIO` for missing fields (callers must handle).
- **Study notes:** Uses dynamic loading to keep hard dependency optional.

## `sources/base-system/systemd/src/shared/blkid-util.h`
- **Purpose:** `libblkid` dlsym declarations and helper API.
- **Important symbols/config:** many `extern DLSYM_PROTOTYPE(...)`, safeprobe symbolic result enum (`_BLKID_SAFEPROBE_*`), cleanup function for `blkid_probe`.
- **Dependencies:** `<blkid.h>` under `HAVE_BLKID`.
- **Integration role:** Typed façade over raw blkid API numbers/strings.
- **Risks:** Available only in `HAVE_BLKID` build sections.
- **Study notes:** Safeprobe enum avoids magic numbers at call sites.

## `sources/base-system/systemd/src/shared/blockdev-list.c`
- **Purpose:** Enumerate block devices with filter flags; optionally print or return structured metadata.
- **Important symbols/config:** `blockdev_list()`, `BlockDevListFlags`, helpers `blockdev_get_prop()` and `blockdev_get_subsystem()`.
- **Dependencies:** `sd-device` enumerator, blockdev/root helpers, string/terminal utils.
- **Integration role:** Discovery layer for commands/features needing candidate block devices.
- **Risks:** Sysfs properties may be absent/stale; filtering decisions (root, zram, RO, size) can hide devices unexpectedly.
- **Study notes:** API supports “print-only” mode when output pointers are `NULL`.

## `sources/base-system/systemd/src/shared/blockdev-list.h`
- **Purpose:** Block-device listing flags, result struct, and cleanup functions.
- **Important symbols/config:** `BlockDevListFlags`, `BlockDevice`, `BLOCK_DEVICE_NULL`, `blockdev_list()`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Data contract for block device inventory.
- **Risks:** Some fields use sentinel defaults (`UINT64_MAX`, `-1`) and require caller interpretation.
- **Study notes:** Metadata fields are optional/populated only with `BLOCKDEV_LIST_METADATA`.

## `sources/base-system/systemd/src/shared/blockdev-util.c`
- **Purpose:** Core block-device resolution/manipulation utilities (whole-disk lookup, originating device tracing, encryption detection, partition ops, root-device detection).
- **Important symbols/config:** `block_device_new_from_fd/path`, `block_get_whole_disk`, `block_device_get_originating`, `blockdev_partscan_enabled`, `fd_is_encrypted/path_is_encrypted`, `block_device_{add,remove,resize}_partition`, `blockdev_get_root`, `partition_node_of`.
- **Dependencies:** `sd-device`, sysfs traversal, btrfs helper integration, `ioctl(BLKPG/BLKSSZGET/BLKGETSIZE64)`, flock.
- **Integration role:** Foundational storage utility layer used by multiple storage-facing modules.
- **Risks:** Kernel-version-dependent partscan logic is complex; stacked DM topologies may be ambiguous (`-ENOTUNIQ`); recursive sysfs traversal capped by depth.
- **Study notes:** `blockdev_partscan_enabled()` contains explicit compatibility matrix for evolving kernel flags and sysattrs.

## `sources/base-system/systemd/src/shared/blockdev-util.h`
- **Purpose:** Public block-device utility API and path-format macros.
- **Important symbols/config:** `BlockDeviceLookupFlags`, `SYS_BLOCK_PATH_MAX`, `xsprintf_sys_block_path`, all lookup/manipulation declarations.
- **Dependencies:** `shared-forward.h`, `stdio-util.h`, sysmacros.
- **Integration role:** Shared interface consumed across disk, fs, image, and boot utilities.
- **Risks:** Caller must pick lookup flags carefully (`BACKING`, `WHOLE_DISK`, `ORIGINATING`) to avoid semantic mismatch.
- **Study notes:** Header cleanly separates devnum resolution, topology chasing, and ioctl-based mutation calls.

## `sources/base-system/systemd/src/shared/bond-util.c`
- **Purpose:** String↔enum mappings for Linux bonding options.
- **Important symbols/config:** tables and `DEFINE_STRING_TABLE_LOOKUP` for mode, xmit hash policy, LACP rate, ad select, fail_over_mac, arp validate/all_targets, primary_reselect.
- **Dependencies:** `string-table.h`.
- **Integration role:** Parser/serializer support for network configuration layers.
- **Risks:** Mapping drift if kernel adds modes and table is not updated.
- **Study notes:** Pure translation layer, no runtime I/O or kernel calls.

## `sources/base-system/systemd/src/shared/bond-util.h`
- **Purpose:** Bonding enums/constants and lookup declarations.
- **Important symbols/config:** typed enums backed by kernel constants (`if_bonding.h`), `NETDEV_BOND_ARP_TARGETS_MAX`, lookup declarations.
- **Dependencies:** Linux bonding header, `shared-forward.h`.
- **Integration role:** Strongly typed bonding configuration vocabulary for higher-level netdev code.
- **Risks:** Kernel/userspace constant mismatches across very old headers.
- **Study notes:** Invalid enum sentinel values standardize parse failure handling.

## `sources/base-system/systemd/src/shared/boot-entry.c`
- **Purpose:** Derive/validate boot entry token used for boot artifact naming/selection.
- **Important symbols/config:** token strategies (`AUTO`, `MACHINE_ID`, `OS_IMAGE_ID`, `OS_ID`, `LITERAL`), `boot_entry_token_ensure[_at]()`, `parse_boot_entry_token_type()`, `entry-token` file lookup precedence.
- **Dependencies:** os-release parser, machine-id type (`sd_id128_t`), filesystem chase/open helpers.
- **Integration role:** Provides deterministic token resolution logic for boot entry generation tools.
- **Risks:** Missing machine-id or os-release fields yields `-EUNATCH`; literal token must pass strict filename-safe check.
- **Study notes:** `AUTO` path intentionally reorders machine-id vs os-release depending on `machine_id_is_random`.

## `sources/base-system/systemd/src/shared/boot-entry.h`
- **Purpose:** Boot entry token type/API definitions.
- **Important symbols/config:** `BootEntryTokenType`, validation and ensure functions, parser, lookup declarations.
- **Dependencies:** `sd-id128.h`, `shared-forward.h`.
- **Integration role:** Shared contract for CLI/config consumers that need token policy.
- **Risks:** Caller must initialize/free `token` pointer correctly (`parse_boot_entry_token_type()` may free existing value on success).
- **Study notes:** `_at` variant supports alternate roots via `rfd`.

## `sources/base-system/systemd/src/shared/boot-timestamps.c`
- **Purpose:** Compute firmware and bootloader dual timestamps from boot timing sources.
- **Important symbols/config:** `boot_timestamps()`, source priority `acpi_get_boot_usec()` then `efi_loader_get_boot_usec()`.
- **Dependencies:** ACPI FPDT helper, EFI loader helper, dual timestamp/time utils.
- **Integration role:** Converts low-level boot duration data into absolute/realtime and monotonic timeline points.
- **Risks:** If both timing backends unavailable, caller receives backend error; arithmetic assumes sane monotonic/realtime relationship.
- **Study notes:** Monotonic outputs are represented as offsets relative to current monotonic timestamp semantics.

## `sources/base-system/systemd/src/shared/boot-timestamps.h`
- **Purpose:** Declaration for boot timestamp synthesis API.
- **Important symbols/config:** `boot_timestamps(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Simple interface for boot-time reporting paths.
- **Risks:** Requires non-NULL `firmware` and `loader` outputs.
- **Study notes:** Caller can pass `NULL` for “now” input to have function sample current time internally.

