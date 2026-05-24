# Research: sources/base-system/systemd/src/mstack/mstack-tool.c

Source group: `group-008734-0fe55f68e1d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/mstack/meson.build`

- Purpose: registers a new public executable target `systemd-mstack` built from `mstack-tool.c`, and installs a compatibility symlink `mount.mstack` in `sbindir`.
- Important symbols/config:
  - `executables += [ executable_template + { ... } ]`: integrates with systemd’s shared Meson executable template.
  - `'public' : true`: marks it as an externally installed CLI tool.
  - `install_symlink('mount.mstack', pointing_to : sbin_to_bin + 'systemd-mstack', install_dir : sbindir)`: supports mount-helper invocation style expected by `mount(8)`.
- Dependencies:
  - Build-time on Meson variables from parent build (`executables`, `executable_template`, `sbin_to_bin`, `sbindir`).
- Integration role:
  - Bridges one binary to two entrypoints: normal CLI (`systemd-mstack`) and helper mode (`mount.mstack`), enabling both direct usage and util-linux helper workflows.
- Risks:
  - Symlink path correctness depends on `sbin_to_bin` layout conventions.
  - If helper naming or install dir changes elsewhere, mount integration could silently break.
- Study notes:
  - This file is minimal glue; behavior is entirely in `mstack-tool.c`.
  - The symlink explains why runtime checks `invoked_as(argv, "mount.mstack")`.

## `sources/base-system/systemd/src/mstack/mstack-tool.c`

- Purpose: implements `systemd-mstack` CLI for three actions: inspect `.mstack/`, apply/mount it, and unmount recursively; also supports util-linux external helper mode when invoked as `mount.mstack`.
- Important symbols/config:
  - Global args/state:
    - `arg_action` (`ACTION_INSPECT`, `ACTION_MOUNT`, `ACTION_UMOUNT`)
    - paths: `arg_what`, `arg_where`
    - output flags: `arg_json_format_flags`, `arg_pager_flags`, `arg_legend`
    - mount behavior: `arg_mstack_flags`, `arg_rmdir`
    - image controls: `arg_image_policy`, `arg_image_filter`
  - Entry flow:
    - `run()` chooses parser by invocation name (`invoked_as(..., "mount.mstack")`).
    - `parse_argv()` handles native CLI/options and validates arg count per action.
    - `parse_argv_as_mount_helper()` implements `mount(8)` helper semantics (`-o ro/rw`, `-f`, `-t`, etc.).
  - Core operations:
    - `inspect_mstack()`: `mstack_load()`, tabular/JSON rendering via `Table`.
    - `mount_mstack()`: `mstack_apply(...)` with policy/filter/flags.
    - `umount_mstack()`: resolve canonical dir, assert mountpoint, `umount_recursive()`, optional `rmdir`.
- Dependencies:
  - Internal systemd utility layers for option parsing, logging, table rendering, fd/path helpers, mountpoint checks, image policy/filter parsing.
  - `mstack` subsystem (`mstack_load`, `mstack_apply`, mount metadata structs/enums).
  - libc/syscalls (`rmdir`, `O_DIRECTORY`, mount/unmount-adjacent file ops).
- Integration role:
  - User-facing orchestration layer over mstack internals.
  - Supports two UX surfaces:
    - dedicated admin tool (`systemd-mstack`)
    - transparent mount helper path (`mount.mstack`) for existing mount tooling.
- Risks:
  - Helper mode only accepts `ro`/`rw` in `-o`; unknown options hard-fail, which may surprise generic mount callers.
  - `umount_recursive()` is powerful; incorrect target path can unmount broader trees than intended.
  - `--rmdir` removes mount directory post-unmount; unsafe if caller expects directory persistence.
  - Behavior depends on canonical path and mountpoint detection correctness (`chase_and_open`, `is_mount_point_at`).
- Study notes:
  - Error handling is strict and explicit (`SYNTHETIC_ERRNO`, `log_error_errno`), useful for tracing expected failure modes.
  - `STATIC_DESTRUCTOR_REGISTER` and cleanup macros indicate heavy reliance on RAII-style cleanup conventions in systemd C code.
  - Inspect output defaults `where` to `/` or `/usr` based on root mount relationships, which encodes mstack-specific mount semantics.

