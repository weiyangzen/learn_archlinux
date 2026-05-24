# Research: sources/base-system/systemd/src/battery-check/battery-check.c

Source group: `group-008589-1d3e7bd25c07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/battery-check/battery-check.c`

**Purpose**
- Implements `systemd-battery-check`, a boot/shutdown-time guard that checks whether battery is critically low while discharging.
- If low, emits emergency logs/UI warnings, waits 10 seconds, rechecks, and signals caller to power off if still low.

**Important symbols / configuration**
- `BATTERY_LOW_MESSAGE`, `BATTERY_RESTORED_MESSAGE`: user-facing warning/recovery strings.
- `arg_doit` (default `true`): runtime enable/disable gate.
- `parse_argv()`: accepts only common `--help`/`--version`; rejects positional args.
- `proc_cmdline_get_bool("systemd.battery_check", PROC_CMDLINE_STRIP_RD_PREFIX|PROC_CMDLINE_TRUE_WHEN_MISSING, &arg_doit)`: kernel cmdline control (`rd.` prefix accepted; missing value treated as true).
- `battery_is_discharging_and_low()`: primary policy decision point (low+discharging vs not).
- `plymouth_send_message(mode, message)`: nonblocking raw protocol send; drops on delay rather than blocking.

**Dependencies**
- Internal systemd utility layers: logging (`log.h`), cmdline parsing (`proc-cmdline.h`, `options.h`), terminal output (`terminal-util.h`, `glyph-util.h`), timing (`time-util.h`), battery state (`battery-util.h`), plymouth IPC (`plymouth-util.h`), message IDs (`sd-messages.h`).
- Uses `/dev/console` write path for visible warning text.
- Uses structured journal message IDs for low-battery warning vs poweroff decision.

**Integration role**
- Acts as a small decision helper in systemd flow: returns `0` when safe/skip/recovered; returns `>0` when battery remains critically low after grace period (caller can interpret as “proceed to poweroff”).
- Provides consistent messaging across journal, console, and Plymouth splash.

**Risks / edge cases**
- Battery check failures are mostly fail-open early (logs warning, returns `0`) except second check path, which treats failure as “not charged yet” and returns warning/error (bias toward shutdown).
- Plymouth protocol payload uses 1-byte length fields (`%c`), so very long strings could truncate/overflow protocol expectations (current literals are short).
- Console/Plymouth output failures are non-fatal; user may miss visible warning while logic still proceeds.

**Study notes**
- `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE(run)` is important: this binary intentionally uses positive return for a “policy failure” signal.
- Compare with `battery-util` implementation to confirm exact threshold semantics and power-source detection behavior.

---

## `sources/base-system/systemd/src/battery-check/meson.build`

**Purpose**
- Registers `systemd-battery-check` as a build target.

**Important symbols / configuration**
- Adds one executable entry to `executables` via `libexec_template`.
- Fields set: `'name': 'systemd-battery-check'`, `'public': true`, `'sources': files('battery-check.c')`.

**Dependencies**
- Build wiring depends on shared Meson variables (`executables`, `libexec_template`) defined elsewhere in systemd build system.

**Integration role**
- Ensures the binary is built/installed as a public libexec-style component in the broader systemd package.

**Risks / edge cases**
- No local conditionals/options here; enablement and install path behavior are inherited from `libexec_template` and top-level Meson logic.

**Study notes**
- To understand final install location/packaging, trace `libexec_template` and where `executables` is consumed in parent Meson files.

