# Research: sources/desktop/gnome-shell/js/dbusServices/extensions/ui/extension-error-page.ui

Source group: `group-010229-68f8aa114887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/js/dbusServices/extensions/ui/extension-error-page.ui`

**Purpose**
- Defines a GTK/libadwaita template UI for an extension preferences error screen (`ExtensionPrefsErrorPage`).
- Presents a human-readable error description plus a detailed, copyable error body.

**Important symbols / configuration**
- Template root: `class="ExtensionPrefsErrorPage"` with `parent="AdwPreferencesPage"`.
- Main content structure:
  - Outer `AdwPreferencesGroup` containing a vertical `GtkBox` (`spacing=12`).
  - `GtkLabel` (`id="descriptionLabel"`): centered, wrapped, markup-enabled (`use-markup=True`) for formatted summary text.
  - Inner `AdwPreferencesGroup` titled **“Error Details”**.
- Error actions:
  - Header-suffix `GtkButton` with `action-name="page.copy-error"`, icon `edit-copy-symbolic`, tooltip “Copy Error”.
- Error detail view:
  - `GtkTextView` (`id="errorView"`), monospace, read-only, word wrapping, padded margins, styled with CSS class `card`.

**Dependencies**
- GTK4 widgets: `GtkBox`, `GtkLabel`, `GtkButton`, `GtkTextView`.
- libadwaita widgets: `AdwPreferencesPage`, `AdwPreferencesGroup`.
- Action system dependency: a `GAction` named `page.copy-error` must be installed by the backing JS class/controller.
- Template binding dependency: backing class must bind `descriptionLabel` and `errorView` IDs if it mutates content programmatically.

**Integration role**
- UI fragment for the extensions DBus service preferences flow, specifically the error/fallback page.
- Likely loaded by a JS class matching `ExtensionPrefsErrorPage`, which supplies error summary/details and handles copy-to-clipboard behavior.

**Risks / caveats**
- `use-markup=True` on `descriptionLabel` requires safe/escaped text handling to avoid malformed markup rendering.
- `GtkTextView` with large stack traces may impact readability/perf; no explicit scroll container appears in this XML.
- If `page.copy-error` is not registered, the copy button will be inert.
- Translatability is set for section labels/tooltips, but dynamic error strings depend on runtime localization strategy.

**Study notes**
- This file is pure presentation; behavior is defined in the corresponding JS class/action wiring.
- IDs (`descriptionLabel`, `errorView`) and action name (`page.copy-error`) are the key integration touchpoints to trace next.

