# Research: sources/desktop/gtk/po/ro.po

Source group: `group-010694-6c0f7a220456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/gtk/po/ro.po`

- **Purpose**
  - Romanian (`ro`) gettext catalog for GTK/GDK/GSK and GTK tools/inspector/print UI strings.
  - Localizes runtime errors, dialogs, accessibility labels, keyboard labels, print options, developer tool CLI messages, and inspector UI.

- **Important symbols/configuration**
  - Header metadata is active and current: `POT-Creation-Date: 2026-05-20`, `PO-Revision-Date: 2026-05-21`, `Language: ro`, `charset=UTF-8`.
  - Romanian plural logic is explicitly configured: `nplurals=3` with custom `plural=...` rule.
  - Uses gettext features heavily: `msgctxt`, `msgid_plural/msgstr[0..2]`, `#, c-format`, translator comments.
  - Contains format-sensitive entries (`%s`, `%d`, `%u`, `%p`, `%lx`, reordered `%1$s/%2$s`) and key UI tokens (e.g., OpenGL/Vulkan, CICP, URI/URL, protocol strings).

- **Dependencies**
  - Consumed by GTK’s i18n pipeline (gettext tooling, PO compilation to MO/GResource at build/package time).
  - String keys map to many modules: `gdk/*`, `gtk/*`, `gtk/print/*`, `gtk/inspector/*`, `tools/*`; correctness depends on source `msgid` stability.
  - Runtime correctness depends on locale/font/rendering support for Unicode punctuation and diacritics.

- **Integration role**
  - Provides end-user Romanian UX across core widgets, file dialogs, printing workflows, accessibility semantics, and diagnostics.
  - Also localizes developer-facing GTK utilities (`gtk4-builder-tool`, `gtk4-image-tool`, `gtk4-path-tool`, `gtk4-rendernode-tool`, `updateiconcache`), so it affects both app users and system/tooling users.

- **Risks / quality concerns**
  - High placeholder-risk surface due to many `c-format` entries; any mismatch can cause runtime formatting issues.
  - Terminology consistency risk across very broad domains (graphics APIs, accessibility, printing, filesystem/network).
  - Excerpt shows potential semantic issues worth QA review:
    - `msgid "A file cannot be called “..”"` translated as `„Un fișier poate fi numit „..””` (appears to invert meaning).
    - Several Japanese envelope names (`kaku3`..`kaku8`) appear translated identically as `plic kaku2`.
  - Mixed localized/non-localized key labels (e.g., some keyboard symbols left literal) may be intentional but should be style-checked.

- **Study notes**
  - Prioritize automated checks: `msgfmt --check --check-format` and plural/context validation.
  - Do targeted linguistic QA on:
    - destructive/error dialogs,
    - accessibility role/action labels,
    - printing option/value pairs,
    - protocol/URI/tool CLI help text.
  - For future edits, preserve placeholders, quoting style, and context boundaries (`msgctxt`) exactly.

