# Research: sources/desktop/gnome-control-center/po/tg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/tg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/tg.po/chunk-5b32018b50f3-00001-of-00002_research.md` |
| 2 | 262144-318032 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/tg.po/chunk-5b32018b50f3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5b32018b50f3-00001-of-00002`

## `sources/desktop/gnome-control-center/po/tg.po` (Chunk 1 of 2)

- **Purpose**: Tajik (`tg`) gettext catalog for `gnome-control-center`, mapping English UI strings (`msgid`) to Tajik (`msgstr`) across many Settings panels.
- **Key structure/symbols**:
  - Header metadata: project/version, bug URL, `POT-Creation-Date`, `PO-Revision-Date`, translator/team, charset, and `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Standard gettext entries: `msgid`/`msgstr`, plus `msgctxt` for disambiguation.
  - Source mapping comments (`#:`) point to exact C/UI files.
  - Quality/status markers: `#, fuzzy` indicates uncertain/outdated translations.
  - Format-sensitive entries: `#, c-format`, plural pairs (`msgid_plural`, `msgstr[0/1]`).
- **Dependencies**:
  - Gettext toolchain (`xgettext`, `msgfmt`, runtime locale loading).
  - GNOME Control Center modules referenced by path (applications, network, privacy, power, users, etc.).
  - UI `.ui` XML and C sources consuming these keys.
- **Integration role**:
  - Central localization layer for Tajik across almost all control-center panels.
  - Heavily tied to upstream source line references; updates are driven by template (`.pot`) changes.
- **Risks observed in this chunk**:
  - Many `fuzzy` and empty `msgstr ""` entries imply incomplete translation coverage.
  - Placeholder/format safety risk in translated `c-format` strings and pluralized messages if placeholders diverge.
  - Mixed punctuation/quote style updates (ASCII vs typographic quotes) can drift if not kept consistent with upstream templates.
  - Chunk ends mid-file (`panels/user-accounts/user-utils.c...`), so integrity/completeness cannot be validated from this chunk alone.
- **Study notes**:
  - Prioritize auditing `fuzzy` + empty translations in user-facing/security-critical paths (network, privacy, auth dialogs).
  - Verify format/plural correctness with `msgfmt --check --statistics`.
  - Compare against chunk 2 before drawing conclusions on file validity or untranslated totals.

### Chunk 2: `chunk-5b32018b50f3-00002-of-00002`

### `sources/desktop/gnome-control-center/po/tg.po` (chunk `262144-318032`)
- **Purpose:** Tajik (`tg`) GNU gettext catalog content for GNOME Control Center UI strings. This chunk spans active translations for user accounts, fingerprint flow, Wacom tablet UI, shell/app metadata, and sound mixer labels, plus a large tail of obsolete entries (`#~`).
- **Important symbols/configuration:** Uses standard PO constructs: `msgid`/`msgstr`, source refs (`#:`), translator context (`msgctxt`), format markers (`c-format`), plural handling (`msgid_plural` + `msgstr[n]`), and quality-state flags (`#, fuzzy`). Several entries are still fuzzy, and a few newer strings appear untranslated (`msgstr ""`), especially in appdata/gschema/shell warning text.
- **Dependencies:** Integrated through gettext tooling (`xgettext/msgmerge/msgfmt`) and GNOME i18n build flow; source references tie to C files and `.ui` XML (e.g., `panels/wacom/*.ui`, `shell/*.c`, `subprojects/gvc/*`). Runtime selection depends on locale environment (e.g., Tajik locale activation).
- **Integration role:** Supplies localized UX text for multiple control-center panels and shell-level metadata/search/help strings. Correctness here directly affects visible UI wording, CLI/help output, and schema/appdata localized descriptions.
- **Risks observed:**  
  - Fuzzy entries may ship stale or partially reviewed translations.  
  - Empty `msgstr` lines can cause fallback to English in Tajik UI.  
  - `c-format` placeholder integrity (`%s`, `%d`, `%u`) must remain exact to avoid runtime formatting issues.  
  - Typographic normalization changes (ASCII quotes/ellipsis vs curly quotes/Unicode ellipsis) can drift across entries and reduce consistency.  
  - Large obsolete block (`#~`) increases maintenance noise and can hide regressions during review.
- **Study notes:** Prioritize de-fuzzying high-visibility strings (login/fingerprint/wacom/shell warnings), fill untranslated appdata/gschema entries, run `msgfmt --check` for format/plural validation, and consider pruning or separately auditing obsolete entries to reduce review overhead.
