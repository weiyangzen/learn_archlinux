# Research: sources/desktop/mutter/doc/man/gnome-service-client.rst

Source group: `group-011565-e53a24911042`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/doc/man/gdctl.rst`

- **Purpose**: User-facing manpage for `gdctl`, a CLI to inspect (`show`) and apply (`set`) monitor/display configuration and adjust display prefs (`pref`).
- **Important symbols/config**:
  - Top-level commands: `show`, `set`, `pref`.
  - `set` flow primitives: `--logical-monitor`, `--monitor`, placement (`--right-of/--left-of/--above/--below`), geometry (`--x/--y`), transform (`--transform`), scale (`--scale`), layout mode (`--layout-mode logical|physical`), persistence (`--persistent`), dry-run (`--verify`), lease exposure (`--for-lease-monitor`).
  - Per-monitor tuning: `--mode`, `--color-mode` (`default|sdr-native|bt2100`), `--rgb-range` (`auto|full|limited`).
  - Pref tuning: `--luminance`, `--reset-luminance`.
- **Dependencies**: Requires compositor support for D-Bus API `org.gnome.Mutter.DisplayConfig` (explicitly GNOME Shell mentioned).
- **Integration role**: Acts as operational contract for scripting/automation against Mutter display stack; documents semantic grouping of logical monitors vs physical monitors and lease-related outputs.
- **Risks/notes**:
  - Many options are stateful (“currently configured logical monitor”); ordering errors in scripts can silently produce wrong topology.
  - Constraints are cross-device (`--scale` and mirrored logical-monitor resolution compatibility), so validation (`--verify`) is important before apply.
  - Lease monitors are intentionally excluded from logical monitors; misconfiguration may “remove” displays from normal desktop layout.
- **Study notes**:
  - Examples demonstrate multi-step transactional composition; useful as canonical parser/UX expectations.
  - This page is in RST and likely transformed to installed `man1` via build system.

---

## FILE: `sources/desktop/mutter/doc/man/gnome-service-client.rst`

- **Purpose**: Manpage for `gnome-service-client`, a launcher wrapper for Wayland clients with optional default window tag assignment.
- **Important symbols/config**:
  - Invocation form: `gnome-service-client [option ...] -- COMMAND`.
  - Options: `--help/-h`, `--tag/-t <tag>`.
- **Dependencies**: Requires D-Bus API `org.gnome.Mutter.ServiceChannel`; compositor examples: GNOME Shell, GNOME Kiosk.
- **Integration role**: Bridge tool between app launch and Mutter service-channel metadata (window tagging), likely for kiosk/demo/service workflows.
- **Risks/notes**:
  - `--` delimiter is mandatory for clear command boundary; omission can break launch behavior.
  - Tag semantics are only described at high level; consumers need to verify downstream policy/use of tags elsewhere in source/docs.
- **Study notes**:
  - Minimal interface indicates narrow scope: process spawn + tag propagation, not generalized lifecycle management.

---

## FILE: `sources/desktop/mutter/doc/man/meson.build`

- **Purpose**: Build/install rules for manpages in `doc/man`.
- **Important symbols/config**:
  - `install_man('mutter.1')` installs prebuilt roff page.
  - `rst2man = find_program('rst2man')`.
  - `custom_target('gdctl.1', ...)` and `custom_target('gnome-service-client.1', ...)` convert `.rst` to `.1` with `--syntax-highlight=none`, `capture: true`, install into `mandir + '/man1'`.
- **Dependencies**: Meson build system, external `rst2man` program (typically Docutils toolchain).
- **Integration role**: Connects RST source docs to packaged runtime docs; ensures CLI manpages are generated during build/install.
- **Risks/notes**:
  - Hard dependency on `rst2man`; missing tool will fail doc target generation.
  - `capture: true` means output relies on command stdout behavior; tool/version differences could affect generated output.
- **Study notes**:
  - Mixed strategy: static `mutter.1` + generated `.1` files, indicating legacy/manual-maintained vs newer RST-driven docs.

---

## FILE: `sources/desktop/mutter/doc/man/mutter.1`

- **Purpose**: Legacy roff manpage for `mutter` binary and basic options.
- **Important symbols/config**:
  - Options documented: `--display`, `--sm-client-id`, `--sm-disable`, `--sm-save-file`, `--version`, `--help`.
  - Includes historical configuration note via GNOME Preferences and advanced `gsettings`.
- **Dependencies**: Traditional man/roff toolchain for rendering; no generation step shown here (installed directly in Meson file).
- **Integration role**: Core binary documentation shipped as authoritative user entrypoint (`man mutter`).
- **Risks/notes**:
  - Content appears historically dated (e.g., “GTK2”, old preferences paths/date stamp), so drift vs current behavior is a likely documentation risk.
  - If CLI/session-management options evolved, this page may be incomplete for modern Wayland-centric deployments.
- **Study notes**:
  - Presence as static `.1` alongside RST docs suggests technical debt/documentation modernization opportunity.

