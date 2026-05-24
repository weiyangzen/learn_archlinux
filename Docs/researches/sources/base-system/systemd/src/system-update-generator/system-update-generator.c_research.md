# Research: sources/base-system/systemd/src/system-update-generator/system-update-generator.c

Source group: `group-008841-31fc47097f60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/system-update-generator/meson.build`
- **Purpose**
  - Registers the offline-update generator binary in systemd’s Meson build.
- **Important symbols / configuration**
  - Appends to `executables` using `generator_template`.
  - Declares:
    - `name`: `systemd-system-update-generator`
    - `sources`: `system-update-generator.c`
- **Dependencies**
  - Build-time dependency on the shared `generator_template` definition (from surrounding build system context).
- **Integration role**
  - Ensures this generator is compiled and installed as part of systemd’s generator set, so it can run during boot to influence unit selection.
- **Risks / caveats**
  - Very low logic risk here; primary risk is miswiring build metadata (wrong source/name/template) which would disable generator build or install.
- **Study notes**
  - To understand install path/ordering, trace where `generator_template` is defined and how `executables` is consumed in parent `meson.build`.

### `sources/base-system/systemd/src/system-update-generator/system-update-generator.c`
- **Purpose**
  - Implements offline update boot redirection logic described in `systemd.offline-updates(7)`: if update marker exists, steer boot toward `system-update.target`.
- **Important symbols / behavior**
  - `arg_dest`: global destination dir for generated unit links (set from `dest_early`).
  - `generate_symlink()`:
    - Checks marker paths in order: `/system-update`, `/etc/system-update` via `access_nofollow(..., F_OK)`.
    - On first existing marker, creates symlink:
      - link path: `<arg_dest>/<default.target>` (`SPECIAL_DEFAULT_TARGET`)
      - target: `SYSTEM_DATA_UNIT_DIR "/system-update.target"`
    - Returns `1` when link created, `0` when no marker found, negative on hard error.
  - `parse_proc_cmdline_item()`:
    - Warn-only parser callback for kernel cmdline conflicts.
    - Warns if `systemd.unit=` is set or a runlevel token maps to a target (`runlevel_to_target`), because these override offline-update redirect intent.
  - `run(dest, dest_early, dest_late)`:
    - Uses `dest_early` (`assert_se(arg_dest = dest_early)`).
    - Skips entirely in initrd (`in_initrd()`).
    - Generates symlink; if none/error, exits accordingly.
    - Parses cmdline only for warnings (`proc_cmdline_parse`), does not change decision afterward.
  - `DEFINE_MAIN_GENERATOR_FUNCTION(run)` wires into generator entrypoint conventions.
- **Dependencies**
  - Internal systemd utility headers: allocation/path/fs/logging/proc-cmdline/initrd/special-unit helpers (`alloc-util.h`, `fs-util.h`, `generator.h`, `initrd-util.h`, `log.h`, `path-util.h`, `proc-cmdline.h`, `special.h`, `string-util.h`, `strv.h`, `unit-file.h`).
  - POSIX `symlink`, `unistd`.
- **Integration role**
  - Runs in systemd generator phase before normal unit resolution.
  - Creates an early `default.target` symlink override to force offline update boot target when marker links are present.
  - Emits diagnostics if kernel cmdline likely supersedes that override.
- **Risks / caveats**
  - Kernel cmdline can nullify behavior (`systemd.unit=` or runlevel), only warned about.
  - Symlink creation failure is fatal for this generator execution path.
  - Marker check uses `access_nofollow`; unusual filesystem permissions or path issues may suppress behavior with warnings.
  - Uses `dest_early`; ordering assumptions matter if other generators also manipulate default target.
- **Study notes**
  - Cross-read with `systemd.offline-updates(7)` and other generators that write `default.target` to understand precedence/conflict handling.
  - Verify generator execution order and `dest_early` semantics in systemd generator framework docs/code.

