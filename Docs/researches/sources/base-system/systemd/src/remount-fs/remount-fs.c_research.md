# Research: sources/base-system/systemd/src/remount-fs/remount-fs.c

Source group: `group-008781-a65633e8798e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/remount-fs/meson.build`

**Purpose**
- Build wiring for `systemd-remount-fs` helper.

**Important symbols / configuration**
- `conf.get('HAVE_LIBMOUNT') != 1` gates the whole subdir; if libmount is unavailable, this target is skipped via `subdir_done()`.
- Adds one `libexec_template` executable:
  - `name`: `systemd-remount-fs`
  - `sources`: `remount-fs.c`
  - `dependencies`: `libmount_cflags`

**Dependencies**
- Build-time dependency on libmount feature/config detection (`HAVE_LIBMOUNT`) and compiler flags (`libmount_cflags`).
- Integrates with shared `libexec_template` conventions from systemd’s Meson setup.

**Integration role**
- Ensures remount helper is only built where fstab/libmount parsing support exists, avoiding partial or broken builds.

**Risks**
- If `HAVE_LIBMOUNT` detection is wrong, binary may be missing unexpectedly.
- `dependencies` only lists `libmount_cflags`; actual link behavior depends on surrounding build templates/macros.

**Study notes**
- For behavior debugging, pair this with runtime unit/generator usage; this file only controls whether the binary exists.

---

### `sources/base-system/systemd/src/remount-fs/remount-fs.c`

**Purpose**
- Early-boot helper that remounts `/`, `/usr`, and API VFS mount points using `/etc/fstab` options that initial systemd mount setup may not have fully applied.
- Fallback path can remount `/` read-write based on `SYSTEMD_REMOUNT_ROOT_RW` when no explicit root fstab entry exists.

**Important symbols / configuration**
- `track_pid(Hashmap **h, const char *path, pid_t pid)`: records child PID → mount path for later error attribution.
- `do_remount(const char *path, bool force_rw, Hashmap **pids)`: forks and execs `MOUNT_PATH` with:
  - normal remount: `mount <path> -o remount`
  - forced rw remount: `mount <path> -o remount,rw`
- `remount_by_fstab(Hashmap **ret_pids)`:
  - skips if `fstab_enabled()` false.
  - parses fstab via `libmount_parse_fstab`.
  - remounts entries for `/`, `/usr`, and `mount_point_is_api(target)`.
  - returns boolean-like `has_root` (as int) and collected child map.
- `run(int argc, char *argv[])`:
  - no-args only.
  - sets `umask(0022)`.
  - runs fstab remounts first.
  - if no root entry found, optionally honors `SYSTEMD_REMOUNT_ROOT_RW`.
  - waits for all child mounts with `waitid(P_ALL, ...)`, reports non-clean exits, returns error if any mount failed.
- `DEFINE_MAIN_FUNCTION(run)` wires into systemd’s main wrapper.

**Dependencies**
- Internal systemd utility layers: logging, env parsing, path checks, process/pid wrappers, exit-status helpers, hashmap, fstab/libmount adapters.
- External runtime command: `MOUNT_PATH` (`/bin/mount`-style tool).
- libmount API via dynamic/symbol wrappers (`sym_mnt_*`).

**Integration role**
- Sits between generator/setup logic and final system state:
  - fstab-driven authoritative remount behavior.
  - compatibility with generator signal (`SYSTEMD_REMOUNT_ROOT_RW`) when fstab is silent on root.
- Uses async child launches then centralized wait/aggregation so multiple remounts can proceed without strict serial wait.

**Risks**
- Uses `waitid(P_ALL, ...)`: depends on removing only tracked PIDs; unexpected child processes in same process context could complicate attribution.
- Any non-clean child exit sets final `-ENOEXEC`, but processing continues; partial remount success is possible.
- Reliance on external `mount` binary and runtime mount semantics can vary by environment.
- Behavior intentionally gives `/etc/fstab` precedence over env-triggered root-rw remount; misconfigured fstab can suppress expected fallback.

**Study notes**
- Key control decision: “root handled in fstab?” (`has_root`) determines whether env fallback is consulted.
- Good trace points: `do_remount` spawn logs and final wait loop error paths.
- For boot issues, correlate with `systemd-gpt-auto-generator` setting of `SYSTEMD_REMOUNT_ROOT_RW` and fstab contents.

