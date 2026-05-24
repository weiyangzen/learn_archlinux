# Research: sources/desktop/kwin/po/vi/kwin.po

Source group: `group-011221-4e4870a87d7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/vi/kwin.po`

### Purpose
Vietnamese gettext catalog for KWin (KDE window manager/compositor). It localizes user-facing strings from core compositor code, helpers, plugins, QML, and config UIs.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2023-02-20` (notably older than POT)
  - `Language: vi`
  - `Plural-Forms: nplurals=1; plural=0;` (Vietnamese single plural form)
- Translation units use:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (critical in UI terms like button labels, actions, keywords)
  - Source references (`#: file:line`) linking each string to KWin code paths
- Quality markers:
  - `#, fuzzy` indicates uncertain/stale translations needing review.
  - Many `msgstr ""` entries indicate untranslated new strings.
  - `#~` obsolete entries preserve removed historical strings.

### Dependencies
- GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`).
- KDE localization tooling (e.g., Lokalize, KDE i18n infrastructure).
- Tight coupling to KWin source string extraction across C++, Qt UI `.ui`, and QML files.

### Integration role
- Provides Vietnamese UI text across:
  - Core runtime/error/status messages (Wayland/X11 backend, ICC profiles, output management, session/logout).
  - Debug/diagnostic surfaces (`debug_console`).
  - Window actions/shortcuts/menu labels (`useractions.cpp`, tabbox, virtual desktops).
  - Effect/plugin config and runtime prompts (overview, screencast, screenshot, night light, tiles, mouse effects, etc.).
- Acts as a localization boundary: code uses canonical English `msgid`, runtime renders localized `msgstr` when available.

### Risks
- **Coverage lag**: POT is from 2026 while PO revision is 2023, so untranslated/fuzzy items likely reflect feature drift.
- **Runtime UX inconsistency**: mixed translated/untranslated strings in the same UI.
- **Semantic risk**: technical strings with placeholders (`%1`, `%2`) and context-sensitive terms can break clarity if mistranslated.
- **Keyword behavior risk**: some KRunner keywords intentionally remain English; translating them incorrectly would change command behavior expectations.

### Study notes
- Prioritize reviewing all `fuzzy` and empty `msgstr` entries introduced by newer KWin features (EIS remote control, output management validation, screencast/PipeWire errors, newer overview/grid actions).
- Validate placeholder integrity (`%1` ordering/preservation) and context-specific action labels (`@action`, `@title`, `@info`).
- Keep obsolete `#~` entries as historical reference, but exclude from active QA coverage.


