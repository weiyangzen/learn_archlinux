# Research: sources/base-system/systemd/src/shutdown/detach-loopback.h

Source group: `group-008829-5237be4ac4e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shutdown/detach-dm.c`
- **Purpose:** Enumerate and detach device-mapper block devices (`/dev/dm-*`) during late shutdown.
- **Important symbols/configuration:** `DeviceMapper`, `dm_list_get()`, `delete_dm()`, `dm_points_list_detach()`, `dm_detach_all()`. Uses `DM_DEV_REMOVE` ioctl on `/dev/mapper/control`.
- **Dependencies:** `sd-device` enumerator, linux `dm-ioctl.h`, systemd list/memory/fd/error helpers, `sync_with_progress()` from `shutdown.c`, block-device helpers to detect `/` and `/usr`.
- **Integration role:** Called from shutdown loop in `shutdown.c`; reports progress via `changed` and number of failures (remaining devices).
- **Risks:** Skips only exact root/usr backing device numbers; layered mappings may still be tricky. Removal can fail for busy mappings. Behavior depends on DM control node availability.
- **Study notes:** Pattern matches MD/loop detach modules: enumerate → skip OS backing storage → best-effort sync → detach → retry via caller loop.

## `sources/base-system/systemd/src/shutdown/detach-dm.h`
- **Purpose:** Public interface for DM detachment in shutdown code.
- **Important symbols/configuration:** `int dm_detach_all(bool *changed, bool last_try);`
- **Dependencies:** `shared-forward.h` for `bool`.
- **Integration role:** Imported by `shutdown.c` to coordinate iterative teardown.
- **Risks:** Minimal; contract semantics (`changed`, `last_try`) must stay consistent with callers.
- **Study notes:** Simple module boundary: implementation hidden in `.c`.

## `sources/base-system/systemd/src/shutdown/detach-loopback.c`
- **Purpose:** Detach loop devices backing files during shutdown.
- **Important symbols/configuration:** `LoopbackDevice`, `loopback_list_get()`, `delete_loopback()`, `loopback_points_list_detach()`, `loopback_detach_all()`. Uses `LOOP_CLR_FD`, `LOOP_GET_STATUS64`, `LOOP_SET_STATUS64`, `LO_FLAGS_AUTOCLEAR`.
- **Dependencies:** `sd-device`, linux `loop.h`, optional Valgrind memcheck annotations, block-device helpers (`get_block_device_harder`, `block_get_whole_disk`), `sync_with_progress()`.
- **Integration role:** One teardown stage in `shutdown.c` retry loop.
- **Risks:** Busy loop devices return `-EBUSY`; code may only set autoclear and rely on later close lifecycle. Root/usr comparison is whole-disk based; still possible corner cases with complex stacking.
- **Study notes:** Return semantics are nuanced: `>0` means real detach/change, `<0` fail/busy, `0` often “already gone/nothing to do”.

## `sources/base-system/systemd/src/shutdown/detach-loopback.h`
- **Purpose:** Expose loop detachment entrypoint.
- **Important symbols/configuration:** `int loopback_detach_all(bool *changed, bool last_try);`
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Used by `shutdown.c`.
- **Risks:** Interface misuse if caller ignores `changed` semantics.
- **Study notes:** Mirrors detach module header pattern.

## `sources/base-system/systemd/src/shutdown/detach-md.c`
- **Purpose:** Stop Linux MD RAID arrays during shutdown.
- **Important symbols/configuration:** `RaidDevice`, `md_list_get()`, `delete_md()`, `md_points_list_detach()`, `md_detach_all()`. Uses `STOP_ARRAY` ioctl.
- **Dependencies:** `sd-device`, `md_u.h`, systemd helpers, `sync_with_progress()`.
- **Integration role:** Shutdown teardown phase for md arrays after loop detach and before DM detach (in current call order).
- **Risks:** Relies on udev `MD_LEVEL` property to detect “container” arrays; if missing, assumes regular MD and may attempt stop. Busy/open arrays fail and are retried by outer loop.
- **Study notes:** Good example of graceful degradation when optional userspace metadata (mdadm-set property) is absent.

## `sources/base-system/systemd/src/shutdown/detach-md.h`
- **Purpose:** Expose MD stop API to shutdown orchestrator.
- **Important symbols/configuration:** `int md_detach_all(bool *changed, bool last_try);`
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Imported by `shutdown.c`.
- **Risks:** None beyond API contract consistency.
- **Study notes:** Identical shape to other detach headers.

## `sources/base-system/systemd/src/shutdown/detach-swap.c`
- **Purpose:** Enumerate active swaps and deactivate them (`swapoff`) during shutdown.
- **Important symbols/configuration:** `swap_list_get()`, `swap_points_list_off()`, `swapoff_all()`, internal `swap_device_free()`.
- **Dependencies:** `libmount` (loaded via `dlopen_libmount` and `sym_*`), `<sys/swap.h>`, list/log/error helpers.
- **Integration role:** Called in shutdown loop between unmount and block-device detach operations.
- **Risks:** Parsing failures or libmount loading failures abort this stage. Device disappearance is tolerated; other failures count as remaining work.
- **Study notes:** Supports testability via `swap_list_get(swaps_path, ...)` (custom file input).

## `sources/base-system/systemd/src/shutdown/detach-swap.h`
- **Purpose:** Public API and test-visible data shape for swap handling.
- **Important symbols/configuration:** `swapoff_all()`, `SwapDevice` struct, `swap_list_get()`, `swap_devices_list_free()`.
- **Dependencies:** `shared-forward.h`, `list.h`.
- **Integration role:** Used by runtime shutdown and unit tests.
- **Risks:** Exported test struct couples tests to list node layout.
- **Study notes:** Explicit “exported just for testing” comment documents intentional surface area.

## `sources/base-system/systemd/src/shutdown/meson.build`
- **Purpose:** Build wiring for shutdown binary and tests.
- **Important symbols/configuration:** `conf.get('HAVE_LIBMOUNT')` gate; `shutdown_detach_sources`; targets `systemd-shutdown`, `systemd-shutdown.standalone`, `test-umount`.
- **Dependencies:** Requires libmount cflags/deps; links static libs for standalone flavor.
- **Integration role:** Ensures detach/umount modules are compiled into shutdown executables; disables whole subdir if libmount unavailable.
- **Risks:** Hard gate means no shutdown subdir build without libmount.
- **Study notes:** `extract` list pulls specific sources into libexec template; tests reuse same detach/umount sources.

## `sources/base-system/systemd/src/shutdown/shutdown.c`
- **Purpose:** Main PID1 shutdown executable orchestrating process kill, unmount/swap/device teardown, optional exitrd handoff, and final reboot/poweroff/halt/kexec.
- **Important symbols/configuration:**  
  `parse_argv()`, `sync_with_progress()`, `sync_making_progress()`, `init_watchdog()`, `notify_supervisor()`, `sleep_until_minimum_uptime()`, `main()`.  
  Constants: `SYNC_PROGRESS_ATTEMPTS=3`, `SYNC_TIMEOUT_USEC=10s`, `DEFAULT_MINIMUM_UPTIME_USEC=15s`.  
  Env knobs: `WATCHDOG_PID/DEVICE/USEC`, `MINIMUM_UPTIME_USEC`.
- **Dependencies:** Many systemd subsystems (logging, cgroup, watchdog, reboot, LUO, execute_directories), detach modules (`umount`, `swap`, `loop`, `md`, `dm`), kernel APIs (`reboot`, mount namespace ops).
- **Integration role:** Central coordinator; repeatedly calls teardown modules using shared `changed/last_try` protocol until quiescence or no progress.
- **Risks:** Complex control flow with many best-effort paths; partial teardown tolerated. Safety depends on robust “no progress” detection and retry logic. Must run as PID1. Timeout handling kills helper children to avoid hangs.
- **Study notes:** Two sync phases (before and near end) are intentional data-integrity safeguards. Exitrd switch (`/run/initramfs/shutdown`) changes responsibility boundary to initramfs shutdown binary.

## `sources/base-system/systemd/src/shutdown/shutdown.h`
- **Purpose:** Share sync helper used by detach modules.
- **Important symbols/configuration:** `int sync_with_progress(int fd);`
- **Dependencies:** None beyond declaration.
- **Integration role:** Decouples sync implementation from detach modules.
- **Risks:** Callers assume negative fd means global sync behavior.
- **Study notes:** Key cross-module hook for bounded sync behavior.

## `sources/base-system/systemd/src/shutdown/test-umount.c`
- **Purpose:** Unit/integration-style tests for parsing mountinfo and swaps input.
- **Important symbols/configuration:** `test_mount_points_list_one()`, `TEST(mount_points_list)`, `test_swap_list_one()`, `TEST(swap_list)`, `DEFINE_TEST_MAIN(LOG_DEBUG)`.
- **Dependencies:** `umount.c` and `detach-swap.c` exported test interfaces, testdata lookup helpers.
- **Integration role:** Validates parser robustness with real/provided fixtures (`empty`, `garbled`, `rhbug` sample, `example.swaps`).
- **Risks:** Limited scope; does not validate actual unmount/swapoff syscalls, mostly parser behavior.
- **Study notes:** Handles privilege-related swap parsing failure path (`ERRNO_IS_PRIVILEGE`) gracefully.

## `sources/base-system/systemd/src/shutdown/umount.c`
- **Purpose:** Enumerate mount points and unmount them safely with remount-readonly and timeout-protected child processes.
- **Important symbols/configuration:**  
  `mount_points_list_get()`, `remount_with_timeout()`, `umount_with_timeout()`, `mount_points_list_umount()`, `umount_all_once()`, `umount_all()`, `log_umount_blockers()`.  
  Policies: skip API/ignored mounts, skip unmounting `/` `/usr` and `/run/initramfs*`, optionally move busy leaf mounts to `/run/shutdown/mounts/<random>`.
- **Dependencies:** libmount parsing helpers, mount/fstab/fs utilities, process/pid helpers, random/path/chase utilities, container detection.
- **Integration role:** First major teardown stage in `shutdown.c`; feeds retry loop via failure counts and `changed`.
- **Risks:** Remount/unmount done in child with timeout, but forced/lazy behavior may leave semantic edge cases. Busy-mount move strategy is powerful but complex; relies on fresh mount table passes.
- **Study notes:** List order is newest-first (`LIST_PREPEND` while iterating mount table), then repeated passes handle dependencies created by moves.

## `sources/base-system/systemd/src/shutdown/umount.h`
- **Purpose:** Public API and test-visible struct for mount teardown.
- **Important symbols/configuration:** `umount_all()`, `MountPoint` struct, `mount_points_list_get()`, `mount_points_list_free()`.
- **Dependencies:** `shared-forward.h`, `list.h`.
- **Integration role:** Used by `shutdown.c` and `test-umount.c`.
- **Risks:** Exporting internal struct fields for tests can constrain refactors.
- **Study notes:** Encodes per-mount execution policy fields (`try_remount_ro`, `umount_lazily`, `umount_move_if_busy`) that drive shutdown behavior.

