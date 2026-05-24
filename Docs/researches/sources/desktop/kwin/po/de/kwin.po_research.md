# Research: sources/desktop/kwin/po/de/kwin.po

Source group: `group-010981-68bca0bede85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/de/kwin.po`

**Purpose**  
German localization catalog for KWin. It maps English `msgid` strings (from C++/QML/UI files) to German `msgstr` translations for runtime UI, dialogs, actions, errors, and plugin settings.

**Important symbols/configuration**  
- PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: de`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Format/context markers: `#, kde-format`, `#, kde-kuit-format`, and `msgctxt` for disambiguation.
- Source anchors (`#: path:line`) show exact origin across KWin modules.
- Translation state markers:
  - `#, fuzzy` = needs review.
  - Empty `msgstr ""` = untranslated active entry.
  - `#~` entries = obsolete/removed strings kept for history.

**Dependencies**  
- KDE i18n pipeline (gettext-style PO handling, Lokalize editing, KWin extraction templates).
- KWin runtime localization lookup (string IDs must match source exactly).
- Placeholder compatibility (`%1`, `%2`, etc.) with KWin formatting code.

**Integration role**  
Central language layer for KWin UX: compositor/backend messages, debug console labels, window management actions, effect/plugin configuration UI, Wayland/X11 operational errors, and helper dialogs (killer/dialoghelper). This file effectively mirrors a broad cross-section of product surface area.

**Risks / quality flags seen in this file**  
- At least one active untranslated string: `abm level is larger than the maximum (4): %1` has empty `msgstr`.
- Fuzzy entries indicate unresolved translations (e.g., `Pick Window…`, EIS permission wording, some rule labels).
- Apparent translation inconsistencies/typos:
  - `Extra Button 21` translated as `Zusatztaste 1` (likely dropped “2”).
  - One `Toggle Grid View` entry translated as `Übersicht umschalten` (conflicts with other “Rasteransicht” translations).
- High placeholder density means `%n` mismatches are a recurring regression risk.
- Large legacy tail (`#~`) can make maintenance/review noisy.

**Study notes**  
- Treat this PO as a coverage index for KWin subsystems via `#:` references.
- Prioritize review of `fuzzy`, empty `msgstr`, and inconsistent repeated terms.
- For validation passes, focus on placeholder integrity and context-sensitive terms (`msgctxt`) before stylistic polish.

