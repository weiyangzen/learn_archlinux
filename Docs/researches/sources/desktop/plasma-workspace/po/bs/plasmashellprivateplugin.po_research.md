# Research: sources/desktop/plasma-workspace/po/bs/plasmashellprivateplugin.po

Source group: `group-012723-c966a5c1bc09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/bs/plasmashellprivateplugin.po`

- **Purpose:** Bosnian (`bs`) gettext catalog for Plasma Workspace “plasmashellprivateplugin” UI strings (calendar, battery labels, widget explorer, session/lock settings, timezone selector, etc.).
- **Important symbols/configuration:**
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator metadata.
  - `Plural-Forms: nplurals=3; ...` defines Bosnian plural logic used by entries like `"%1 event" / "%1 events"`.
  - Uses `msgctxt` heavily to disambiguate UI contexts (tooltips, category names, placeholders, button semantics).
  - Contains `#, fuzzy` markers and many empty `msgstr` values (untranslated).
  - Contains obsolete legacy entries prefixed with `#~`.
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format` markers), and source callsites referenced in comments (e.g., `calendar/qml/*.qml`, `shellprivate/widgetexplorer.cpp`, `sessionsprivate/*.kcfg`).
- **Integration role:** Provides runtime/localized text for Bosnian Plasma shell private plugin surfaces; missing translations likely fall back to source language (typically English).
- **Risks:**
  - **Staleness:** `PO-Revision-Date` is 2014 while template date is 2026; likely significant coverage gaps.
  - **UX inconsistency:** Mixed translated/untranslated UI strings (some categories translated, many empty).
  - **Quality drift:** `fuzzy` entries and terminology variance (“widget” phrasing) can produce inconsistent UI language.
- **Study notes:** Prioritize reviewing untranslated high-visibility strings (calendar navigation, install/download widget flows, timezone controls) and resolving `fuzzy` entries before broader terminology harmonization.

### FILE: `sources/desktop/plasma-workspace/po/bs/soliduiserver.po`

- **Purpose:** Bosnian gettext catalog for `soliduiserver` user-facing device-access prompt text.
- **Important symbols/configuration:**
  - Header includes Bosnian plural rule (`nplurals=3`), though active content appears singular in this snapshot.
  - One active translated message at `soliduiserver.cpp:63` for password-required device access.
  - Several obsolete (`#~`) historical strings for device-action prompts.
- **Dependencies:** KDE i18n/gettext and `soliduiserver.cpp` message extraction.
- **Integration role:** Localizes Solid UI server authentication/device prompt messaging for Bosnian users.
- **Risks:**
  - **Very low coverage in current file snapshot:** only one active string suggests either minimal component surface or lagging translation sync.
  - **Aging translation metadata:** revision date 2012 vs POT date 2025 indicates likely maintenance lag.
- **Study notes:** Verify whether obsolete strings were removed upstream intentionally; if component expanded, this locale may need a fresh merge/update cycle to avoid English fallback in newer prompts.

