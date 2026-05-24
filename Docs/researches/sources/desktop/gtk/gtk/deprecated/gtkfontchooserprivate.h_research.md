# Research: sources/desktop/gtk/gtk/deprecated/gtkfontchooserprivate.h

Source group: `group-010575-15ff5452dfde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/deprecated/gtkentrycompletion.h`
- **Purpose:** Public API declaration for deprecated `GtkEntryCompletion`, the model-backed text completion helper for entries.
- **Important symbols/config:** `GtkEntryCompletionMatchFunc`; constructors `gtk_entry_completion_new*`; model/match APIs; behavior toggles (`inline`, `popup`, `minimum_key_length`); all operational APIs marked `GDK_DEPRECATED_IN_4_10`; match func itself deprecated in 4.20 with no replacement.
- **Dependencies:** Deprecated tree/model stack (`GtkTreeModel`, `GtkListStore`, `GtkCellArea`, `GtkTreeViewColumn`, `GtkTreeModelFilter`) plus `Gdk`/GObject type macros.
- **Integration role:** Header-only contract used by legacy widgets/apps still wiring completion to `GtkEditable`/tree-model data.
- **Risks:** Heavy reliance on deprecated model/view types; matching key is normalized/case-folded which can surprise locale-sensitive matching; API lifetime is legacy-only.
- **Study notes:** Check implementation for how prefix computation and popup sizing interact with model filtering; migration path is likely custom completion UI since docs say “no replacement”.

### `sources/desktop/gtk/gtk/deprecated/gtkfilechooser.c`
- **Purpose:** Defines `GtkFileChooser` interface behavior and convenience wrappers over interface vfunc/property access.
- **Important symbols/config:** `G_DEFINE_INTERFACE(GtkFileChooser, ...)`; interface properties (`action`, `filter`, `select-multiple`, `filters`, `shortcut-folders`, `create-folders`); error domain `gtk_file_chooser_error_quark`; wrapper methods for folder/file selection, filters, shortcuts, and choices.
- **Dependencies:** `gtkfilechooser.h/private.h`, GObject property system, `GFile`, `GListModel`, `GtkFileFilter`, generated type/marshaler infrastructure.
- **Integration role:** Central compatibility shim so concrete implementations (`Widget`, `Dialog`, `Native`) expose uniform API; wrappers enforce preconditions and normalize common behavior (`set_file` = unselect all + select).
- **Risks:** Entire API deprecated in 4.10 in favor of `GtkFileDialog`; mixed ownership semantics (notably `get_filter` unrefs after `g_object_get` hack); “random” file returned by `get_file` when multi-select.
- **Study notes:** Pay attention to which calls are pure property proxies vs vfunc dispatch; optional choice APIs are guarded by iface NULL-checks, so feature availability is implementation-dependent.

### `sources/desktop/gtk/gtk/deprecated/gtkfilechooser.h`
- **Purpose:** Public interface declaration for deprecated file chooser contract.
- **Important symbols/config:** `GtkFileChooserAction` enum (`OPEN`, `SAVE`, `SELECT_FOLDER`); `GtkFileChooserError` enum and `GTK_FILE_CHOOSER_ERROR` quark macro; full API surface for selection, filters, shortcuts, and custom choices; widespread `GDK_DEPRECATED_IN_4_10`.
- **Dependencies:** `GtkFileFilter`, `GtkWidget`, `GFile`, `GListModel`, GObject type macros.
- **Integration role:** ABI-facing header consumed by all legacy chooser implementations and applications.
- **Risks:** Error enum deprecated in 4.20 with no replacement; migration pressure to `GtkFileDialog`; callers must handle nullable/ownership conventions carefully.
- **Study notes:** Compare with `.c` wrappers to understand which methods are guaranteed and which rely on implementation vfuncs.

### `sources/desktop/gtk/gtk/deprecated/gtkfilechooserdialog.h`
- **Purpose:** Declares deprecated dialog-based concrete file chooser type.
- **Important symbols/config:** `GtkFileChooserDialog` type macros; constructor `gtk_file_chooser_dialog_new(..., first_button_text, ...)` (varargs button spec); deprecated in 4.10.
- **Dependencies:** Deprecated `GtkDialog` and `GtkFileChooser` APIs.
- **Integration role:** Legacy high-level modal UI endpoint implementing `GtkFileChooser`.
- **Risks:** Varargs API is misuse-prone (termination/order issues); deprecated path may lag modern platform dialog behavior.
- **Study notes:** For behavior details, inspect implementation file for how action/buttons are mapped.

### `sources/desktop/gtk/gtk/deprecated/gtkfilechoosernative.h`
- **Purpose:** Declares deprecated native-platform file chooser dialog wrapper.
- **Important symbols/config:** Final type `GtkFileChooserNative` (`G_DECLARE_FINAL_TYPE`); constructor with title/parent/action/accept/cancel labels; accept/cancel label getters/setters; deprecated in 4.10.
- **Dependencies:** `GtkNativeDialog` + deprecated `GtkFileChooser`.
- **Integration role:** Bridge to platform-native chooser UX while keeping old `GtkFileChooser` contract.
- **Risks:** Label customization may behave differently across backends; deprecation means new feature work likely bypasses this layer.
- **Study notes:** Check backend-specific implementation for which properties are honored per OS/portal.

### `sources/desktop/gtk/gtk/deprecated/gtkfilechooserwidget.h`
- **Purpose:** Declares deprecated embeddable file chooser widget type.
- **Important symbols/config:** `GtkFileChooserWidget` type macros; constructor `gtk_file_chooser_widget_new(action)`; deprecated in 4.10.
- **Dependencies:** `GtkBox` base and deprecated `GtkFileChooser` interface.
- **Integration role:** In-process widget embedding alternative to dialogs.
- **Risks:** Embedding legacy chooser UI can block migration to async `GtkFileDialog` patterns.
- **Study notes:** Useful to trace when assessing old preferences panes that still host file chooser inline.

### `sources/desktop/gtk/gtk/deprecated/gtkfontbutton.c`
- **Purpose:** Implements deprecated `GtkFontButton`, a button widget that launches a font chooser dialog and mirrors selection state.
- **Important symbols/config:** Internal state fields for title/font metadata/dialog refs/filter/language; signals `font-set` and action `activate`; properties (`title`, `modal`, `use-font`, `use-size`) plus installed `GtkFontChooser` properties; implements `GtkFontChooser` interface methods; default level = family/style/size.
- **Dependencies:** `GtkButton`, `GtkFontChooser(Dialog)`, `Pango` font objects/descriptions, GTK widget/layout APIs, i18n strings.
- **Integration role:** Composite widget wrapping `GtkFontChooserDialog` lifecycle; forwards chooser properties and exposes selected font through button label/size display.
- **Risks:** Deprecated in 4.10; dialog created lazily and cached, so state sync paths are complex; manual ownership transfers for filter callbacks and font objects can leak or dangle if modified incorrectly; label styling disables fallback intentionally.
- **Study notes:** Key flows are `gtk_font_button_clicked` (dialog creation/sync), `response_cb` (commit chosen font), and `gtk_font_button_take_font_desc` (canonical state update + notifications). Verify notification freeze/thaw symmetry when patching.

### `sources/desktop/gtk/gtk/deprecated/gtkfontbutton.h`
- **Purpose:** Public API declaration for deprecated `GtkFontButton`.
- **Important symbols/config:** Constructors `gtk_font_button_new*`; accessors for dialog title, modal behavior, and label rendering flags (`use-font`, `use-size`); deprecated in 4.10.
- **Dependencies:** `GtkButton`-related type system and base GTK headers.
- **Integration role:** Stable ABI surface for apps embedding font selection button UX.
- **Risks:** API is minimal and legacy; advanced font feature control is through `GtkFontChooser` interface properties, not explicit here.
- **Study notes:** Pair with `gtkfontchooser.h` to see full capability exposed via implemented interface.

### `sources/desktop/gtk/gtk/deprecated/gtkfontchooser.c`
- **Purpose:** Implements deprecated `GtkFontChooser` interface defaults, properties, signal registration, and generic wrapper functions.
- **Important symbols/config:** Interface properties (`font`, `font-desc`, `preview-text`, `show-preview-entry`, `level`, `font-features`, `language`); signal `font-activated`; wrappers for family/face/size/font desc, preview config, filter function, font map, level, language.
- **Dependencies:** `gtkfontchooser.h/private.h`, GObject interface/property system, `Pango` types, GTK private macros.
- **Integration role:** Shared contract layer used by chooser widget/dialog/button implementations; centralizes property names and convenience semantics.
- **Risks:** Deprecated in 4.10; wrapper behavior depends on iface methods being implemented (some optional like font-map); property-based getters allocate strings/boxed data requiring caller frees where documented.
- **Study notes:** `_gtk_font_chooser_font_activated` is internal helper for implementations to emit uniform activation signal.

### `sources/desktop/gtk/gtk/deprecated/gtkfontchooser.h`
- **Purpose:** Public interface declaration for deprecated font chooser abstraction.
- **Important symbols/config:** `GtkFontFilterFunc`; `GtkFontChooserLevel` bitflags (family/style/size/variations/features); `GtkFontChooserIface` vfunc table including optional font map hooks and `font_activated` signal slot; API declarations largely deprecated in 4.10, some types deprecated in 4.20.
- **Dependencies:** `GtkWidget`, `Pango` family/face/map/description, GObject interface machinery.
- **Integration role:** ABI contract allowing multiple chooser implementations to be used polymorphically.
- **Risks:** Legacy macro `GTK_FONT_CHOOSER_GET_IFACE` style and padded iface imply ABI constraints; no replacement for some fine-grained legacy concepts.
- **Study notes:** Distinguish required vfuncs (`get_font_family/face/size`, `set_filter_func`) from optional (`set/get_font_map`).

### `sources/desktop/gtk/gtk/deprecated/gtkfontchooserdialog.h`
- **Purpose:** Declares deprecated dialog implementation for font chooser.
- **Important symbols/config:** `GtkFontChooserDialog` type macros; constructor `gtk_font_chooser_dialog_new(title,parent)`; deprecated in 4.10.
- **Dependencies:** Deprecated `GtkDialog` base.
- **Integration role:** Traditional modal dialog implementation of `GtkFontChooser`.
- **Risks:** Deprecated path replaced by `GtkFontDialog`; future platform integration likely focused elsewhere.
- **Study notes:** Behavior and property forwarding should be checked in corresponding `.c` implementation.

### `sources/desktop/gtk/gtk/deprecated/gtkfontchooserprivate.h`
- **Purpose:** Private companion header for font chooser internals.
- **Important symbols/config:** `GTK_FONT_CHOOSER_DEFAULT_FONT_NAME` (`"Sans 10"`); internal signal helper declaration `_gtk_font_chooser_font_activated`.
- **Dependencies:** Includes public `gtkfontchooser.h`.
- **Integration role:** Shared internal constants/helper API across chooser implementations.
- **Risks:** Private header usage outside GTK internals would be brittle.
- **Study notes:** Default font constant is used by interface property defaults in `gtkfontchooser.c`.

### `sources/desktop/gtk/gtk/deprecated/gtkfontchooserwidget.h`
- **Purpose:** Declares deprecated embeddable widget implementation of `GtkFontChooser`.
- **Important symbols/config:** `GtkFontChooserWidget` type macros; constructor `gtk_font_chooser_widget_new()`; deprecated in 4.10.
- **Dependencies:** `GtkWidget` and font chooser interface ecosystem.
- **Integration role:** Non-dialog font selection UI for embedding in app layouts.
- **Risks:** Legacy widget likely diverges from newer async dialog-based UX and API direction.
- **Study notes:** Useful when mapping old UI code paths that still expect synchronous widget interaction.

