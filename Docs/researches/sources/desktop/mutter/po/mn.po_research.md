# Research: sources/desktop/mutter/po/mn.po

Source group: `group-011603-d926c3d6569f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/mn.po`

### Purpose
Mongolian (`mn`) GNU gettext catalog for Metacity-era window-manager strings (now carried in Mutter source tree).  
It localizes runtime UI text, CLI/help text, schema descriptions, warnings/errors, and theme/session parser diagnostics.

### Important symbols / configuration
- PO metadata header:
  - `Project-Id-Version: metacity.HEAD`
  - `POT-Creation-Date: 2005-09-19`
  - `PO-Revision-Date: 2004-01-03`
  - `Language: mn`, `charset=UTF-8`
- Standard gettext units: `msgid` (source string) → `msgstr` (Mongolian translation).
- Quality markers present:
  - `#, fuzzy` on many entries (translation likely outdated/uncertain).
  - Several empty `msgstr ""` entries (untranslated).
- Extensive `%s/%d/%g` formatted messages and XML/token literals (`<...>`, `&lt;...&gt;`) that must remain structurally correct.

### Dependencies
- Depends on gettext i18n toolchain (`po` → compiled `mo`).
- Source references (`#: ../src/...`) tie strings to many subsystems: keybindings, theme parser, session handling, screen/display setup, menu/frame UI, schema docs.
- Depends on locale selection at runtime (`mn`) for activation.

### Integration role
Acts as the Mongolian localization layer across:
- User-facing window/menu/dialog actions.
- Command/help and diagnostics in CLI/tools.
- Configuration/schema documentation text.
- Developer/advanced diagnostics (theme parsing, X/ICCCM/EWMH-related warnings).

### Risks
- **Staleness:** very old metadata suggests drift from current code/messages.
- **Coverage gaps:** untranslated entries remain.
- **Fuzzy entries:** uncertain translations can ship if not reviewed.
- **Terminology inconsistency:** mixed transliteration/wording and some apparent cross-language artifacts.
- **Format-string safety risk:** any `%` placeholder mismatch can break or misrender runtime messages.
- **Semantic risk in technical docs:** long schema/keybinding paragraphs may be inaccurate vs current behavior.

### Study notes
- Prioritize QA on:
  - `#, fuzzy` entries.
  - Empty `msgstr`.
  - All format-heavy strings (`%s/%d/%g`) and XML-like literals.
- This file appears inherited from Metacity; confirm whether Mutter still consumes all referenced domains/strings before heavy translation cleanup.
- Good validation pass: gettext syntax + format checks, then targeted in-app smoke test for key menus, keybinding docs, and theme/session error paths.

