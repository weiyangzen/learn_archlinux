# Research: sources/base-system/systemd/src/update-done/update-done.c

Source group: `group-008882-fe481ced382e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/update-done/meson.build`

**Purpose**
- Registers `systemd-update-done` as a built executable in systemd’s Meson build graph.

**Important Symbols / Configuration**
- `executables += [...]`: appends a new executable target to the global list.
- `libexec_template + { ... }`: reuses shared libexec target defaults, then overrides:
  - `'name': 'systemd-update-done'`
  - `'sources': files('update-done.c')`

**Dependencies**
- Build-time dependency on the local source file `update-done.c`.
- Indirect dependency on whatever flags/install behavior are defined in `libexec_template`.

**Integration Role**
- Ensures this utility is compiled and installed with other systemd libexec-style helpers.

**Risks**
- Behavior/location is coupled to `libexec_template`; template changes can alter install path/flags unexpectedly.
- Single-source target means all functionality and linkage assumptions sit in `update-done.c`.

**Study Notes**
- To understand install destination and hardening flags, inspect where `libexec_template` is defined and consumed globally.

---

## `sources/base-system/systemd/src/update-done/update-done.c`

**Purpose**
- Implements `systemd-update-done`: marks `/etc/` and `/var/` as updated relative to `/usr/` by writing `.updated` files with `/usr`’s mtime (plus nanosecond value in file content).

**Important Symbols / Configuration**
- Global:
  - `static char *arg_root = NULL;`
  - `STATIC_DESTRUCTOR_REGISTER(arg_root, freep);` (automatic cleanup)
- Core functions:
  - `parse_argv(...)`: handles `--help`, `--version`, `--root=PATH`; rejects positional args.
  - `run(...)`: main flow; stats `/usr`, initializes MAC labels, writes timestamps for `/etc/` and `/var/`.
  - `save_timestamp(const char *dir, struct timespec *ts)`: creates/writes `dir/.updated` atomically with labeling.
- Path handling/security flags:
  - `CHASE_PREFIX_ROOT | CHASE_WARN | CHASE_MUST_BE_DIRECTORY` in `chase_and_open`/`chase_and_stat`.
- Write behavior:
  - `WRITE_STRING_FILE_CREATE | WRITE_STRING_FILE_ATOMIC | WRITE_STRING_FILE_LABEL`.
- Data format:
  - Stores `TIMESTAMP_NSEC=<nsec>` in file body and sets file mtime to same source timestamp.

**Dependencies**
- Internal systemd utility layers:
  - Path chasing: `chase.h`
  - Atomic file writes: `fileio.h`
  - Logging/errors: `log.h`, `errno-util.h`
  - MAC/labeling: `label-util.h`
  - CLI option infra: `options.h`, `parse-argument.h`
  - Formatting/time helpers: `format-table.h`, `time-util.h`, `pretty-print.h`
- POSIX/stat interfaces (`sys/stat.h`, `struct stat`, `st_mtim`).

**Integration Role**
- Operational helper likely invoked by `systemd-update-done.service` (explicitly referenced in generated file comments/man hint).
- Bridges package/update state by tracking when `/etc` and `/var` have caught up with `/usr`.

**Risks**
- Filesystem edge cases:
  - Read-only FS: explicitly tolerated only when no `--root` (`-EROFS` downgraded to debug log).
  - Timestamp precision variance handled by dual storage (mtime + in-file value), but downstream readers must honor this convention.
- Namespace/root handling:
  - `--root` affects all path resolution; misuse can target unintended trees.
- Partial success semantics:
  - Uses `RET_GATHER` for both directories; one failure does not stop second attempt, so callers must check aggregate return.

**Study Notes**
- Follow-up reading targets:
  - `systemd-update-done.service(8)` for runtime trigger/ordering semantics.
  - Consumers of `.updated` markers in systemd tree to understand exact state-machine impact.
  - `chase_*` and `write_string_file_full` implementations for safety and symlink/mount traversal guarantees.

