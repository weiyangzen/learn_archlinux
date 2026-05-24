# Research: sources/base-system/systemd/src/fsck/meson.build

Source group: `group-008638-c40fb7cacd8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/fsck/fsck.c`

### Purpose
`systemd-fsck` is the early-boot filesystem check launcher used by systemd. It decides whether to run `fsck`, constructs safe arguments, optionally renders progress, interprets fsck exit flags, and may trigger reboot handling.

### Important symbols and configuration
- Enums:
  - `FSCKMode`: `AUTO`, `FORCE`, `SKIP` (from kernel cmdline/credentials).
  - `FSCKRepair`: `NO`, `YES`, `PREEN` (mapped to `-n/-y/-a`).
- Global args:
  - `arg_mode` default `FSCK_AUTO`
  - `arg_repair` default `FSCK_REPAIR_PREEN`
- Input configuration:
  - Kernel cmdline keys: `fsck.mode=`, `fsck.repair=`, legacy `fastboot`, `forcefsck`.
  - Credentials: `fsck.mode`, `fsck.repair`.
- Core flow:
  - `run()` handles arg parsing, root-vs-explicit-device detection, fsck availability checks, fork/exec, progress handling, exit interpretation.
- Progress path:
  - `process_progress()` parses `fsck -C` progress stream and throttles console updates (50ms).
  - `fsck_progress_socket()` tries `/run/systemd/fsck.progress` first; otherwise local pipe.
- Boot integration:
  - `start_target()` calls systemd manager `StartUnitReplace` via D-Bus, used for reboot escalation on specific fsck flags.

### Dependencies
- Systemd internal libs/utilities: bus helpers, device discovery (`sd-device`), cmdline parsing, process/pid wrappers, fsck util constants/flags, logging.
- External runtime tools/interfaces:
  - `fsck` executable (`execvp("fsck", ...)`)
  - `/dev/console`, `/run/systemd/show-status`, `/run/systemd/fsck.progress`
  - D-Bus system bus/systemd manager
- Build-time headers imply tight coupling to systemd core utility layer.

### Integration role
- Sits in boot pipeline as the policy/launcher wrapper around util-linux fsck.
- Bridges kernel/credential policy to concrete fsck CLI flags.
- Coordinates with systemd job system (`StartUnitReplace`) when fsck signals reboot-required conditions.
- Writes `/run/systemd/quotacheck` when errors were corrected, likely signaling later quota-related maintenance.

### Risks and edge cases
- Parsing robustness:
  - Invalid cmdline/credential values are logged and ignored; defaults continue.
- Device detection assumptions:
  - Root check skips if `major(st_dev) == 0` (virtual/btrfs comment); behavior depends on kernel/device semantics.
- Writable-root shortcut:
  - `utimensat("/") == 0` implies writable root and skips fsck; avoids unnecessary checks but could mask intent in unusual mount states.
- Progress I/O:
  - Non-blocking console lock can skip progress display if lock unavailable.
  - Any output stream failure in progress path returns early (`-EIO`), but main fsck completion still proceeds.
- Exit-status handling:
  - Bitmask logic is critical; nontrivial conditions decide reboot trigger vs warning vs success.
  - Root-device context changes response (reboot target only when checking root).

### Study notes
- Track definitions of `FSCK_*` exit bits in `fsck-util.h` to confirm exact semantics.
- Verify interaction point with unit files that invoke `systemd-fsck` (not shown here).
- Compare with util-linux fsck behavior (`-l`, `-M`, `-T`, `-Cfd`) for compatibility details.
- D-Bus call `StartUnitReplace` with `SPECIAL_BASIC_TARGET` is key to understanding boot-stage replacement behavior.

---

## `sources/base-system/systemd/src/fsck/meson.build`

### Purpose
Defines build integration for the fsck helper executable.

### Important symbols/configuration
- Adds one entry to `executables` using `libexec_template`:
  - `name: 'systemd-fsck'`
  - `sources: files('fsck.c')`

### Dependencies
- Meson variables from parent build context:
  - `executables`
  - `libexec_template`
- Relies on surrounding systemd build scripts for linker flags, install paths, and shared compile settings.

### Integration role
- Registers `systemd-fsck` as a built libexec binary in the systemd source tree.
- Minimal file: all behavior/configuration beyond source selection is inherited from common template/build framework.

### Risks and study notes
- Risks here are mostly indirect:
  - Misconfigured parent template could affect install location/permissions/runtime discovery.
- Study next:
  - Inspect top-level/parent Meson files to see how `libexec_template` resolves output path and dependencies.

