# Research: sources/base-system/systemd/src/delta/meson.build

Source group: `group-008631-3ec450a36978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/delta/delta.c`

### Purpose
Implements the `systemd-delta` CLI: scans known config search paths and reports where higher-priority files override lower-priority ones (masked, equivalent symlink, redirected symlink, overridden content, extended via drop-ins, optionally unchanged).

### Important Symbols / Configuration
- Static search configuration:
  - `prefixes`: priority roots (`/etc`, `/run`, `/usr/local/lib`, `/usr/local/share`, `/usr/lib`, `/usr/share`).
  - `suffixes`: managed config subtrees (`sysctl.d`, `tmpfiles.d`, `systemd/system`, etc.).
  - `have_dropins`: suffixes that support `*.d` drop-ins (`systemd/system`, `systemd/user`).
- Output behavior flags:
  - bitmask enum `SHOW_*` and `SHOW_DEFAULTS`.
  - globals `arg_flags`, `arg_diff`, `arg_pager_flags`.
- Core flow:
  - `parse_argv()` parses `--type`, `--diff[=yes|no]`, pager/help/version.
  - `process_suffixes()` / `process_suffix_chop()` select scan targets.
  - `enumerate_dir()` + `enumerate_dir_d()` collect files/drop-ins into ordered hashmaps.
  - `found_override()` classifies and optionally runs external `diff -us`.
- Data structures:
  - `OrderedHashmap *top`: first-seen (highest-priority) file per name.
  - `OrderedHashmap *bottom`: last-seen (lowest-priority) file per name.
  - `OrderedHashmap *drops`: per-unit drop-in file maps.

### Dependencies
- Heavy reuse of internal systemd utility APIs (`path_join`, `chase`, `ordered_hashmap_*`, `extract_first_word`, `parse_boolean_argument`, `pidref_safe_fork`, logging/pager/table helpers).
- External runtime dependency: `diff` binary via `execlp` when diff output is enabled.
- Uses POSIX filesystem/process APIs (`opendir`, `readdir`, `readlink`, fork/exec semantics wrapped by systemd helpers).

### Integration Role
- Standalone userspace tool in systemd suite for override diagnostics.
- Encodes systemd-style config precedence and drop-in semantics; useful for debugging effective configuration across layered filesystem locations.
- Shares common option/help/version/pager/logging infrastructure with other systemd tools.

### Risks / Edge Cases
- `arg_diff` defaults to enabled when `SHOW_OVERRIDDEN` is active, which may spawn many `diff` processes on large trees.
- Classification depends on symlink/path resolution (`equivalent()` via `chase()`); unusual filesystem states may alter results.
- Only `*.conf` drop-ins are considered in `enumerate_dir_d()`; non-`.conf` files are ignored by design.
- `process_suffix_chop()` accepts absolute paths only if they match known prefixes; other absolute inputs are rejected with `EINVAL`.
- Errors during one suffix/path are gathered (`RET_GATHER`) but scanning continues in some paths, so output may be partial before final error status.

### Study Notes
- Key precedence trick: inserting into `top` without override and `bottom` with override across ordered prefixes yields “topmost vs bottommost” pair per filename.
- “extended” means base unit plus discovered drop-ins in `.d` dirs, not necessarily override replacement.
- Output count `n_found` tracks only emitted findings (respecting selected `--type` filters).

---

## `sources/base-system/systemd/src/delta/meson.build`

### Purpose
Registers build metadata for the `systemd-delta` executable.

### Important Symbols / Configuration
- Adds one entry to `executables` via `executable_template`:
  - `name: 'systemd-delta'`
  - `public: true`
  - `sources: files('delta.c')`

### Dependencies
- Relies on surrounding Meson build infrastructure (`executables`, `executable_template`) defined elsewhere in systemd.
- Source dependency is only `delta.c` in this directory.

### Integration Role
- Makes `systemd-delta` part of the compiled/public tool set during systemd builds.

### Risks / Study Notes
- Minimal file; most behavior/packaging details come from shared template and top-level build rules.
- Any linkage, install-path, or feature toggles are inherited, not specified locally.

