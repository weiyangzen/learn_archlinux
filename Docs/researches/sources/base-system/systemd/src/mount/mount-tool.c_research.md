# Research: sources/base-system/systemd/src/mount/mount-tool.c

Source group: `group-008732-22ff9ae0f897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/mount/meson.build`

**Purpose**
- Conditionally builds the `systemd-mount` CLI only when `HAVE_LIBMOUNT=1`.
- Installs a compatibility-style symlink `systemd-umount -> systemd-mount`.

**Important symbols/config**
- `conf.get('HAVE_LIBMOUNT') != 1` + `subdir_done()`: hard gate; skips this subdir entirely without libmount.
- `executables += [ executable_template + { ... } ]`: registers `mount-tool.c` as the source of the public binary.
- `dependencies : libmount_cflags`: compile/link dependency hook for libmount-related flags.
- `install_symlink(...)`: enables behavior switch by invocation name (`systemd-umount` path in C code).

**Dependencies**
- Meson build framework.
- Project-level `executable_template`, `bindir`, and `libmount_cflags` definitions.

**Integration role**
- Connects source implementation (`mount-tool.c`) to produced binaries and invocation aliasing.

**Risks**
- If libmount detection is misconfigured, binary is silently omitted.
- Runtime behavior depends on symlink/invocation name; packaging errors around symlink would change CLI semantics.

**Study notes**
- Cross-check top-level Meson config for where `HAVE_LIBMOUNT` and `libmount_cflags` are defined.
- Verify distro packaging preserves `systemd-umount` symlink.

---

## FILE: `sources/base-system/systemd/src/mount/mount-tool.c`

**Purpose**
- Implements `systemd-mount` and `systemd-umount` CLI behavior.
- Creates/stops transient `.mount`/`.automount` units via systemd D-Bus.
- Supports device discovery, listing filesystem-capable block devices, and unmount logic by path/device/loop backing file.

**Important symbols/configuration**
- Global argument state (`arg_*`) drives all behavior: action mode, transport, scope, discovery, fsck, tmpfs, ownership, formatting.
- `parse_argv()`:
  - Determines mode (`ACTION_MOUNT`, `ACTION_AUTOMOUNT`, `ACTION_UMOUNT`, `ACTION_LIST`).
  - Enforces scope/transport constraints (`--user` local-only, `--list` local-only).
  - Handles canonicalization rules and argument shape.
  - Parses mount/automount properties and compatibility options.
- `parse_where()`:
  - Local + canonicalize: `chase(...)`.
  - Remote/no-canonicalize: must be absolute + simplified.
- Transient unit builders:
  - `transient_unit_set_properties()`
  - `transient_mount_set_properties()`
  - `transient_automount_set_properties()`
- Execution paths:
  - `start_transient_mount()` and `start_transient_automount()` call `StartTransientUnit`.
  - `stop_mount()`/`stop_mounts()` call `StopUnit`.
  - `action_umount()` resolves path type and dispatches unmount strategy.
- Discovery helpers:
  - `discover_device()` / `discover_loop_backing_file()`
  - `acquire_mount_type/options/where/description/removable()`
- Entry point: `run()` performs parse, bus connect, validation, optional discovery, fsck checks, then action dispatch.

**Dependencies**
- Core systemd libs/utilities: `sd-bus`, `sd-device`, unit naming/util helpers, polkit agent, table/pager formatting.
- `libmount` parsing helpers for `/proc/self/mountinfo`.
- Kernel/user-space integration: udev properties, loop sysattrs, mountpoint detection (`statx`-related fallback path).

**Integration role**
- User-facing bridge from CLI intent to transient unit lifecycle in PID 1 (or user manager).
- Shares behavior with `systemd-umount` through invoked-name branching.
- Encodes systemd-specific policy defaults (fsck dependency wiring, removable-device automount heuristics, device-bound behavior).

**Risks**
- Heavy global mutable state can make future refactors/error paths fragile.
- Canonicalization differences between local/remote may surprise users; strict absolute-path requirement remotely.
- Unmount type inference fallback (especially pre-5.8 mountpoint detection limitations) may produce edge-case misclassification.
- Auto-discovery logic depends on udev metadata quality; missing properties alter defaults.
- Removable-device heuristic auto-enables automount + idle timeout (1s) + bind-device, which may be unexpected if not explicitly set.
- fsck dependency insertion depends on path/type checks and tool presence detection; behavior differs local vs remote.

**Study notes**
- Trace option parser macro definitions (`parse-argument.h`, `options.h`) to understand CLI contract/versioning.
- Compare D-Bus property names here with systemd unit property schema for regression checks.
- Review `fstab_filter_options(...x-systemd.device-bound...)` interaction with explicit `--bind-device` for precedence edge cases.
- Validate JSON/table output behavior via `table_print_with_pager(...)` and `arg_json_format_flags` paths.

