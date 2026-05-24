# Research: sources/desktop/gtk/gtk/gtkemojicompletionprivate.h

Source group: `group-010522-0addab53560b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtkeditable.c`
- **Purpose:** Core implementation of the `GtkEditable` interface: signal definitions, default behavior, shared helpers, property plumbing, and delegate support.
- **Important symbols/config:** `signals[]` (`insert-text`, `delete-text`, `changed`), `quark_editable_data` (stores class property-offset metadata), default vfuncs (`do_insert_text`, `do_delete_text`, `get_text`, `get_complete_text`, selection bounds), helper APIs like `gtk_editable_install_properties()` and delegate get/set property helpers.
- **Dependencies:** GObject type/signal system, UTF-8 helpers (`g_utf8_*`), `GtkEntryBuffer` limits, accessibility state enums, private marshallers.
- **Integration role:** Base contract used by editable widgets (`GtkEntry`, `GtkText`, `GtkEditableLabel`, etc.), including delegate forwarding pattern and canonical property/signal behavior.
- **Risks:** Delegate-based implementers must provide `get_delegate` and call `init_delegate`/`finish_delegate`; otherwise default paths can hit critical warnings or broken forwarding. Property offset misuse can route wrong properties. UTF-8 char-index semantics can cause subtle bugs if callers assume byte offsets.
- **Study notes:** Distinguish low-level signals (`insert-text`, `delete-text`) from higher-level state sync (`changed`/notify). Note explicit non-propagation rules to avoid delegate recursion.

### FILE: `sources/desktop/gtk/gtk/gtkeditable.h`
- **Purpose:** Public interface declaration for `GtkEditable`.
- **Important symbols/config:** `GtkEditableInterface` vfunc/signals table, `GtkEditableProperties` enum, delegate helper API, availability tags (`GDK_AVAILABLE_IN_*`) including newer `complete-text` and accessibility helper.
- **Dependencies:** `GtkWidget`, `GtkAccessible`, GType/GObject macros.
- **Integration role:** Defines ABI/API contract implemented by editable widgets and consumed by toolkit/application code.
- **Risks:** Implementers must match property IDs and vfunc semantics exactly; interface misuse tends to fail at runtime (property lookup, virtual dispatch).
- **Study notes:** `do_insert_text`/`do_delete_text` are virtual operation entry points; `insert_text`/`delete_text` are signal handlers.

### FILE: `sources/desktop/gtk/gtk/gtkeditablelabel.c`
- **Purpose:** `GtkEditableLabel` widget: shows a label but switches to inline text editing mode.
- **Important symbols/config:** Internal children (`GtkStack`, `GtkLabel`, `GtkText` entry), `PROP_EDITING`, actions (`editing.start`, `editing.stop`, `clipboard.copy`, `menu.popup`), shortcuts (Enter/Escape/Menu/F10), drag/drop and context menu handlers.
- **Dependencies:** `GtkEditable` delegate API, gesture controllers, DnD controllers, focus controller, popover menu, stack/bin layout.
- **Integration role:** Concrete `GtkWidget` implementing `GtkEditable` by delegating to internal `GtkText`; keeps non-editing label view in sync with delegated text.
- **Risks:** Mode transitions can overwrite text depending on `commit` path; focus-leave timing (`g_timeout_add(100)`) is race-sensitive but intentionally debounced. Correct property offset (`NUM_PROPERTIES + GTK_EDITABLE_PROP_*`) is critical.
- **Study notes:** Good reference implementation of delegate-based editable widgets, including action enable/disable tied to `editable` property.

### FILE: `sources/desktop/gtk/gtk/gtkeditablelabel.h`
- **Purpose:** Public API for `GtkEditableLabel`.
- **Important symbols/config:** Final type declaration, constructor, edit-mode control/query APIs.
- **Dependencies:** `GtkWidget` type system.
- **Integration role:** Thin public surface; most editable behavior comes via `GtkEditable` interface rather than label-specific methods.
- **Risks:** Consumers may overlook that editable text APIs are on `GtkEditable`, not this header.
- **Study notes:** Use `gtk_editable_*` APIs on `GTK_EDITABLE(label)` for text operations.

### FILE: `sources/desktop/gtk/gtk/gtkemojichooser.c`
- **Purpose:** Popover emoji picker with categories, search, recent-history, variation selection, and keyboard navigation.
- **Important symbols/config:** `GtkEmojiChooser`/`GtkEmojiChooserChild`, `EmojiSection`, signal `emoji-picked`, `MAX_RECENT`, section-scroll action (`scroll.section`), incremental population idle (`populate_emoji_chooser`), resource loading (`get_emoji_data*`), GSettings key `recently-used-emoji`.
- **Dependencies:** GtkPopover/template UI, flow boxes, gestures, adjustments/animated scrolling, GSettings, GResource/GVariant emoji datasets, profiler marks.
- **Integration role:** Reusable picker used by text-entry UX; emits chosen emoji as UTF-8 and maintains recent selections.
- **Risks:** Requires resource/schema availability; fallback eventually asserts on missing English emoji data. Complex focus/nav code is sensitive to layout/template changes. Emoji filtering/rendering may hide glyphs on fallback-font width heuristics.
- **Study notes:** Data schema is heavily index-based (`g_variant_get_child`), so schema drift is high risk. Population is intentionally time-sliced for responsiveness.

### FILE: `sources/desktop/gtk/gtk/gtkemojichooser.h`
- **Purpose:** Public type/constructor declaration for emoji chooser.
- **Important symbols/config:** Type macros, `gtk_emoji_chooser_new()`, autoptr cleanup.
- **Dependencies:** `GtkWidget`/GType.
- **Integration role:** Minimal public entry point; behavior is primarily signal/action/template-driven in `.c`.
- **Risks:** Signal/property usage is by convention/docs (e.g., connect to `"emoji-picked"`), not strongly surfaced here.
- **Study notes:** Keep this header stable; feature surface is intentionally small.

### FILE: `sources/desktop/gtk/gtk/gtkemojicompletion.c`
- **Purpose:** Private inline emoji shortcode completion popover for `GtkText` (e.g., `:smile` style completion).
- **Important symbols/config:** `GtkEmojiCompletion` state (`entry`, `text`, `length`, `offset`, `n_matches`, active row/variation), key handler for navigation/activation, `MAX_ROWS` paging, colon-trigger parsing in `update_completion()`, variation UI via row-local stack/flowbox.
- **Dependencies:** Private `GtkText` APIs (`gtk_text_enter_text`, key controller access), `GtkEditable`, list/flow widgets, emoji data loader (`get_emoji_data()`), template resource.
- **Integration role:** Internal companion widget attached to a text widget, handling live match popup and insertion.
- **Risks:** Built on private APIs and private header; brittle across internal refactors. Variant schema assumptions must match resource format exactly. Token detection logic is simple and may miss non-alnum locale edge cases.
- **Study notes:** Signal blocking around insertion avoids recursive updates; review carefully when changing text-change semantics.

### FILE: `sources/desktop/gtk/gtk/gtkemojicompletionprivate.h`
- **Purpose:** Private header exposing `GtkEmojiCompletion` type and constructor for internal GTK use.
- **Important symbols/config:** Type macros and `gtk_emoji_completion_new(GtkText*)`.
- **Dependencies:** `GtkText`.
- **Integration role:** Internal wiring point between text widgets and completion popover implementation.
- **Risks:** Not public API; external reliance would be unsupported/unstable.
- **Study notes:** Acts as internal boundary only; keep usage scoped to GTK internals.

