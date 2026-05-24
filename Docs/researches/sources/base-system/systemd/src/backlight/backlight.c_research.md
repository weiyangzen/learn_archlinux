# Research: sources/base-system/systemd/src/backlight/backlight.c

Source group: `group-008578-b596e9fca537`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/backlight/backlight.c`

**Purpose**
- Implements `systemd-backlight` CLI/service logic to save brightness at shutdown and restore at boot for `backlight` and `leds` devices.
- Handles device selection/deduplication so the wrong backlight interface is not persisted/restored.

**Important Symbols / Behavior**
- `verb_load` / `verb_save`: main subcommands registered via `VERB(...)`.
- `validate_device(...)`: core filtering logic; prefers `firmware/platform` over `raw` when they represent same hardware.
- `find_pci_or_platform_parent(...)`, `same_device(...)`, `has_multiple_graphics_cards(...)`: parent-device association and multi-GPU safety handling.
- `shall_clamp(...)` + `clamp_brightness(...)`: clamp policy from udev properties:
  - `ID_BACKLIGHT_CLAMP` (default enabled at `1%`)
  - `ID_LEDS_CLAMP` (default disabled)
- Persistence path logic: `build_save_file_path(...)` writes/reads under `/var/lib/systemd/backlight/...`, optionally namespaced by `ID_PATH`.
- `read_max_brightness(...)` rejects unusable devices (`max_brightness == 0`).
- `device_new_from_arg(...)` parses `[backlight|leds]:DEVICE`; tolerates transiently removed devices (`-ENODEV`) by ignoring.

**Dependencies**
- Heavy use of `sd-device` API (`sd_device_*`, enumerators, sysattr/property access).
- systemd internal helpers: logging, parsing (`parse_boolean`, `parse_percent`), file I/O (`read_one_line_file`, `write_string_filef`), escaping (`cescape`), verb dispatch.
- Runtime dependency on sysfs device model and udev properties.

**Integration Role**
- Built as standalone helper binary `systemd-backlight` and invoked with `load`/`save` verbs by systemd unit flow.
- Works as a bridge between kernel-exposed brightness controls and persistent state in `/var/lib/systemd/backlight`.

**Risks / Edge Cases**
- Parent association heuristics can fail on unusual topologies; code intentionally ignores some failures and proceeds.
- Multi-GPU systems: dedup behavior changes (extra parent match) to avoid unsafe cross-bus assumptions.
- Corrupt saved file is deleted, causing fallback behavior next boot.
- Clamp default may alter very low saved brightness values to avoid black/dim screen surprises.

**Study Notes**
- Most subtle logic is in `validate_device(...)` (raw-vs-platform/firmware precedence + multi-GPU branch).
- The `save` path actively deletes stale state for invalid devices to compensate for nondeterministic probe order during boot.
- Control flow convention: many helpers return tri-state patterns (`<0` error, `0` ignore/invalid, `>0` valid/found).

---

### FILE: `sources/base-system/systemd/src/backlight/meson.build`

**Purpose**
- Declares build target for the backlight helper executable.

**Important Symbols / Configuration**
- Adds one `libexec_template` entry:
  - `name: 'systemd-backlight'`
  - `conditions: ['ENABLE_BACKLIGHT']`
  - `sources: files('backlight.c')`

**Dependencies**
- Meson build framework and project-defined `libexec_template`.
- Compile-time feature gate `ENABLE_BACKLIGHT`.

**Integration Role**
- Ensures binary is only built when backlight support is enabled, wiring `backlight.c` into systemd’s libexec set.

**Risks / Notes**
- If `ENABLE_BACKLIGHT` is off, runtime backlight persistence functionality will not be present.
- Build file is minimal; behavior is controlled mostly by the C implementation and global build options.

