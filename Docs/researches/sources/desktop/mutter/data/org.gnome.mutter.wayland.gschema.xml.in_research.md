# Research: sources/desktop/mutter/data/org.gnome.mutter.wayland.gschema.xml.in

Source group: `group-011558-758c8b42d641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/data/50-mutter-navigation.xml`
- **Purpose:** Declares Mutter “Navigation” keybinding entries for control-center/UI exposure under `org.gnome.desktop.wm.keybindings`.
- **Important symbols/config:** `KeyListEntries` uses `group="system"` and `name="Navigation"`. Entries cover workspace moves/switches, monitor moves, app/window/group/panel switching, cycling, and `show-desktop`.
- **Notable mechanics:** `reverse-entry` pairs define forward/backward actions; several entries are `hidden="true"` (mostly backward/up/down variants), so they exist but are not prominently shown.
- **Dependencies:** Relies on keys existing in the referenced GSettings schema; consumed by GNOME keybinding UI metadata path installed by Meson.
- **Integration role:** Human-facing metadata layer for keybinding discovery/labeling, not default-value definition.
- **Risks/study notes:** Schema/key name drift will silently break discoverability; hidden directional workspace keys imply support for non-linear workspace layouts but limited UI exposure.

### `sources/desktop/mutter/data/50-mutter-system.xml`
- **Purpose:** Minimal system keybinding metadata list.
- **Important symbols/config:** Single entry `panel-run-dialog` in `org.gnome.desktop.wm.keybindings`.
- **Dependencies:** Requires backing schema key and runtime handler.
- **Integration role:** Exposes run-command prompt shortcut in keybinding UI grouping.
- **Risks/study notes:** Very low complexity; primary risk is mismatch with actual runtime key availability.

### `sources/desktop/mutter/data/50-mutter-wayland.xml`
- **Purpose:** Wayland-specific keybinding metadata.
- **Important symbols/config:** Uses schema `org.gnome.mutter.wayland.keybindings`; entry `restore-shortcuts`.
- **Dependencies:** Tied to Wayland schema and compositor shortcut restoration logic.
- **Integration role:** Lets users see/configure the “re-enable shortcuts” accelerator in system keybinding UI.
- **Risks/study notes:** If Wayland schema changes without updating this file, key may disappear from UI despite backend support.

### `sources/desktop/mutter/data/50-mutter-windows.xml`
- **Purpose:** Window-management keybinding metadata set.
- **Important symbols/config:** Standard actions (`close`, `minimize`, `maximize`, `begin-move`, `begin-resize`, etc.) plus tiling entries.
- **Notable mechanics:** `toggle-tiled-left/right` explicitly override schema to `org.gnome.mutter.keybindings` (not `org.gnome.desktop.wm.keybindings`).
- **Dependencies:** Split dependency across two schemas; UI tooling must honor per-entry `schema` override.
- **Integration role:** Connects mutter-specific and WM-generic window actions into one “Windows” keybinding group.
- **Risks/study notes:** Mixed-schema file is easy to regress during refactors; tiling keys are a key interoperability edge with GNOME Shell defaults.

### `sources/desktop/mutter/data/61-mutter.rules`
- **Purpose:** udev tagging rules for DRM devices affecting Mutter graphics behavior.
- **Important symbols/config:** Large i915 PCI ID allowlist tagged `mutter-device-disable-kms-modifiers`; vkms paths tagged `mutter-device-ignore`.
- **Dependencies:** udev rule evaluation, DRM subsystem attributes, Mutter code reading device tags, conditional install behind `have_libgudev`.
- **Integration role:** Hardware compatibility guardrail: disables explicit KMS modifiers on known-problem Intel GPUs; ignores virtual KMS test devices.
- **Risks/study notes:** Static PCI list can become stale; missed IDs may regress users, over-inclusion may reduce performance/features; fake-device path matching is brittle to kernel path changes.

### `sources/desktop/mutter/data/meson.build`
- **Purpose:** Build/install orchestration for data assets (schemas, keybinding XML, desktop file, udev rules, dbus interfaces/icons subdirs).
- **Important symbols/config:** `gnome_keybindings_keysdir`, `keybinding_xml_files`, `xwayland_grab_default_access_rules` option injection, schema generation via `configure_file`, local `gschemas.compiled` target.
- **Dependencies:** Meson, `glib-compile-schemas`, gettext/i18n merge, optional `have_devkit`, optional `have_libgudev`.
- **Integration role:** Central wiring point that installs metadata to GNOME/GLib canonical paths and parameterizes schema templates.
- **Risks/study notes:** Mis-set Meson options directly alter runtime defaults (notably Xwayland grab access rules); conditional installs can create distro-specific behavior differences.

### `sources/desktop/mutter/data/mutter-schemas.convert`
- **Purpose:** Legacy GConf-to-GSettings migration mapping.
- **Important symbols/config:** Maps old `/apps/mutter/general/*` keys to `org.gnome.mutter` keys (`overlay-key`, `attach-modal-dialogs`, `workspaces-only-on-primary`, `draggable-border-width`).
- **Dependencies:** GLib/GSettings conversion tooling during upgrades.
- **Integration role:** Preserves user settings across old config backend transitions.
- **Risks/study notes:** Only a subset of keys mapped; unmapped legacy settings are lost unless handled elsewhere.

### `sources/desktop/mutter/data/org.gnome.Mutter.Mdk.desktop.in.in`
- **Purpose:** Template desktop entry for Mutter Development Kit launcher.
- **Important symbols/config:** `Exec=@libexecdir@/mutter-devkit`, `NoDisplay=true`, dev-oriented categories/keywords.
- **Dependencies:** Meson `configure_file` + i18n merge, `have_devkit` build option.
- **Integration role:** Installs optional hidden app entry for development/debug tooling.
- **Risks/study notes:** Hidden entry may still be discoverable by tooling; exec path correctness depends on build-time dir substitution.

### `sources/desktop/mutter/data/org.gnome.mutter.gschema.xml.in`
- **Purpose:** Core Mutter GSettings schema template (global behavior + Mutter-specific keybindings).
- **Important symbols/config:**  
  `org.gnome.mutter` keys for overlays, dialogs, tiling, workspaces, focus behavior, border width, auto-maximize, centering, pointer locate, alive timeout, per-output luminance, `experimental-features` flags.  
  `org.gnome.mutter.keybindings` keys for tiling, monitor switch/rotate, and input-capture cancel.
- **Dependencies:** GLib schema compiler, gettext domain substitution, runtime consumers in compositor/shell.
- **Integration role:** Authoritative defaults and types for Mutter-only settings; linked by `<child>` schema relation.
- **Risks/study notes:** Some experimental flags are declared but not described in prose (possible doc drift); type-rich key `output-luminance` (`a(ssssud)`) is error-prone for manual edits; restart requirements on some features should be surfaced in UX.

### `sources/desktop/mutter/data/org.gnome.mutter.wayland.gschema.xml.in`
- **Purpose:** Wayland/Xwayland-specific GSettings schema template plus Wayland keybindings schema.
- **Important symbols/config:**  
  `org.gnome.mutter.wayland.keybindings`: VT switch shortcuts (`switch-to-session-1..12`) and `restore-shortcuts`.  
  `org.gnome.mutter.wayland`: grab policy, `xwayland-grab-access-rules`, extension disable flags, byte-swapped client policy, Xwayland scaling factor.
- **Dependencies:** Meson token `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`, Xwayland feature support, GLib schema compilation.
- **Integration role:** Security/compatibility control plane for Xwayland behavior under Mutter Wayland sessions.
- **Risks/study notes:** Several keys trade security for compatibility (`allow-grabs`, `allow-byte-swapped-clients`); defaults are conservative. Effective behavior can depend on Xwayland build capabilities, so config may appear set but be functionally inert.

