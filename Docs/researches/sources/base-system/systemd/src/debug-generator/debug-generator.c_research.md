# Research: sources/base-system/systemd/src/debug-generator/debug-generator.c

Source group: `group-008630-1415e643dd0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/debug-generator/debug-generator.c`

- **Purpose**
  - Implements `systemd-debug-generator`, a systemd generator that reads kernel cmdline and credentials, then emits early-boot unit artifacts (mask links, wants links, optional debug-shell drop-ins, breakpoint services).
  - Focuses on debug-oriented boot customization without editing static unit files.

- **Important symbols / configuration**
  - Global parsed state: `arg_default_unit`, `arg_mask`, `arg_wants`, `arg_debug_shell`, `arg_debug_tty`, `arg_default_debug_tty`, `arg_breakpoints`.
  - Breakpoint model:
    - `BreakpointType` enum (`pre-udev`, `pre-basic`, `pre-mount`, `pre-switch-root`).
    - `BreakpointValidity` flags (`INITRD`, `HOST`, `DEFAULT`).
    - `breakpoint_info_table` maps cmdline names to unit names and validity.
  - Cmdline keys handled in `parse_proc_cmdline_item()`:
    - `systemd.mask=`, `systemd.wants=`, `systemd.unit=`
    - `systemd.debug_shell[=bool|tty]`
    - `systemd.default_debug_tty=`
    - `systemd.break=...`
    - runlevel aliases (no-value keys mapped via `runlevel_to_target()`).
  - Generator entry: `run(dest, dest_early, dest_late)` via `DEFINE_MAIN_GENERATOR_FUNCTION(run)`; it writes to `dest_early` (`arg_dest = dest_early`).

- **Dependencies**
  - systemd internals for parsing and file/unit operations: `proc-cmdline`, `unit-name`, `dropin`, `generator_add_symlink`, `write_string_file`, credential APIs, initrd detection, bit/strv helpers.
  - Runtime environment:
    - kernel cmdline content,
    - credentials directories from `get_credentials_dir()` / `get_encrypted_credentials_dir()`,
    - unit dir constants like `SYSTEM_DATA_UNIT_DIR`.

- **Integration role**
  - Runs in generator phase and influences transaction startup by:
    - masking units via `/dev/null` symlinks,
    - adding wanted units under selected target (`arg_default_unit` or initrd/default target),
    - enabling `debug-shell.service`,
    - injecting unit files/drop-ins from credentials.
  - Aligns wants target behavior with comment reference to core boot job logic (`do_queue_default_job()`).

- **Risks / edge cases**
  - Misconfigured cmdline values are mostly ignored with warnings; partial success is expected.
  - `systemd.break=` empty uses “default” breakpoint only if valid for current boot context; otherwise warning and no breakpoint.
  - Credential-provided units/drop-ins are accepted by naming convention; malformed names are filtered, but valid injected content still alters boot behavior materially.
  - Symlink/file creation failures are aggregated (`RET_GATHER`) so generator may continue with degraded output.
  - `dest` and `dest_late` are unused here, so behavior is intentionally early-stage only.

- **Study notes**
  - Trace flow: `proc_cmdline_parse()` → state accumulation → optional debug-shell drop-in → breakpoint wants expansion (`BIT_FOREACH`) → credential processing → symlink generation.
  - Credential filename contract is key:
    - `systemd.extra-unit.<unit>`
    - `systemd.unit-dropin.<unit>[~<dropin-name>]`
  - For behavior validation, inspect generated tree under early generator output and verify resulting wants/mask links and drop-ins.

### `sources/base-system/systemd/src/debug-generator/meson.build`

- **Purpose**
  - Meson wiring to build `systemd-debug-generator` executable from `debug-generator.c`.

- **Important symbols / configuration**
  - Appends to `executables` using `generator_template`.
  - Declares:
    - `name: 'systemd-debug-generator'`
    - `sources: files('debug-generator.c')`

- **Dependencies**
  - Relies on shared `generator_template` and build infrastructure defined elsewhere in systemd’s Meson files.

- **Integration role**
  - Registers this generator as part of systemd’s generator binaries set during build/install.

- **Risks / edge cases**
  - Minimal local risk; correctness depends on upstream template/toolchain consistency.

- **Study notes**
  - Useful entry point for locating how systemd standardizes generator compile/link/install behavior across multiple generator binaries.

