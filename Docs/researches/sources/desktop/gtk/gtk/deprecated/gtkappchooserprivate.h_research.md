# Research: sources/desktop/gtk/gtk/deprecated/gtkappchooserprivate.h

Source group: `group-010570-bc54f08058d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooser.c`
- **Purpose:** Defines `GtkAppChooser` as a `GtkWidget`-based interface for selecting apps (`GAppInfo`) by MIME/content type.
- **Important symbols/config:** `G_DEFINE_INTERFACE`, interface property `"content-type"` (`CONSTRUCT_ONLY`, read/write), public wrappers `gtk_app_chooser_get_content_type()`, `gtk_app_chooser_get_app_info()`, `gtk_app_chooser_refresh()`.
- **Dependencies:** GObject interface/property system, GIO `GAppInfo`, GTK type system.
- **Integration role:** Common contract consumed by `GtkAppChooserWidget`, `GtkAppChooserDialog`, and `GtkAppChooserButton`; callers can use one API across all three.
- **Risks:** Wrapper calls dispatch directly through iface vfuncs without defensive checks for missing implementations.
- **Study notes:** Entire API is deprecated in 4.10 and intended for removal in GTK 5.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooser.h`
- **Purpose:** Public interface declaration and ABI surface for `GtkAppChooser`.
- **Important symbols/config:** Type macros (`GTK_TYPE_APP_CHOOSER`, casts/checks), deprecated function declarations, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** `glib`, `gio`, `gdk` headers and visibility/deprecation macros.
- **Integration role:** Entry point for consumers and implementers to compile against the app chooser interface.
- **Risks:** Compile-time include guard enforces inclusion via `<gtk/gtk.h>`; direct include breaks builds.
- **Study notes:** Header confirms deprecation for all operational methods (`get_app_info`, `get_content_type`, `refresh`).

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserbutton.c`
- **Purpose:** Implements `GtkAppChooserButton`, a combo-box-driven app picker with optional “Other app…” dialog and custom menu items.
- **Important symbols/config:** Properties (`show-dialog-item`, `show-default-item`, `heading`, `modal`, overridden `content-type`), signals (`changed`, `custom-item-activated`, `activate`), `GtkAppChooser` iface vfuncs (`get_app_info`, `refresh`), internal model columns and `CUSTOM_ITEM_OTHER_APP`.
- **Dependencies:** `GtkComboBox`, `GtkListStore`, `GtkCellRenderer*`, `GtkAppChooserDialog`, GIO app discovery APIs (`g_app_info_get_*`), i18n.
- **Integration role:** Lightweight inline selector that escalates to full chooser dialog; interoperates via shared `GtkAppChooser` interface.
- **Risks:** Column enum/order readability is fragile (two trailing `gboolean` columns with opposite semantic comments), making maintenance error-prone; selection/dialog refresh logic relies on side effects and could regress if signal order changes.
- **Study notes:** On non-Windows it uses recommended/default app queries; custom items are hash-tracked for uniqueness and emit detailed activation signals.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserbutton.h`
- **Purpose:** Public API for creating/configuring `GtkAppChooserButton`.
- **Important symbols/config:** Constructor, custom item APIs, dialog/default visibility toggles, heading/modal accessors, deprecation annotations.
- **Dependencies:** `GtkWidget`, `GIcon`, GTK availability/deprecation macros.
- **Integration role:** Consumer-facing control API for embedding chooser behavior in compact form.
- **Risks:** Behavior-heavy methods (custom items, active custom selection) depend on internal ordering/state not visible in header.
- **Study notes:** Entire surface is deprecated in 4.10.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserdialog.c`
- **Purpose:** Implements `GtkAppChooserDialog` as a `GtkDialog` wrapper around `GtkAppChooserWidget` with heading/search/show-more/software actions.
- **Important symbols/config:** Construct-only `gfile` and overridden `content-type`, `heading` property, response handling (`GTK_RESPONSE_OK` updates “last used” app), template-bound children/callbacks, `gtk_app_chooser_dialog_new*` constructors.
- **Dependencies:** `GtkDialog`, `GtkHeaderBar`, `GtkSearchBar`, `GtkAppChooserWidget`, GIO (`GFile`, content type query, subprocess for `gnome-software`).
- **Integration role:** Full-screen/explicit selection flow used directly by apps and by `GtkAppChooserButton`’s “Other app…” path.
- **Risks:** `set_gfile_and_content_type()` does not check `g_file_query_info()` failure before dereference; launching hardcoded `gnome-software` is desktop-specific and may fail.
- **Study notes:** Uses template resource `/org/gtk/libgtk/ui/gtkappchooserdialog.ui`; internal search entry is wired into chooser via private helper.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserdialog.h`
- **Purpose:** Public declarations for dialog-based chooser API.
- **Important symbols/config:** Type macros, constructors for `GFile` or content type, embedded widget getter, heading setters/getters.
- **Dependencies:** Deprecated `GtkDialog`, GIO `GFile`.
- **Integration role:** Stable compile-time contract for app-level “Open With” style dialogs.
- **Risks:** API allows two content sources (`gfile` vs `content-type`); actual precedence behavior is implementation-defined in `.c`.
- **Study notes:** Deprecated in 4.10 along with the rest of app chooser widgets.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserprivate.h`
- **Purpose:** Private interface internals shared by chooser implementations.
- **Important symbols/config:** `GtkAppChooserIface` vfunc layout (`get_app_info`, `refresh`), `GTK_APP_CHOOSER_GET_IFACE`, internal `_gtk_app_chooser_widget_set_search_entry()`.
- **Dependencies:** Private access to `GtkAppChooserWidget`, `GtkEditable`.
- **Integration role:** Glue between public interface wrappers and concrete implementations; also bridges dialog search UI into chooser widget filtering.
- **Risks:** Old-style interface macro usage and private symbol coupling increase break risk during refactors.
- **Study notes:** Not for external consumers; controls cross-file internal behavior.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserwidget.c`
- **Purpose:** Core app list UI for chooser stack, with sections, sorting, filtering, selection, activation, and app-info monitor refresh.
- **Important symbols/config:** Internal `GtkAppItem` model object (`is_default/is_recommended/is_fallback`), properties (`show-default/recommended/fallback/other/all`, `default-text`, overridden `content-type`), signals (`application-selected`, `application-activated`), `GtkListView` + `GtkSingleSelection` + `GtkFilterListModel` + `GtkSortListModel`.
- **Dependencies:** GTK4 list models/factories/sorters/filters, GIO app enumeration and monitor APIs, i18n strings.
- **Integration role:** Primary chooser implementation reused directly and embedded in dialog; implements `GtkAppChooser` interface methods.
- **Risks:** Platform divergence (`#ifndef G_OS_WIN32` around recommended/fallback discovery), full list rebuild on refresh can be expensive, filter/search binding assumes external entry lifetime management.
- **Study notes:** Section headers are computed via custom section sorter; private search hook disables entry when “no apps” overlay is visible.

## `sources/desktop/gtk/gtk/deprecated/gtkappchooserwidget.h`
- **Purpose:** Public API for standalone chooser widget configuration.
- **Important symbols/config:** Constructor and property setter/getter methods for visibility groups and empty-state text.
- **Dependencies:** `GtkWidget`, GIO.
- **Integration role:** Exposes granular chooser controls that dialog reuses internally.
- **Risks:** Public toggles can trigger frequent refresh/rebuild cycles in large app environments.
- **Study notes:** All methods are deprecated since 4.10.

## `sources/desktop/gtk/gtk/deprecated/gtkassistant.c`
- **Purpose:** Implements deprecated multi-step wizard container (`GtkAssistant`) and per-page metadata object (`GtkAssistantPage`), including navigation flow, button policy, and page model exposure.
- **Important symbols/config:** Page types (`INTRO/CONTENT/CONFIRM/SUMMARY/PROGRESS/CUSTOM`), signals (`prepare`, `apply`, `close`, `cancel`, internal `escape` action), construct-only `use-header-bar`, readable `pages` (`GListModel`), forward-page callback (`GtkAssistantPageFunc`), internal visited-page stack.
- **Dependencies:** `GtkWindow`, `GtkStack`, `GtkHeaderBar`, template resource `/org/gtk/libgtk/ui/gtkassistant.ui`, Buildable interface hooks, GObject list model implementation (`GtkAssistantPages`).
- **Integration role:** Legacy wizard framework that orchestrates page sequencing and button sensitivity/visibility, plus builder-time page embedding (`GtkAssistantPage` objects or direct children).
- **Risks:** Complex state machine (visited history + dynamic visibility + custom forward function) is regression-prone; a few code quality issues exist (e.g., unreachable `g_object_unref` after `return` in `gtk_assistant_insert_page()`), and button-state heuristics are acknowledged as imperfect in comments.
- **Study notes:** Supports alternative button order and optional header-bar migration of action widgets; `commit()` mutates cancellation/back behavior for irreversible flows.

## `sources/desktop/gtk/gtk/deprecated/gtkassistant.h`
- **Purpose:** Public API and type definitions for `GtkAssistant` and `GtkAssistantPage`.
- **Important symbols/config:** `GtkAssistantPageType` enum semantics, navigation/page management APIs, forward-page function signature, page metadata APIs, action-widget APIs, page list model getter.
- **Dependencies:** `GtkWindow` base type, GObject/GTK macros.
- **Integration role:** External contract for applications and UI builders using wizard workflows.
- **Risks:** API correctness depends on caller ending flows with valid terminal page types and managing completeness/page-type transitions consistently.
- **Study notes:** Header-level docs capture expected flow invariants and confirm full deprecation in GTK 4.10 (removal planned for GTK 5).

