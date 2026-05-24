# Research: sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-editor.blp

Source group: `group-010037-2fb7d2e6b739`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/keyboard/00-multimedia.xml.in`
- **Purpose:** Declares built-in “Sound and Media” shortcut entries for keyboard settings UI.
- **Key config/symbols:** `KeyListEntries schema="org.gnome.settings-daemon.plugins.media-keys"` with keys like `volume-up`, `play`, `next`, `eject`.
- **Integration:** Parsed by keyboard shortcut loader (`parse_keylist_from_file` path) into `CcKeyboardItem`s.
- **Risks/study notes:** Pure metadata; runtime behavior depends on matching GSettings keys existing in media-keys schema.

### `sources/desktop/gnome-control-center/panels/keyboard/01-input-sources.xml.in`
- **Purpose:** Defines “Typing” shortcuts for switching input sources.
- **Key config/symbols:** `schema="org.gnome.desktop.wm.keybindings"`; reverse-paired entries `switch-input-source` and `switch-input-source-backward`.
- **Integration:** Reverse pairing maps to `CcKeyboardItem` reverse-item logic (shift-mask inversion behavior).
- **Risks/study notes:** Correct `reverse-entry` pairing is critical for collision/reset semantics.

### `sources/desktop/gnome-control-center/panels/keyboard/01-launchers.xml.in`
- **Purpose:** Declares launcher shortcuts section.
- **Key config/symbols:** Keys `help`, `control-center`, `calculator`, `email`, `www`, `home`, `search`; includes translation context metadata for search.
- **Integration:** Fed into system/app shortcut sections by `CcKeyboardManager`.
- **Risks/study notes:** Translator context (`msgctxt`, comments) matters for correct localized UI wording.

### `sources/desktop/gnome-control-center/panels/keyboard/01-system.xml.in`
- **Purpose:** Defines “System” shortcuts (logout/reboot/shutdown/lock).
- **Key config/symbols:** Uses `org.gnome.settings-daemon.plugins.media-keys` keys: `logout`, `reboot`, `shutdown`, `screensaver`.
- **Integration:** Loaded as a system section in keyboard shortcut page.
- **Risks/study notes:** Availability/writability can vary by environment/policy.

### `sources/desktop/gnome-control-center/panels/keyboard/50-accessibility.xml.in`
- **Purpose:** Declares accessibility shortcut entries.
- **Key config/symbols:** `magnifier`, `screenreader`, `on-screen-keyboard`, text-size and contrast toggles.
- **Integration:** Appears as another keyboard shortcut section backed by media-keys schema.
- **Risks/study notes:** Feature presence may depend on installed a11y components, but metadata load is static.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-ibus-utils.c`
- **Purpose:** Helper for user-facing IBus engine display names.
- **Key symbols:** `engine_get_display_name()` builds `"Language (Engine Name)"`, with optional textdomain translation via `g_dgettext`.
- **Dependencies:** `HAVE_IBUS`, libibus, GLib i18n.
- **Risks/study notes:** Assumes non-empty `textdomain`/`name`; output quality depends on IBus metadata completeness.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-ibus-utils.h`
- **Purpose:** Public declaration for IBus display-name helper.
- **Key symbols:** `gchar *engine_get_display_name (IBusEngineDesc*)`.
- **Dependencies/integration:** Included by chooser and IBus input-source model.
- **Risks/study notes:** Interface is only valid under IBus-enabled build path.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-chooser.blp`
- **Purpose:** UI template for “Add Input Source” dialog.
- **Key symbols/config:** Header buttons (`Cancel`, `Add`), search bar, stack with spinner + list page, listbox callbacks.
- **Integration:** Bound to `CcInputChooser` class methods in C.
- **Risks/study notes:** Template assumes async load flow (`spinner-page` -> `input-sources-page`).

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-chooser.c`
- **Purpose:** Core logic for browsing/filtering/selecting XKB/IBus input sources by locale.
- **Key symbols/config:** `CcInputChooser`; `LocaleInfo`; row factories (`more_row_new`, `input_source_row_new`); async loader; filter/sort callbacks; signal `source-selected`.
- **Dependencies:** GTK4/Adwaita, gnome-desktop locale/XKB APIs, optional IBus, `cc_util_normalize_casefold_and_unaccent`.
- **Integration role:** Presented from input list box; returns `CcInputSource` selected by user.
- **Risks/study notes:** `cc_input_chooser_load_locale_infos_thread()` calls UI mutations (`show_locale_rows`) from worker thread, which is a GTK thread-safety risk. Search/filter logic is rich but stateful (`showing_extra`, `filter_words`) and worth regression tests.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-chooser.h`
- **Purpose:** Public API for input chooser dialog object.
- **Key symbols:** constructor, `set_ibus_engines()`, `get_source()`, `source-selected` signal type support.
- **Dependencies:** Adwaita dialog, `GnomeXkbInfo`, `CcInputSource`.
- **Risks/study notes:** Call order matters for late IBus population path.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-list-box.blp`
- **Purpose:** Template for input sources list inside main keyboard panel.
- **Key symbols/config:** Boxed `GtkListBox`, row-activated callback, add-input `Adw.ButtonRow`.
- **Integration:** Backed by `CcInputListBox` C logic.
- **Risks/study notes:** Accessibility label set (`Input sources`), good for AT.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-list-box.c`
- **Purpose:** Manages current input sources list, add/remove/reorder, settings persistence, and system/localed propagation.
- **Key symbols/config:** `GNOME_DESKTOP_INPUT_SOURCES_DIR`, keys `sources`/`mru-sources`; permission-gated mutations; IBus engine fetch/update; localed sync `SetX11Keyboard`.
- **Dependencies:** GSettings, GTK list rows, Polkit, AccountsService, D-Bus localed, optional IBus.
- **Integration role:** Main controller for “Input Sources” group in keyboard panel.
- **Risks/study notes:** Complex async/policy paths (permission acquire + IBus connect). Localed sync only covers XKB sources; comment acknowledges incomplete localed-source handling.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-list-box.h`
- **Purpose:** Type declaration for input list widget.
- **Key symbols:** `CC_TYPE_INPUT_LIST_BOX`, final type deriving `AdwBin`.
- **Integration:** Used by panel template/type ensuring.
- **Risks/study notes:** Minimal API surface; behavior is internal.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-row.blp`
- **Purpose:** Row UI for one input source with drag handle and actions menu.
- **Key symbols/config:** Menu actions `row.move-up/down`, `row.show-settings`, `row.show-layout`, `row.remove`.
- **Integration:** Action names map to installed widget actions in C.
- **Risks/study notes:** Menu item visibility depends on action enabled state.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-row.c`
- **Purpose:** Implements draggable/removable input row behavior and emits row-level signals.
- **Key symbols:** Signals `show-settings`, `show-layout`, `move-row`, `remove-row`; drag source/drop target callbacks; action handlers.
- **Dependencies:** GTK DnD, `CcInputSource`.
- **Integration role:** Used by `CcInputListBox` as row unit for ordering + actions.
- **Risks/study notes:** DnD assumes in-list drops only; no persistent reorder until parent updates settings.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-row.h`
- **Purpose:** Public constructor/accessors for input row widget.
- **Key symbols:** `cc_input_row_new`, `get_source`, `set_removable`, `set_draggable`.
- **Integration:** Called by list box controller.
- **Risks/study notes:** No ownership surprises; source retained by row.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source-ibus.c`
- **Purpose:** IBus-backed `CcInputSource` implementation.
- **Key symbols:** `engine_name`, optional `engine_desc`; overridden virtuals (`get_label`, `matches`, `get_layout`, `get_layout_variant`); `get_app_info`.
- **Dependencies:** Base `CcInputSource`, optional IBus metadata, desktop app info.
- **Integration role:** Represents `("ibus", engine-id)` entries across chooser/list/settings.
- **Risks/study notes:** Without engine descriptors label falls back to raw engine id; setup-app lookup (`ibus-setup-<token>.desktop`) is convention-based.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source-ibus.h`
- **Purpose:** Header for IBus input source subclass.
- **Key symbols:** constructor, engine-desc setter (conditional), engine name getter, setup app getter.
- **Dependencies:** `HAVE_IBUS`, Gio app info.
- **Risks/study notes:** API split by compile flag must match call-site guards.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source-xkb.c`
- **Purpose:** XKB-backed `CcInputSource` implementation.
- **Key symbols:** fields `layout`/`variant`; id encoding `layout+variant`; overridden label/match/layout virtuals.
- **Dependencies:** `GnomeXkbInfo`.
- **Integration role:** Represents standard keyboard layouts in chooser/list/settings/localed sync.
- **Risks/study notes:** `cc_input_source_xkb_new_from_id()` assumes `+` split format; variant may be NULL.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source-xkb.h`
- **Purpose:** Header for XKB input source subtype.
- **Key symbols:** constructors from fields and id; `get_id()`.
- **Dependencies:** gnome-desktop unstable XKB API.
- **Risks/study notes:** External users must keep `GnomeXkbInfo` alive semantics in mind.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source.c`
- **Purpose:** Abstract base class for input source models + keyboard preview launcher.
- **Key symbols:** virtual interface (`get_label`, `matches`, `get_layout`, `get_layout_variant`), signal `label-changed`, `cc_input_source_launch_previewer`.
- **Dependencies:** GTK/GDK, Wayland handle export, `KEYBOARD_PREVIEWER_EXEC`.
- **Integration role:** Shared API consumed by rows/chooser/list management.
- **Risks/study notes:** Spawning previewer has minimal error handling; Wayland path async callback-based.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-input-source.h`
- **Purpose:** Declares derivable input source type and virtual methods.
- **Key symbols:** class vfuncs + public wrappers.
- **Integration:** Implemented by XKB and IBus subclasses.
- **Risks/study notes:** Any new subtype must implement matching/layout behavior coherently for collision and preview features.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-item.c`
- **Purpose:** Central model for one keyboard shortcut (system/app/custom/global), with binding parsing, editing, defaults, reverse-pair handling.
- **Key symbols/config:** `CcKeyboardItemType`; `CcKeyCombo`; load/store from GSettings/global-shortcuts variants; add/remove/disable/reset combos; search matching logic.
- **Dependencies:** GTK accelerator parsing, GSettings, `keyboard-shortcuts.h` helpers, normalization utilities.
- **Integration role:** Unit object used throughout manager/page/editor/row.
- **Risks/study notes:** `combos_equal()` is set-like (ignores ordering); `Above_Tab` translation is locale/hardware sensitive; reverse-item masking toggles `GDK_SHIFT_MASK` and needs careful UX validation.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-item.h`
- **Purpose:** Public API for shortcut model and combo operations.
- **Key symbols:** enums, struct `CcKeyCombo`, lifecycle/load/mutation/query functions.
- **Integration:** Consumed by manager/editor/group/row.
- **Risks/study notes:** Mixed source types (GSettings path/schema/global) require callers to branch correctly.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-manager.c`
- **Purpose:** Loads shortcut sections from XML + settings, tracks groups, emits add/change/remove/load signals, handles collisions and reset/store flows.
- **Key symbols/config:** schemas for media-keys/global-shortcuts; section hash tables by group; uniqueness checks; custom shortcut create/add/remove; global shortcuts read/write.
- **Dependencies:** `keyboard-shortcuts` XML parser, GSettings, GtkListStore, `CcKeyboardItem`.
- **Integration role:** Data backend for shortcut pages/editors.
- **Risks/study notes:** Reset/collision behavior can affect multiple items; reliance on file discovery order from data dirs requires duplicate-file guarding (implemented via `loaded_files`).

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-manager.h`
- **Purpose:** Public manager API and construction.
- **Key symbols:** load/store/reset/collision/custom-shortcut functions.
- **Integration:** Used by shortcut page/editor/group/row.
- **Risks/study notes:** Consumers should subscribe to signals to keep UI models synchronized.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-panel.blp`
- **Purpose:** Main Keyboard panel UI layout.
- **Key symbols/config:** groups for input sources, switching mode, special-character modifiers, shortcuts entrypoint.
- **Integration:** Wires callbacks to C panel controller and embeds `CcInputListBox`.
- **Risks/study notes:** Uses underline mnemonics broadly; translation impacts access keys.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-panel.c`
- **Purpose:** Keyboard panel controller: binds settings, opens subpages, defines Compose/LV3 modifier option sets.
- **Key symbols/config:** static `CcXkbModifier` definitions (`LV3_MODIFIER`, `COMPOSE_MODIFIER`), mappings for input-switch description and xkb-options secondary labels.
- **Dependencies:** GSettings (`org.gnome.desktop.input-sources`, `org.gnome.desktop.wm.keybindings`), `CcXkbModifierPage`, shortcut page.
- **Integration role:** Top-level navigation surface for keyboard-related subfeatures.
- **Risks/study notes:** Modifier option arrays are static and must stay aligned with actual XKB option names.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-panel.h`
- **Purpose:** Type declaration for panel class.
- **Key symbols:** `CcKeyboardPanel` final type over `CcPanel`.
- **Integration:** Registered via panel framework macro.
- **Risks/study notes:** No direct API beyond type.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-editor.blp`
- **Purpose:** Dialog UI for creating/editing shortcuts.
- **Key symbols/config:** stack pages (`edit`, `standard`, `custom`), header buttons (`Add/Done/Cancel`), conflict labels, key event controller.
- **Integration:** Template callbacks map to editor logic for capture/validation/save/remove.
- **Risks/study notes:** Correct page/header mode transitions are crucial for editing UX clarity.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-editor.c`
- **Purpose:** Implements shortcut capture, validation, collision resolution, custom shortcut form handling, and persistence through manager.
- **Key symbols:** editor modes (`CREATE`/`EDIT`), page modes, `custom_combo`, `collision_item`, system-shortcut inhibition, keypress handler.
- **Dependencies:** `CcKeyboardManager`, `CcKeyboardItem`, accelerator helper functions.
- **Integration role:** Opened from shortcut groups/rows; writes through manager/item APIs.
- **Risks/study notes:** Potential bug: command editability is applied to `name_entry` instead of `command_entry` in `setup_keyboard_item()`. Collision handling removes only conflicting combo (intentional for multi-bindings).

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-editor.h`
- **Purpose:** Public API for shortcut editor dialog.
- **Key symbols:** constructor, item getter/setter, mode getter/setter, `CcShortcutEditorMode`.
- **Integration:** Used by group/page when opening editor.
- **Risks/study notes:** Caller should set mode and item consistently.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-group.blp`
- **Purpose:** Template for one shortcut-section group list.
- **Key symbols/config:** boxed list with row activation + vertical keynav propagation.
- **Integration:** Backed by `CcKeyboardShortcutGroup` model/filter logic.
- **Risks/study notes:** Simple shell; behavior mostly in C.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-group.c`
- **Purpose:** Section-level adapter: sorts/filter shortcuts, shows add row for custom section, tracks modified-count text, launches editor on row activation.
- **Key symbols:** properties `empty`, `modified-text`; `GtkFilterListModel`; per-section group widgets for search and subview.
- **Dependencies:** keyboard item matching, shortcut row/editor widgets.
- **Integration role:** Building block for both section subpages and aggregated search results.
- **Risks/study notes:** `search_terms` pointer is externally supplied and not duplicated here; lifecycle assumptions should remain consistent with page owner.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-group.h`
- **Purpose:** Public constructor and filter/model access for shortcut groups.
- **Key symbols:** `cc_keyboard_shortcut_group_new`, `get_model`, `set_filter`.
- **Integration:** Used by shortcut page.
- **Risks/study notes:** Requires model item type `CC_TYPE_KEYBOARD_ITEM`.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-page.blp`
- **Purpose:** Full Keyboard Shortcuts navigation UI (section list, search results, per-section subview, reset dialog).
- **Key symbols/config:** search bar/entry, section stack pages, reset-all alert, overview shortcut toggle, subview for selected section/custom empty state.
- **Integration:** Controller in C wires manager data/events and navigation.
- **Risks/study notes:** Multi-stack navigation means state-reset on show is important.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-page.c`
- **Purpose:** Orchestrates shortcut sections, search/filter, section navigation, custom shortcut empty state, overview key setting binding, reset-all flow.
- **Key symbols/config:** `sections` (`GListStore` of section stores), `filtered_shortcuts` flatten model, manager signal callbacks, mutter `overlay-key` mapping.
- **Dependencies:** `CcKeyboardManager`, group/editor/row widgets, GSettings `org.gnome.mutter`.
- **Integration role:** Main shortcuts browser/editor entry in keyboard panel.
- **Risks/study notes:** `on_reset_all_dialog_response_cb()` returns early on first custom item (likely should skip/continue), potentially preventing full reset. `finalize` clears `sections` twice (harmless but cleanup bug smell).

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-page.h`
- **Purpose:** Type + constructor for shortcut page.
- **Key symbols:** `CcKeyboardShortcutPage`, `cc_keyboard_shortcut_page_new()`.
- **Integration:** Invoked from keyboard panel on “View and Customize Shortcuts”.
- **Risks/study notes:** No extra API; behavior all internal.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-row.blp`
- **Purpose:** Row template for a shortcut item in list.
- **Key symbols/config:** accelerator label, reset button in revealer, edit icon suffix.
- **Integration:** Bound to row logic and manager reset callback.
- **Risks/study notes:** Revealer UX indicates non-default state.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-row.c`
- **Purpose:** Binds `CcKeyboardItem` data into row UI and handles per-row reset.
- **Key symbols:** property bindings for title/accel/reset visibility; transform binding `key-combos -> label`; style change for modified shortcuts.
- **Dependencies:** `CcKeyboardManager`, accelerator string conversion helper.
- **Integration role:** Used in shortcut groups for per-item display.
- **Risks/study notes:** Only primary combo displayed in label though model supports multiple combos.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-keyboard-shortcut-row.h`
- **Purpose:** Public constructor and item accessor for shortcut row.
- **Key symbols:** `cc_keyboard_shortcut_row_new`, `get_item`.
- **Integration:** Called by group row factory.
- **Risks/study notes:** Requires manager pointer for reset action behavior.

### `sources/desktop/gnome-control-center/panels/keyboard/cc-xkb-modifier-page.blp`
- **Purpose:** Template for modifier-option subpage (Compose / Alternate Characters key).
- **Key symbols/config:** `switch_row` for enable/disable and `options_group` for option list.
- **Integration:** Instantiated by `cc_xkb_modifier_page_new()` from keyboard panel.
- **Risks/study notes:** Behavior depends on companion C implementation (not included here); template reflects two-tier control model (master switch + choices).

