# Research: sources/desktop/kwin/po/uk/kwin.po

Source group: `group-011208-3440add9798b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/uk/kwin.po`

**Purpose**
- Ukrainian localization catalog for KWin (KDE window manager/compositor).
- Maps English UI/runtime strings (`msgid`) to Ukrainian (`msgstr`) across core WM, Wayland/X11 backends, effects/plugins, dialogs, and error messages.

**Important symbols / configuration**
- Standard GNU gettext PO structure: header + many `msgid`/`msgstr` entries.
- Header fields carry operational metadata:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-20`
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic)
  - `X-Generator: Lokalize 23.04.3`
- `msgctxt` is heavily used to disambiguate identical English strings (e.g., mouse button labels, action labels, placeholders).
- Source references (`#: file.cpp:line`) link each string to code/UI definitions.
- Obsolete entries are retained with `#~`, useful for history/migration tracking.

**Dependencies**
- Depends on gettext tooling and KDE i18n flow (POT extraction + PO merge/compile).
- Tightly coupled to KWin source identifiers and placeholders (`%1`, `%2`), Qt/KDE UI conventions (`@action`, `@label`, KUIT markup), and `.ui/.qml` text resources.

**Integration role**
- Acts as a runtime translation resource for Ukrainian locale in KWin.
- Covers broad product surface: compositor/backends, debug console, window operations, plugins (overview, windowview, screencast, zoom, etc.), rule settings (`*.kcfg` labels), and helper utilities.
- Also functions as a cross-module string index showing user-visible behavior and feature coverage.

**Risks**
- Placeholder/order mismatch risk (`%1`, `%2`) can break message rendering or semantics.
- Markup-sensitive entries (KUIT/HTML-like tags) risk malformed UI text if altered incorrectly.
- Accelerator markers (`&`) and shortcut terminology must remain consistent; mistranslation can cause UX confusion.
- Very large catalog increases drift risk when upstream `msgid`s change frequently (especially active Wayland/plugin areas).
- Obsolete (`#~`) strings can hide stale terminology if accidentally reintroduced.

**Study notes**
- High-signal clusters for architecture study:
  - `debug_console.*` strings reveal full input event taxonomy and diagnostics surface.
  - `main_wayland.cpp` options reveal Wayland session/startup/runtime flags.
  - `useractions.cpp` and `virtualdesktops.cpp` expose window-management command model and shortcut action set.
  - `rulesettings.kcfg`/`rulebooksettingsbase.kcfg` provide a near-complete schema of per-window rule capabilities.
- Use this PO as a “feature map” to locate corresponding implementation files quickly via `#:` references.

