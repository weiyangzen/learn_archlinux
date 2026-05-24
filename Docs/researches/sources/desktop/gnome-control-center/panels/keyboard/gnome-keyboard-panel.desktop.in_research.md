# Research: sources/desktop/gnome-control-center/panels/keyboard/gnome-keyboard-panel.desktop.in

Source group: `group-010038-4016865d2bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-xkb-modifier-page.c`
- **Purpose:** Implements `CcXkbModifierPage` (an `AdwNavigationPage`) to present/toggle XKB modifier options, sync UI state with `org.gnome.desktop.input-sources::xkb-options`, and expose label transformation for bindings.
- **Important symbols/configuration:** `CcXkbModifierPage` struct fields (`switch_row`, `options_group`, `input_source_settings`, `modifier`, `radio_group`); `RADIO_STORAGE_KEY`; `set_xkb_option()` replace-or-append logic by modifier prefix; `update_active_radio()` scans `xkb-options`; `get_layout_default_str()` special-cases `lv3:` and maps active Level3 keys against `KEY_RIGHTALT`.
- **Dependencies:** libadwaita (`Adw*` widgets), GTK4/GDK, GLib/GObject/GSettings, i18n (`g_dpgettext2`), Linux input key codes (`KEY_RIGHTALT` via header).
- **Integration role:** UI/controller layer between keyboard panel widgets and persistent key option storage; instantiated via `cc_xkb_modifier_page_new(input_settings, modifier)` and likely embedded by keyboard panel pages.
- **Risks:** `on_xkb_options_changed_cb()` updates only when `self->modifier == NULL`, which looks inconsistent with expected behavior and may suppress UI refresh; stores raw pointers to `modifier->options` in widget data (safe only if modifier data is static/lifetime-long); `set_xkb_option()` reuses strings from `g_settings_get_strv()` without duplicating (works with immediate `set_strv`, but fragile if refactoring).
- **Study notes:** `switch_inverted` cleanly decouples UI toggle semantics from logical “customized” state; key normalization for default subtitle is intentionally narrow (“Right Alt” only).

### `sources/desktop/gnome-control-center/panels/keyboard/cc-xkb-modifier-page.h`
- **Purpose:** Public type/ABI for XKB modifier page and modifier/option data models.
- **Important symbols/configuration:** `CcXkbOption {label, xkb_option, event_code}`; `CcXkbModifier {prefix,title,description,switch_label,unset_label,switch_inverted,options}`; `cc_xkb_modifier_page_new()`; `xcb_modifier_transform_binding_to_label()`.
- **Dependencies:** libadwaita, GTK, Linux input-event codes, GSettings/GObject types.
- **Integration role:** Contract used by keyboard panel code to define modifier families and create pages.
- **Risks:** Struct fields are mutable pointers (`gchar *`) but treated as static descriptors in practice; ownership/lifetime expectations are implicit.
- **Study notes:** `event_code` enables matching UI choices against actual mapped hardware keycodes.

### `sources/desktop/gnome-control-center/panels/keyboard/enter-keyboard-shortcut.svg`
- **Purpose:** Static illustration asset for “enter keyboard shortcut” UX.
- **Important symbols/configuration:** 256x72 SVG; layered groups (`keyboard`, `arrow1/2/3`); mostly path-based geometry; Inkscape metadata present.
- **Dependencies:** Loaded via GResource, rendered by GTK image stack.
- **Integration role:** Visual aid in shortcut editor/panel UI.
- **Risks:** Large verbose path data and editor metadata can complicate diffs/maintenance; style is hardcoded (white fill/black stroke), potentially less theme-adaptive.
- **Study notes:** Not code-driven; changes are best made in vector editor preserving viewBox and IDs if referenced.

### `sources/desktop/gnome-control-center/panels/keyboard/gnome-keybindings.pc.in`
- **Purpose:** Template for pkg-config metadata exposing keybindings data install paths.
- **Important symbols/configuration:** `pkgdatadir=${datadir}/@PACKAGE@`; `keysdir=${pkgdatadir}/keybindings`; `Name/Description/Version`.
- **Dependencies:** Meson `configure_file()` substitution.
- **Integration role:** Lets external tooling/querying discover where GNOME keybinding XML data is installed.
- **Risks:** Minimal content; consumers depend on consistent `keysdir` layout.
- **Study notes:** No `Libs`/`Cflags` since this package surfaces data, not linkable code.

### `sources/desktop/gnome-control-center/panels/keyboard/gnome-keyboard-panel.desktop.in`
- **Purpose:** Desktop entry for launching keyboard panel in GNOME Control Center.
- **Important symbols/configuration:** `Exec=gnome-control-center keyboard`; `NoDisplay=true`; panel icon; `OnlyShowIn=GNOME;Unity;`; search `Keywords` for discovery.
- **Dependencies:** i18n merge at build/install; desktop shell/menu indexing.
- **Integration role:** Registers panel as an application-like entry and searchable settings target.
- **Risks:** `OnlyShowIn` restricts environments; stale keywords reduce discoverability.
- **Study notes:** Translator comments indicate strict handling of icon name and semicolon-terminated keyword list.

### `sources/desktop/gnome-control-center/panels/keyboard/keyboard-shortcuts.c`
- **Purpose:** Core utility logic for keyboard shortcut parsing, validation, display labels, settings path allocation, and key normalization to shell behavior.
- **Important symbols/configuration:** `CUSTOM_KEYS_BASENAME`; XML parser callback `parse_start_tag()` for `KeyListEntries`/`KeyListEntry`; `forbidden_keyvals`; `is_valid_binding()`, `is_valid_accel()`, `is_empty_binding()`; `find_free_settings_path()`; `parse_keylist_from_file()`; `convert_keysym_state_to_string()`; `normalize_keyval_and_mask()`.
- **Dependencies:** GLib (GMarkup/GRegex/GArray/GSettings), GTK/GDK accelerator and key translation APIs, gettext (`dgettext`, `g_dpgettext2`), internal `CcKeyCombo`/`CcKeyboardItemType`.
- **Integration role:** Shared static library backing keyboard panel shortcut model and editor behavior, especially schema/XML-driven shortcut catalog loading and conflict/validity checks.
- **Risks:** `replace_pictures_folder()` assumes pictures dir exists (`g_get_user_special_dir()` may be `NULL`); XML parsing ignores unknown tags silently; manual cleanup path on parse failure is selective and could drift if struct fields evolve.
- **Study notes:** `normalize_keyval_and_mask()` intentionally mirrors GNOME Shell resolution rules (important for layout-dependent keys like AZERTY number row and Alt+Print/SysRq handling).

### `sources/desktop/gnome-control-center/panels/keyboard/keyboard-shortcuts.h`
- **Purpose:** Public declarations/types for shortcut parsing/validation helpers.
- **Important symbols/configuration:** `KeyList`, `KeyListEntry`, `CcUniquenessData`; section model column enum; function prototypes for parsing, validation, formatting, normalization.
- **Dependencies:** GTK, `shell/cc-panel.h`, internal `cc-keyboard-item.h`.
- **Integration role:** Interface consumed by keyboard panel modules and possibly other control-center components needing shortcut utilities.
- **Risks:** Header lacks `#pragma once`/include guard in snippet; relies on external include discipline.
- **Study notes:** `KeyListEntry.name` is polymorphic (schema path/key/globalshortcut id by type), so callers must branch by `type`.

### `sources/desktop/gnome-control-center/panels/keyboard/keyboard.gresource.xml`
- **Purpose:** Declares keyboard panel resource bundle contents under `/org/gnome/control-center/keyboard`.
- **Important symbols/configuration:** Includes SVG and multiple `.ui` files; all with `preprocess="xml-stripblanks"`.
- **Dependencies:** `gnome.compile_resources` in Meson; generated C sources linked into panel.
- **Integration role:** Ships runtime-loadable UI/templates/assets without filesystem lookup.
- **Risks:** Resource path/name mismatches break template loading at runtime; adding/removing UI files requires synchronized Meson/blueprint flow.
- **Study notes:** Resource includes compiled UI outputs (`.ui`) rather than blueprint sources (`.blp`).

### `sources/desktop/gnome-control-center/panels/keyboard/meson.build`
- **Purpose:** Build/install orchestration for keyboard panel code, resources, keybinding metadata, and desktop entry.
- **Important symbols/configuration:** Desktop i18n merge; `gnome-keybindings.pc` generation; install of keybinding XML files; static lib `keyboard-shortcuts`; Blueprint compilation (`batch-compile` from `.blp` to `.ui`); `gnome.compile_resources`; panel static lib with `-DKEYBOARD_PREVIEWER_EXEC="..."`; optional `ibus` dependency.
- **Dependencies:** Meson, GNOME build helpers, blueprint compiler, common project deps (`accounts`, `gnome_desktop`, `polkit`, optional `ibus`, `tecla`).
- **Integration role:** Connects source files, generated resources, and installed data into the control-center panel subsystem and dependency graph (`panels_libs`, `declare_dependency` outputs).
- **Risks:** Coupling between `ui_sources`, generated `.ui`, and `keyboard.gresource.xml` can desync; conditional tecla path logic depends on subproject vs system package variable availability.
- **Study notes:** Uses static libraries internally (`keyboard-shortcuts`, panel lib) and exports dependencies via `declare_dependency` for higher-level linkage.

