# Research: sources/base-system/systemd/src/ac-power/meson.build

Source group: `group-008574-9f2ccb16b83f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/ac-power/ac-power.c`
- **Purpose:** Implements `systemd-ac-power`, a small CLI probe for power state, intended for scripting (`on AC` vs `not on AC`, or `battery low` mode).
- **Important symbols/configuration:**
  - `arg_verbose` (`-v/--verbose`): prints textual `yes/no`.
  - `arg_action` enum: `ACTION_AC_POWER` (default) or `ACTION_LOW` (`--low`).
  - `parse_argv()`: uses systemd option-parser macros; rejects positional args.
  - `run()`: initializes logging, dispatches to state probe, optionally prints, then maps probe result to process status.
  - `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE(run)`: systemd main-wrapper macro controlling exit behavior.
- **Dependencies:**
  - Internal helpers: `battery-util.h` (`on_ac_power()`, `battery_is_discharging_and_low()`), `options.h`, `help-util.h`, `format-table.h`, `log.h`, `string-util.h`, `build.h`, `main-func.h`.
  - libc/stdio behavior via `puts`.
- **Integration role:** This is the executable logic behind `systemd-ac-power(1)`; likely consumed by scripts/services that branch on process exit code and optionally human-readable output.
- **Risks / edge cases:**
  - Exit-status semantics are non-obvious (`return r == 0` after probe), so interpretation depends on probe return contract and macro behavior.
  - Behavior relies on platform power-supply interfaces behind `battery-util`; failures become logged errors.
  - `--low` mode semantics for “success/failure” may be easy to misuse in scripts without testing expected truth mapping.
- **Study notes:**
  - Verify exact return contract of `on_ac_power()` and `battery_is_discharging_and_low()` in `battery-util`.
  - Check `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE` semantics to confirm final shell exit codes.
  - Confirm whether this tool is invoked by packaged units or only user scripts.

### `sources/base-system/systemd/src/ac-power/meson.build`
- **Purpose:** Registers `systemd-ac-power` in systemd’s Meson build.
- **Important symbols/configuration:**
  - Appends to `executables`.
  - Uses `executable_template` with:
    - `name: 'systemd-ac-power'`
    - `public: true` (installed/public-facing binary)
    - `sources: files('ac-power.c')`
- **Dependencies:** Inherits compile/link flags and common settings from top-level `executable_template` and surrounding Meson context.
- **Integration role:** Build-system hook that turns `ac-power.c` into the distributed CLI tool.
- **Risks / edge cases:**
  - Minimal local config means behavior is tightly coupled to shared template defaults; template changes can alter this binary’s build/link/install characteristics.
- **Study notes:**
  - Trace `executable_template` definition in parent Meson files for hardening flags, install dirs, and dependency linkage.

