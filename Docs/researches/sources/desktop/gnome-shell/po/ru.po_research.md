# Research: sources/desktop/gnome-shell/po/ru.po

Source group: `group-010288-1056c6b35d46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/ru.po`

- **Purpose**: Russian (`ru`) gettext catalog for GNOME Shell and related subprojects (shell JS/C, extensions app, extensions tool, gvc). Maps English `msgid` strings to Russian UI/CLI text.
- **Important symbols/configuration**:
  - Header metadata is current-era: `POT-Creation-Date: 2026-01-14`, `PO-Revision-Date: 2026-01-16`.
  - `Plural-Forms: nplurals=3; ...` (Russian 3-form plural logic).
  - Uses `msgctxt` to disambiguate identical source strings in different UI contexts.
  - Uses format markers like `#, javascript-format`, `#, c-format`, and plural pairs (`msgid`/`msgid_plural` + `msgstr[0..2]`).
  - Includes many source references across `data/`, `js/`, `src/`, and `subprojects/`.
- **Dependencies**:
  - Depends on stable source `msgid` keys from GNOME Shell code and schemas.
  - Runtime/localization pipeline depends on gettext/libintl and correct plural/context handling.
  - Tight coupling to placeholders (`%s`, `%d`, `%H:%M`, etc.) and markup (`<i>...</i>`, XML/desktop strings).
- **Integration role**:
  - User-facing localization layer for desktop shell UX, login/session dialogs, power/network/audio panels, accessibility, screenshot/screencast, extension management, and CLI tooling text.
  - Also localizes metadata and UI under `subprojects/extensions-app` and `subprojects/extensions-tool`.
- **Risks**:
  - Placeholder/format mismatch can break rendering or cause runtime formatting errors.
  - Context-sensitive strings may regress if `msgctxt` changes upstream.
  - Very large file: high chance of stale translations after upstream refactors.
  - Contains obsolete (`#~`) historical entries; if not pruned/managed, can increase maintenance noise.
- **Study notes**:
  - This file looks actively maintained and near-complete.
  - Good candidate for QA passes focused on: plural correctness, technical terminology consistency (extensions/network/security), and long-line UI fit in constrained menus/dialogs.

## `sources/desktop/gnome-shell/po/si.po`

- **Purpose**: Sinhala (`si`) gettext catalog for GNOME Shell, but appears to be an older snapshot (2012-era strings and paths).
- **Important symbols/configuration**:
  - Header dates: `POT-Creation-Date: 2012-02-01`, `PO-Revision-Date: 2012-02-01`.
  - `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Old source reference style (`../js/...`, `../data/...`) and legacy components (`telepathyClient`, older `userMenu`/`viewSelector` flows).
  - Many untranslated entries (`msgstr ""`) across core UI/security/network/auth strings.
- **Dependencies**:
  - Bound to historical `msgid` set from much older GNOME Shell code structure.
  - Depends on gettext plural/context semantics and format placeholder correctness.
- **Integration role**:
  - Intended Sinhala localization for shell UI and dialogs, but likely incomplete and out-of-date relative to modern GNOME Shell.
  - Still documents older feature surfaces (telepathy/chat presence, legacy network/bluetooth flows).
- **Risks**:
  - High untranslated coverage leads to mixed-language UX fallback.
  - Legacy msgids/paths likely diverge from current upstream; low reuse against modern POT.
  - Formatting/placeholder errors are harder to catch when many strings remain untranslated.
- **Study notes**:
  - Treat as archival/partial localization state, not a current production-quality locale file.
  - If modernization is planned: rebase against current POT first, then prioritize auth/security/session/network strings, and enforce placeholder parity checks early.

