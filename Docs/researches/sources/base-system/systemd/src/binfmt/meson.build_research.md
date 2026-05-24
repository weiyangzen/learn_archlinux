# Research: sources/base-system/systemd/src/binfmt/meson.build

Source group: `group-008590-8ce8daa8b404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/binfmt/binfmt.c`

- **Purpose**: Implements the `systemd-binfmt` userspace tool that manages kernel `binfmt_misc` registrations from config files (`binfmt.d`) or explicit file arguments.
- **Important symbols / flow**:
  - `run()` is the main control path: parse args, setup logging/umask, then either unregister, apply explicit files, or enumerate/apply all `binfmt.d` configs.
  - `parse_argv()` handles common systemd options plus `--unregister`; rejects positional args when used with `--cat-config`/`--tldr`/`--unregister`.
  - `apply_file()` opens config via `search_and_fopen(...)`, reads stripped lines, skips empty/comment lines, applies each rule with `apply_rule()`.
  - `apply_rule()` extracts rule name from the rule text, validates it (`filename_is_valid`, disallowing `register`/`status`), deletes old rule entry, then writes the new rule to `/proc/sys/fs/binfmt_misc/register`.
  - `delete_rule()` writes `-1` to `/proc/sys/fs/binfmt_misc/<rule>` (kernel interface for removing one rule).
  - `binfmt_mounted_and_writable_warn()` gates operations on `binfmt_misc` availability and RW mode.
  - Whole-table flush path: writes `-1` to `/proc/sys/fs/binfmt_misc/status` before reapplying discovered configs.
- **Configuration behaviors**:
  - Config search paths come from `CONF_PATHS_STRV("binfmt.d")`.
  - Supports config viewing modes via `arg_cat_flags` (`--cat-config`, `--tldr`) and pager controls.
  - `--unregister` maps to `disable_binfmt()`.
- **Dependencies**:
  - Heavy reuse of systemd utility layers: option parsing, logging, file I/O, conf file discovery, string/vector helpers, pager/table formatting.
  - Kernel dependency: writable `/proc/sys/fs/binfmt_misc/*` control files.
- **Integration role**:
  - Acts as the executable behind `systemd-binfmt.service` (also reflected by help text/man reference).
  - Bridges declarative `binfmt.d` configs to runtime kernel registration state.
- **Risks / edge cases**:
  - Global flush (`status=-1`) can remove non-systemd-managed entries; tolerated by design but operationally impactful.
  - Failures are partly best-effort (`RET_GATHER`, warnings on delete/flush), so partial application is possible.
  - Requires proper mount/write state; silently skips with debug-level message when not RW.
  - Rule-name parsing depends on correct binfmt rule delimiter format; malformed lines error out.
- **Study notes**:
  - The code is intentionally idempotent-ish per rule: delete old, then register new.
  - Look up `binfmt-util.h` for `binfmt_mounted_and_writable()` and `disable_binfmt()` semantics.
  - `RET_GATHER` behavior is important for understanding final exit codes under mixed success.

## `sources/base-system/systemd/src/binfmt/meson.build`

- **Purpose**: Build/install wiring for the binfmt component.
- **Important symbols / configuration**:
  - Feature gate: `if conf.get('ENABLE_BINFMT') != 1` then `subdir_done()`.
  - Declares executable `systemd-binfmt` from `binfmt.c` via `libexec_template`, marked `'public': true`.
  - Ensures runtime directories exist: `install_emptydir(binfmtdir)` and optionally `sysconfdir/binfmt.d` when `install_sysconfdir` is set.
- **Dependencies**:
  - Relies on Meson variables/macros defined in higher-level build files (`conf`, `libexec_template`, `binfmtdir`, `sysconfdir`).
- **Integration role**:
  - Connects source file to systemd’s packaged binary layout and expected config directory structure.
- **Risks / edge cases**:
  - If `ENABLE_BINFMT` is off, binary and directory setup are entirely skipped.
  - Directory creation is conditional for sysconf path, so packaging/runtime assumptions must match install options.
- **Study notes**:
  - This file is thin by design; most behavior is controlled by top-level Meson config and runtime code in `binfmt.c`.

