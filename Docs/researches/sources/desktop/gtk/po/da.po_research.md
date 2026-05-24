# Research: sources/desktop/gtk/po/da.po

Source group: `group-010643-ee3ef681cf17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/da.po`

- **Purpose**
  - Danish gettext catalog for GTK/GDK/GSK and related GTK tools/UI resources.
  - Maps English source strings (`msgid`) to Danish translations (`msgstr`) across runtime errors, dialogs, accessibility labels, inspector UI, print pipeline, and CLI tool help/output.

- **Important symbols/configuration**
  - PO header defines localization behavior and provenance:
    - `Project-Id-Version: gtk master`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `Language: da`
    - `POT-Creation-Date` / `PO-Revision-Date` indicate sync recency.
  - Uses `msgctxt` heavily (e.g., `keyboard label`, `accessibility`, `printer option`) to disambiguate identical source words by UI context.
  - Uses plural entries (`msgid_plural`, `msgstr[0/1]`) and positional format placeholders (e.g., `%2$d`, `%1$s`), which are correctness-critical.
  - Translator comments encode terminology policy (e.g., preferred Danish terms, when to keep URI/URL literals, punctuation conventions).
  - Contains obsolete history entries prefixed `#~` for removed/upstream-changed strings.

- **Dependencies**
  - Standard gettext toolchain and PO semantics (`msgfmt`, extraction/merge workflow).
  - Tight coupling to upstream source references (`#:` lines) from many GTK subsystems and tools.
  - Runtime depends on locale loading in GTK/GLib i18n path.

- **Integration role**
  - Acts as the Danish presentation layer for a large cross-platform surface: Wayland/X11/Win32/macOS backends, file chooser, printing dialogs/backends (CUPS/CPDB/file), inspector, media controls, and developer tools.
  - Ensures end-user and developer-facing diagnostics are localized consistently across GUI and CLI.

- **Risks**
  - Format-string risk: any mismatch in `%` specifiers, ordering, or plural indexing can cause runtime formatting errors.
  - Context drift risk: same English token appears in many contexts; wrong `msgctxt` interpretation can produce misleading UI text.
  - Terminology consistency risk in a very large catalog with many contributors and long maintenance history.
  - Potential stale/legacy residue: obsolete (`#~`) entries and translator uncertainty comments signal areas to re-validate during updates.

- **Study notes**
  - Audit high-risk entries first: `c-format`, pluralized strings, and positional placeholders.
  - Verify context-sensitive domains: accessibility roles/actions, keyboard labels, print option taxonomy, and backend error paths.
  - Use glossary comments at file top as canonical translation policy when reviewing new merges.
  - Keep protocol/identifier literals intact where indicated (e.g., URI/URL, option tokens, file format names).

