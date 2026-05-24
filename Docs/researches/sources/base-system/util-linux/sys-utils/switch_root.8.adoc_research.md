# Research: sources/base-system/util-linux/sys-utils/switch_root.8.adoc

Source group: `group-009295-81718a52cdce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/sys-utils/swapoff.c`
- Purpose: Implements `swapoff(8)` CLI flow for disabling specific swap targets (`device`, `file`, `LABEL`, `UUID`) or all active swaps.
- Important symbols/configuration: `SWAPOFF_EX_*` bitmask exit codes; `do_swapoff()`, `swapoff_all()`, `swapoff_by()`; `resolve_swapfile_tag()` extends tag resolution to swap files listed in `/proc/swaps`.
- Dependencies: libc/syscalls, `libmount` table/iterators/cache, `blkid` probe via `swapprober.h`, shared helpers from `swapon-common.*`.
- Integration role: Uses shared `mntcache`, shared label/UUID argument lists, and shared table lifecycle (`free_tables()`), matching `swapon`’s infrastructure.
- Risks: Return code composition uses bitwise OR across operations; mixed outcomes require consumers to interpret bit flags correctly. `swapoff_all()` intentionally quiets many errors, so logs may underreport failures unless status is checked.
- Study notes: `--all` first walks `/proc/swaps` (active truth), then `/etc/fstab` (best-effort cleanup/idempotence).

### FILE: `sources/base-system/util-linux/sys-utils/swapon-common.c`
- Purpose: Shared state/utilities for both `swapon` and `swapoff`.
- Important symbols/configuration: Global `mntcache`; cached tables `swaps`/`fstab`; parser error callback; argument accumulators `add_label/add_uuid`.
- Dependencies: `libmount` parsing APIs and cache wiring.
- Integration role: Centralizes table parsing and lookup (`get_swaps()`, `get_fstab()`, `is_active_swap()`) and common diagnostics (`cannot_find()`).
- Risks: Global mutable state is process-global; not thread-safe by design (acceptable for CLI).
- Study notes: `cannot_find()` returns `-1`, so callers mixing with bitmask-style status should account for sign/OR semantics.

### FILE: `sources/base-system/util-linux/sys-utils/swapon-common.h`
- Purpose: Public interface for shared swap helper module.
- Important symbols/configuration: Declares `mntcache`, table accessors, swap match/active checks, and label/UUID list APIs.
- Dependencies: `libmount.h`.
- Integration role: Contract boundary used by `swapon.c` and `swapoff.c`.
- Risks: Exposes global cache pointer; lifecycle discipline (`mnt_new_cache` / `mnt_unref_cache`) is caller responsibility.
- Study notes: Minimal header; behavior details live entirely in `.c`.

### FILE: `sources/base-system/util-linux/sys-utils/swapon.8.adoc`
- Purpose: Man page covering both `swapon` and `swapoff` behavior/options.
- Important symbols/configuration: Detailed options (`--discard`, `--show`, `--fstab`, `--fixpgsz`, etc.), `fstab` semantics, and documented `swapoff` exit codes since v2.36.
- Dependencies: References kernel/userland interfaces (`swapon(2)`, `/proc/swaps`, `/etc/fstab`, filesystem constraints like Btrfs).
- Integration role: User-facing spec that maps closely to option parsing and exit code constants in C sources.
- Risks: Notes include version-dependent behavior; operational scripts should account for old vs new `swapoff` exit-code documentation.
- Study notes: Good source for intended policy precedence (`--options` overrides CLI/defaults, fstab interactions).

### FILE: `sources/base-system/util-linux/sys-utils/swapon.c`
- Purpose: Implements `swapon(8)` for enabling swap, reporting status, and formatting output tables.
- Important symbols/configuration: `struct swapon_ctl`, `struct swap_prop`; discard flags (`SWAP_FLAG_DISCARD*`), priority flags; `swapon_checks()` signature/page-size validation; `swap_reinitialize()` via `mkswap`; `show_table()`/`display_summary()`.
- Dependencies: `libmount`, `libsmartcols`, `blkid` probing, util-linux helpers (`optutils`, `swapheader`, `swapprober`).
- Integration role: Consumes shared swap tables/cache and label/UUID queues from `swapon-common`.
- Risks: `--fixpgsz` may reinitialize swap area (destructive by design). Signature rewrite for suspend markers edits device/file metadata. Complex option interaction handled by exclusivity matrix; misuse can silently alter behavior.
- Study notes: `swapon_all()` overlays per-entry fstab options on global defaults and skips active/noauto/nofail-inaccessible entries intentionally.

### FILE: `sources/base-system/util-linux/sys-utils/switch_root.8.adoc`
- Purpose: Man page for `switch_root(8)` initramfs pivot helper.
- Important symbols/configuration: Critical warning that old root contents are recursively removed.
- Dependencies: Requires `newroot` to be a mount root; mentions bind-mount workaround.
- Integration role: Operational documentation for early-boot handoff to real root/init.
- Risks: High-impact destructive semantics if invoked in wrong context.
- Study notes: Success never returns; failure returns 1.

### FILE: `sources/base-system/util-linux/sys-utils/switch_root.c`
- Purpose: Implements root filesystem switch and init exec for early boot.
- Important symbols/configuration: `recursiveRemove()` (same-device-only deletion), `switchroot()` mount moves (`/dev`, `/proc`, `/sys`, `/run`), `MS_MOVE`, `chroot`, child cleanup of old root when RAMFS/TMPFS.
- Dependencies: mount/umount/chroot syscalls, filesystem magic checks (`statfs_magic.h`), util-linux helpers.
- Integration role: Boot transition utility typically used by initramfs.
- Risks: Recursive delete of old root tree is intentional and dangerous if preconditions are wrong. Move/unmount fallbacks may leave partial state if some mount operations fail.
- Study notes: Child performs cleanup asynchronously after switch; parent proceeds to `execv(init, ...)`.

### FILE: `sources/base-system/util-linux/sys-utils/tunelp.8.adoc`
- Purpose: Man page for deprecated `tunelp` parallel-printer tuning tool.
- Important symbols/configuration: IRQ/timing/polling/status/reset options; multiple kernel-version caveats.
- Dependencies: Linux `lp`/`parport` behavior.
- Integration role: Legacy admin interface retained for compatibility.
- Risks: Several options obsolete or ineffective on newer kernels.
- Study notes: Documentation explicitly flags deprecation-era constraints.

### FILE: `sources/base-system/util-linux/sys-utils/tunelp.c`
- Purpose: Implements deprecated `tunelp` command with ioctl-based LP driver control.
- Important symbols/configuration: Linked-list of queued `struct command` operations; ioctl ops like `LPSETIRQ`, `LPGETSTATUS`, `LPRESET`; switch parsing via `ul_parse_switch`.
- Dependencies: `<linux/lp.h>` ioctls, character-device checks, util-linux parsing/i18n helpers.
- Integration role: Backward-compatibility utility only; maintenance-mode per file header comment.
- Risks: Kernel ioctl compatibility offsets (`0x0600`) and old-kernel behavior handling add legacy complexity; limited validation beyond ioctl failures.
- Study notes: Opens device `O_NONBLOCK` intentionally to avoid blocking when printer error states are configured.

### FILE: `sources/base-system/util-linux/sys-utils/umount.8.adoc`
- Purpose: Comprehensive `umount(8)` reference, including recursive/all-targets/namespace semantics.
- Important symbols/configuration: Option contracts (`-A`, `-R`, `-N`, `-g`, `-l`, etc.), helper behavior, exit-code bit meanings, non-root rules.
- Dependencies: kernel mount tables (`/proc/self/mountinfo`), libmount/helper ecosystem.
- Integration role: Behavioral spec mirrored by `umount.c` option set and exit handling.
- Risks: `--lazy` and `--force` caveats; helper execution affects final status codes.
- Study notes: Useful for scripting around OR-ed exit bits and idempotent shutdown patterns (`--graceful`).

### FILE: `sources/base-system/util-linux/sys-utils/umount.c`
- Purpose: Implements `umount(8)` on top of `libmount` context APIs.
- Important symbols/configuration: `mk_exit_code()` normalization (`quiet`, `graceful` handling), recursive unmount walker (`umount_do_recurse()`), all-targets by `devno`, namespace switching (`-N`), SUID drop/restore env.
- Dependencies: `libmount` core APIs, util-linux env/canonicalization/optutils.
- Integration role: Frontend policy + messaging around libmount engine.
- Risks: Many code paths rely on context reset discipline; mixed return aggregation can exceed 8-bit and is clamped to 255 at exit.
- Study notes: Security model is explicit: restricted users get option filtering and potential privilege drop before retry.

### FILE: `sources/base-system/util-linux/sys-utils/unshare.1.adoc`
- Purpose: Man page for namespace creation/execution tool.
- Important symbols/configuration: Extensive namespace flags; persistent namespace bind mounts; UID/GID mapping modes (`auto`, `subids`, `all`); signal-forwarding/kill-child semantics.
- Dependencies: Linux namespace/kernel features; auxiliary tools (`newuidmap`, `newgidmap`).
- Integration role: Canonical user contract for complex `unshare.c` option matrix.
- Risks: Behavior depends heavily on kernel version/capabilities and mapping policy; persistent namespaces require careful cleanup.
- Study notes: Includes many concrete examples that map directly to implementation branches.

### FILE: `sources/base-system/util-linux/sys-utils/unshare.c`
- Purpose: Implements `unshare(1)` with advanced namespace persistence, ID mapping, and child supervision.
- Important symbols/configuration: `namespace_files[]` binding table; `fork_and_wait()` eventfd sync; mapping pipeline (`map_ids_internal/external`, `add_single_map_range()`); signal forwarding (`--forward-signals`); kill-on-parent-death (`--kill-child`, `prctl`).
- Dependencies: `unshare(2)`, mount/chroot APIs, `/proc/*_map` and `setgroups`, util-linux namespace/cap/env helpers, optional system features (`pidfd`).
- Integration role: Power-user orchestration layer over namespace primitives.
- Risks: Complex privilege transitions and mapping overlap logic are error-prone domains; wrong combinations can fail late. Persistent namespace binding and child synchronization are sensitive to ordering.
- Study notes: Implementation distinguishes parent/child responsibilities carefully for mapping and bind-mount persistence.

### FILE: `sources/base-system/util-linux/sys-utils/wdctl.8.adoc`
- Purpose: Man page for querying/setting hardware watchdog status.
- Important symbols/configuration: Output shaping options (`--output`, `--oneline`, `--flags-only`) plus setters (`--settimeout`, `--setpretimeout`, `--setpregovernor`).
- Dependencies: watchdog device + sysfs availability.
- Integration role: Documents fallback behavior when device is busy/unreadable (sysfs read path).
- Risks: Feature/flag visibility may be incomplete from sysfs-only mode.
- Study notes: Device list allowed; output separated with blank line per device.

### FILE: `sources/base-system/util-linux/sys-utils/wdctl.c`
- Purpose: Implements watchdog introspection/configuration with table/oneline output.
- Important symbols/configuration: `struct wd_device` capability fields, `wdflags[]` map, sysfs resolver `get_sysfs()`, safe-ish device interaction with magic-close `'V'`, setters in `set_watchdog()`, multi-source reads (`read_watchdog_from_sysfs/device`).
- Dependencies: watchdog ioctls (`linux/watchdog.h`), `libsmartcols`, util-linux path/strv helpers.
- Integration role: Bridges ioctl-only and sysfs-only environments, preserving user-visible output contracts.
- Risks: Opening watchdog can arm/rearm hardware; code attempts disarm via magic close and signal blocking but failures could still be operationally sensitive. Fallback logic depends on partial sysfs coverage.
- Study notes: `should_read_from_device()` intentionally avoids device access when `nowayout` suggests risk and sysfs is sufficient.

### FILE: `sources/base-system/util-linux/sys-utils/zramctl.8.adoc`
- Purpose: Man page for zram device discovery, setup, reset, and status.
- Important symbols/configuration: Actions (`--find`, `--size`, `--reset`, status); algorithm and params; output customization; caveats about algorithm list accuracy.
- Dependencies: kernel zram sysfs and device nodes.
- Integration role: Operational spec for `zramctl.c` workflows.
- Risks: Device node existence and kernel module configuration can differ by boot/system.
- Study notes: Typical swap-on-zram lifecycle documented end-to-end.

### FILE: `sources/base-system/util-linux/sys-utils/zramctl.c`
- Purpose: Implements zram control/status CLI with sysfs-driven configuration and smartcols output.
- Important symbols/configuration: `struct zram` state, `zram-control` hot add/remove (`hot_add`, `hot_remove`), mm stats (`mm_stat` or legacy per-attr fallback), actions enum (`A_STATUS/A_CREATE/A_FINDONLY/A_RESET`), flock-based coordination.
- Dependencies: sysfs path helpers, optional systemd device monitor APIs, `libsmartcols`, mountpoint detection.
- Integration role: Primary userspace orchestration for dynamic zram provisioning and inspection.
- Risks: Race windows with udev/device initialization addressed via wait+lock but still operationally delicate. `COMP-RATIO` divides by `mem_used_total`; zero-value edge cases should be watched.
- Study notes: Create flow resets device before applying streams/algorithm/params/disksize, matching kernel constraints that many attributes are mutable only after reset.

