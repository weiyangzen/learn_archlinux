# Research: sources/base-system/systemd/src/volatile-root/volatile-root.c

Source group: `group-008893-98ce73e0c789`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/volatile-root/meson.build`

**Purpose**
Build-rule fragment that registers the `systemd-volatile-root` executable for initrd-capable builds.

**Important symbols/configuration**
- `executables += [ ... ]`: appends a program definition to the global executable list.
- `name: 'systemd-volatile-root'`: output binary name.
- `conditions: ['ENABLE_INITRD']`: binary is only built when initrd support is enabled.
- `sources: files('volatile-root.c')`: single translation unit source file.

**Dependencies**
- Relies on shared Meson variables/macros (`executables`, `libexec_template`) defined elsewhere in systemd’s build system.
- Tied directly to `volatile-root.c`.

**Integration role**
- Connects volatile-root runtime logic into the systemd build pipeline.
- Conditional gating suggests this tool is intended for early boot/initrd workflows, not all installations.

**Risks**
- Misconfigured `ENABLE_INITRD` can silently exclude this tool from builds that expect it.
- Hidden coupling to `libexec_template` fields may break behavior if template contract changes.

**Study notes**
- Trace where `libexec_template` is defined to confirm install path, default flags, hardening, and ownership.
- Check initrd target/unit wiring to see when this binary is executed.

---

## `sources/base-system/systemd/src/volatile-root/volatile-root.c`

**Purpose**
Implements `systemd-volatile-root`: converts a mounted root-like path (default `/sysroot`) into either:
- a fully volatile tmpfs root with read-only bind-mounted `/usr` (`VOLATILE_YES`), or
- an overlayfs mount with tmpfs upper/work over the existing lowerdir (`VOLATILE_OVERLAY`).

**Important symbols/configuration**
- `run(int argc, char *argv[])`: main control flow.
- `VolatileMode` / `query_volatile_mode()` / `volatile_mode_from_string()`: mode selection from kernel cmdline, with CLI fallback.
- Path validation:
  - defaults to `/sysroot`,
  - must be non-empty absolute path,
  - cannot be `/`,
  - must be a mount point.
- `make_volatile(const char *path)`:
  - resolves old `/usr` under target root via `chase("/usr", path, CHASE_PREFIX_ROOT, ...)`,
  - mounts tmpfs at `/run/systemd/volatile-sysroot`,
  - bind-mounts old `/usr` into new root and remounts it read-only recursively,
  - unmounts old tree under `path`,
  - moves tmpfs tree onto `path` (`MS_MOVE`).
- `make_overlay(const char *path)`:
  - mounts tmpfs staging dir `/run/systemd/overlay-sysroot`,
  - creates `upper` and `work`,
  - mounts overlay on `path` with `lowerdir=<escaped path>,upperdir=...,workdir=...`.
- Device tracking:
  - `get_block_device_harder()` + `device_path_make_major_minor()` + `symlink(..., "/run/systemd/volatile-root")`
  - preserves reference to underlying block device before overlay obscures it.
- `DEFINE_MAIN_FUNCTION(run);`: systemd macro wiring entry point.
- Tmpfs sizing policy references `TMPFS_LIMITS_ROOTFS` macro in mount options.

**Dependencies**
- Kernel mount API (`mount`, `umount`, recursive unmount helpers).
- Many internal systemd utility modules:
  - mount/path helpers (`mount-util.h`, `mountpoint-util.h`, `path-util.h`)
  - volatile mode parsing (`volatile-util.h`)
  - block-device and devnode helpers (`blockdev-util.h`, `devnum-util.h`)
  - cleanup/logging/string helpers (`alloc-util.h`, `log.h`, `string-util.h`, etc.)
- Requires overlayfs support for overlay mode and initrd/runtime permissions to manipulate mounts.

**Integration role**
- Early-boot filesystem pivot helper for volatile-root behavior controlled by kernel cmdline.
- Bridges boot policy (`volatile=` semantics) with concrete mount namespace transformations.
- Exposes state (`/run/systemd/volatile-root` symlink) for later components that need original backing device info.

**Risks**
- High-impact mount operations: failures can leave boot environment partially transformed.
- Cleanup is best-effort (`umount_recursive`, `rmdir` ignored on failure), so residue under `/run/systemd/*-sysroot` is possible.
- Assumes `/usr` exists in old root for full volatile mode; missing/broken `/usr` aborts.
- Overlay lowerdir escaping uses `shell_escape(path, ",:")`; correctness depends on overlay option parsing expectations.
- Race/error handling is robust but still sensitive to mount namespace state and kernel feature availability.

**Study notes**
- Verify exact `volatile=` cmdline values and mapping in `volatile-util` for full mode matrix.
- Review callers/units that invoke this binary in initrd to understand timing relative to switch-root.
- Check behavior on non-block-backed roots (e.g., network or pseudo FS): code tolerates `r == 0` from `get_block_device_harder()`, but downstream expectations should be confirmed.


