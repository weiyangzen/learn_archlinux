# Research: sources/desktop/gtk/gtk/gtkfilesystemmodelprivate.h

Source group: `group-010527-0fd6d849f694`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkfiledialog.c`
- **Purpose**: Implements `GtkFileDialog`, a high-level async file chooser wrapper (open/save/select folder, single/multiple, text-file variants).
- **Important symbols/config**: GObject properties (`title`, `modal`, `filters`, `default-filter`, `initial-*`, `accept-label`); async helpers (`create_file_chooser`, `response_cb`, `finish_file_op`, `finish_multiple_files_op`); `GTask` source-tag checks enforce correct `*_finish` pairing.
- **Dependencies**: `GtkFileChooserNative`/`GtkFileChooser` (deprecated API blocks intentionally used), `GtkDialogError`, `GFile`, `GListModel`, `gtktextencodingprivate.h` (encodings/line endings), i18n (`_()`).
- **Integration role**: Main public implementation behind `gtkfiledialog.h`; bridges modern async API to native platform chooser behavior.
- **Risks**: `set_initial_file()` early-returns while notifications are frozen (potential notify-thaw imbalance risk); filter/default-filter consistency is advisory only; backend-specific chooser “choices” may vary.
- **Study notes**: Track cancel/dismiss/error mapping (`CANCELLED` vs `DISMISSED`), and how text-file APIs stash choice IDs via object data (`"choices"`).

### `sources/desktop/gtk/gtk/gtkfiledialog.h`
- **Purpose**: Public API surface for `GtkFileDialog`.
- **Important symbols/config**: `G_DECLARE_FINAL_TYPE`; async start/finish pairs; version gates (`GDK_AVAILABLE_IN_4_10`, text APIs in `4_18`).
- **Dependencies**: `GFile`, `GListModel`, `GtkWindow`, `GCancellable`, `GtkFileFilter`.
- **Integration role**: Stable contract used by applications; maps directly to implementation in `gtkfiledialog.c`.
- **Risks**: Consumers must call matching `*_finish` for each start method; some API behavior depends on platform chooser capabilities.
- **Study notes**: Version macros document API evolution (base dialog vs text-specific additions).

### `sources/desktop/gtk/gtk/gtkfilefilter.c`
- **Purpose**: Implements `GtkFileFilter` rule engine (pattern/suffix/mime/pixbuf formats), buildable parsing, and serialization.
- **Important symbols/config**: `FilterRule` + `FilterRuleType`; `gtk_file_filter_match`; `gtk_file_filter_get_strictness`; `gtk_file_filter_to_gvariant` / `new_from_gvariant`; construct-only props `patterns`/`mime-types`/`suffixes`.
- **Dependencies**: `GtkFilter` base class, `GFileInfo`, content-type APIs, `GdkPixbuf`; platform blocks for macOS/Android/Win32 interop.
- **Integration role**: Shared filter primitive for file chooser and generic `GtkFilterListModel` use on `GFileInfo` lists.
- **Risks**: Rule list is OR-based; pattern case behavior differs by platform while suffix is explicitly case-insensitive; deprecated pixbuf format path may age poorly.
- **Study notes**: `attributes` optimization is key: filter declares required `GFileInfo` attrs (`display-name`, `content-type`) to avoid over-querying.

### `sources/desktop/gtk/gtk/gtkfilefilter.h`
- **Purpose**: Public declarations for `GtkFileFilter`.
- **Important symbols/config**: legacy-style type macros; APIs for adding rules; availability/deprecation tags (`add_pixbuf_formats` deprecated in 4.20, `add_mime_types` in 4.22).
- **Dependencies**: GObject/GDK types, `GVariant`.
- **Integration role**: Public API consumed by file dialogs/choosers and model filtering layers.
- **Risks**: `gtk_file_filter_new()` starts with “match none” until rules are added.
- **Study notes**: `to_gvariant`/`new_from_gvariant` matter for portal/IPC-compatible filter transfer.

### `sources/desktop/gtk/gtk/gtkfilefilterprivate.h`
- **Purpose**: Private platform-bridge declarations for converting/storing filter rules.
- **Important symbols/config**: Win32 pattern export, macOS `NSArray` conversion, Android JNI list population.
- **Dependencies**: platform config macros, Foundation/JNI headers.
- **Integration role**: Consumed by backend-specific chooser launch code.
- **Risks**: Divergent platform support (e.g., Android ignores non-MIME rules).
- **Study notes**: Good map of what rule types survive native backend translation.

### `sources/desktop/gtk/gtk/gtkfilelauncher.c`
- **Purpose**: Implements async “open file with app” and “open containing folder” operations.
- **Important symbols/config**: properties `file`, `always-ask`, `writable`; async APIs `launch`/`open_containing_folder`; portal vs fallback path selection.
- **Dependencies**: OpenURI portal helper, deprecated `gtk_show_uri_*` fallback, Win32 helpers, Android JNI/toplevel helpers, `GtkDialogError`.
- **Integration role**: Cross-platform launch abstraction parallel to `GtkUriLauncher` but file-centric.
- **Risks**: Feature parity differs by platform (e.g., containing-folder unsupported on Android); non-native files rejected for containing-folder; portal availability changes behavior.
- **Study notes**: Error normalization is important: GTK dialog errors wrap IO/backend failures in user-facing async completion.

### `sources/desktop/gtk/gtk/gtkfilelauncher.h`
- **Purpose**: Public API declarations for `GtkFileLauncher`.
- **Important symbols/config**: versioned properties (`always-ask` 4.12, `writable` 4.14), async start/finish pairs.
- **Dependencies**: `GFile`, `GtkWindow`, async Gio types.
- **Integration role**: Application-facing launcher contract for file opening workflows.
- **Risks**: Requires non-NULL file for operations; consumers must still handle backend-specific runtime errors.
- **Study notes**: Small API but behavior-rich due to backend routing in `.c`.

### `sources/desktop/gtk/gtk/gtkfilesystemmodel.c`
- **Purpose**: Internal `GListModel` representing directory contents with async enumeration, filtering, visibility, and monitoring.
- **Important symbols/config**: `FileModelNode`; freeze/thaw batching; `file_lookup` hash for `GFile->index`; visibility flags (`show_hidden`, `show_files`, `show_folders`, `filter_folders`, `can_select_files`); signal `finished-loading`.
- **Dependencies**: Gio async file APIs (`GFileEnumerator`, monitor), `GtkFileFilter`/`GtkFilter`, file chooser utility helpers.
- **Integration role**: Core internal model feeding file chooser-style UIs with live updates and filter metadata attrs (`filechooser::visible`, `filtered-out`, `selectable`).
- **Risks**: Index bookkeeping is complex (`n_nodes_valid`, on-demand hash rebuild); async monitor/enumerator races require careful cancellation/freeze handling.
- **Study notes**: Understand `node_compute_visibility_and_filters()` pipeline first; then monitor callbacks and thaw scheduling (`50ms`) for UI batching.

### `sources/desktop/gtk/gtk/gtkfilesystemmodelprivate.h`
- **Purpose**: Private API contract for `GtkFileSystemModel`.
- **Important symbols/config**: constructors, query/update helpers, visibility/filter toggles, selectability control.
- **Dependencies**: Gio + deprecated file chooser headers.
- **Integration role**: Used internally by file chooser subsystem (not public GTK API).
- **Risks**: Private ABI; direct consumers must track GTK internals closely.
- **Study notes**: Function names make model lifecycle explicit: construct, feed/update infos, then tune visibility/filter semantics.

### `sources/desktop/gtk/gtk/gtkfilethumbnail.c`
- **Purpose**: Internal widget showing file icon/thumbnail from `GFileInfo`, with lazy async attribute query fallback.
- **Important symbols/config**: properties `icon-size`, `file-info`; `get_thumbnail()` + `thumbnail_queried_cb`; `filechooser::queried` marker to avoid repeated queries.
- **Dependencies**: `GtkImage`, icon theme, file chooser utility icon helper, Gio async query.
- **Integration role**: Thumbnail/icon renderer likely embedded in file list rows.
- **Risks**: Async callback updates mutable `self->info`; cancellation handling is essential to avoid stale updates.
- **Study notes**: First path tries existing `standard::icon`; second path fetches thumbnail-related attrs and refreshes image.

### `sources/desktop/gtk/gtk/gtkfilethumbnailprivate.h`
- **Purpose**: Private declarations for `GtkFileThumbnail`.
- **Important symbols/config**: type macros, getters/setters for `GFileInfo` and icon size.
- **Dependencies**: Gio, filesystem model private header.
- **Integration role**: Internal API for chooser/list widgets to set current file info.
- **Risks**: Private-only API; no compatibility guarantees.
- **Study notes**: Minimal surface; behavior lives almost entirely in `.c`.

### `sources/desktop/gtk/gtk/gtkfilter.c`
- **Purpose**: Base class implementation for GTK filtering abstractions.
- **Important symbols/config**: virtuals `match`, `get_strictness`; signal `changed`; private watch/unwatch vfunc plumbing for reactive filtering.
- **Dependencies**: GObject, expressions (`GtkExpression`) for default watch support.
- **Integration role**: Foundation for all GTK filters (`GtkFileFilter`, expression/string filters, etc.) and `GtkFilterListModel`.
- **Risks**: Subclasses that forget to implement `match` trigger runtime critical and behave as non-matching.
- **Study notes**: Watch API (`gtk_filter_watch/unwatch`) is private but central for item-property reactive filtering (4.20+ behavior).

### `sources/desktop/gtk/gtk/gtkfilter.h`
- **Purpose**: Public `GtkFilter` type + enums for strictness and change semantics.
- **Important symbols/config**: `GtkFilterMatch`, `GtkFilterChange` (+ rewatch variants), derivable class with `match` and optional `get_strictness`.
- **Dependencies**: GDK/GLib object system.
- **Integration role**: Public contract enabling filter implementations and filter-aware models.
- **Risks**: Incorrect `GtkFilterChange` emission reduces model optimization quality.
- **Study notes**: Rewatch enum values align with private watch mechanism used by `GtkFilterListModel`.

### `sources/desktop/gtk/gtk/gtkfilterlistmodel.c`
- **Purpose**: `GListModel` adapter that exposes only items matching a `GtkFilter`, with optional incremental processing and item watching.
- **Important symbols/config**: state machine on `strictness`; bitsets `matches`/`pending`; idle incremental worker; `watch-items` mode with per-item watches.
- **Dependencies**: `GtkBitset`, `GtkFilter`(+private watch API), `GtkSectionModel`.
- **Integration role**: Generic filtering layer for large list models; propagates `items-changed` and section changes from source model.
- **Risks**: Complexity around splice/refilter/watch synchronization; item_changed lookup is linear scan by identity (can be costly on large models).
- **Study notes**: Read `gtk_filter_list_model_refilter()` carefully; it encodes optimization paths for `LESS_STRICT`/`MORE_STRICT`/`DIFFERENT` changes.

### `sources/desktop/gtk/gtk/gtkfilterlistmodel.h`
- **Purpose**: Public API declarations for `GtkFilterListModel`.
- **Important symbols/config**: model/filter setters, incremental control, pending count, watch-items toggle (since 4.20).
- **Dependencies**: `GListModel`, `GtkFilter`.
- **Integration role**: Standard application entry point for filtered list presentation.
- **Risks**: Caller must ensure filter accepts underlying item types; API intentionally does not enforce type compatibility.
- **Study notes**: `pending` is only meaningful with incremental filtering enabled.

### `sources/desktop/gtk/gtk/gtkfilterprivate.h`
- **Purpose**: Private extension of `GtkFilter` class with watch/unwatch vfuncs and callback typedef.
- **Important symbols/config**: `GtkFilterClassPrivate`, `GtkFilterWatchCallback`, private helpers `gtk_filter_watch/unwatch`.
- **Dependencies**: `GtkExpression`.
- **Integration role**: Bridge enabling `GtkFilterListModel` to subscribe to item property changes through filter implementations.
- **Risks**: Private ABI; misuse can leak watches or miss refilter updates.
- **Study notes**: “rewatch” `GtkFilterChange` values in public enum are designed to coordinate with this private interface.

### `sources/desktop/gtk/gtk/gtkfixed.c`
- **Purpose**: Implements legacy fixed-position container widget `GtkFixed` atop `GtkFixedLayout`.
- **Important symbols/config**: child management (`put`, `move`, `remove`), transform-based positioning APIs, buildable child insertion behavior.
- **Dependencies**: `GtkFixedLayout`, widget internals, `GskTransform`.
- **Integration role**: Compatibility/simple-placement container where callers control coordinates/transforms explicitly.
- **Risks**: Non-adaptive layout pitfalls (i18n/fonts/themes/RTL), as documented; easy to create brittle UIs.
- **Study notes**: In GTK4, position is represented as child transform, not old integer allocation fields.

### `sources/desktop/gtk/gtk/gtkfixed.h`
- **Purpose**: Public declarations for `GtkFixed`.
- **Important symbols/config**: classic type macros; APIs for positioning and transform get/set.
- **Dependencies**: `GtkWidget`, `GskTransform`.
- **Integration role**: Public widget API for explicit placement scenarios.
- **Risks**: Encourages manual layout management; poor fit for responsive/localized UIs.
- **Study notes**: `gtk_fixed_get_child_position()` derives translation from transforms.

### `sources/desktop/gtk/gtk/gtkfixedlayout.c`
- **Purpose**: Layout manager implementing fixed-position allocation via per-child `GskTransform`.
- **Important symbols/config**: `GtkFixedLayoutChild:transform` property; measure uses transformed bounds; allocate applies child preferred size + transform.
- **Dependencies**: `GtkLayoutManager`, `GtkLayoutChild`, Graphene, GSK transforms.
- **Integration role**: Engine behind `GtkFixed`; reusable as standalone layout manager.
- **Risks**: Request/measure math depends on transform correctness; fixed-size assumptions still fragile under content changes.
- **Study notes**: `measure` computes container extents by transforming child min/nat rects; this is key for understanding size negotiation.

### `sources/desktop/gtk/gtk/gtkfixedlayout.h`
- **Purpose**: Public API for `GtkFixedLayout` and `GtkFixedLayoutChild`.
- **Important symbols/config**: final types, constructor, child transform getter/setter.
- **Dependencies**: `GtkLayoutManager`.
- **Integration role**: Official API to use transform-based fixed layout without `GtkFixed` wrapper.
- **Risks**: Same maintenance/i18n/adaptivity tradeoffs as other fixed layouts.
- **Study notes**: Child transform API is the primary customization point; no auto-placement policies exist.

