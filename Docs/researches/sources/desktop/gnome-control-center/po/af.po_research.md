# Research: sources/desktop/gnome-control-center/po/af.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/af.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/af.po/chunk-742738fee139-00001-of-00002_research.md` |
| 2 | 262144-321171 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/af.po/chunk-742738fee139-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-742738fee139-00001-of-00002`

## `sources/desktop/gnome-control-center/po/af.po` (chunk 1/2, bytes 0–262144)

- **Purpose**
  - Afrikaans (`Language: af`) gettext catalog for GNOME Control Center UI.
  - Maps English `msgid` strings from many panels (background, network, power, users, etc.) to `msgstr` translations.

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=(n != 1);`, charset UTF-8.
  - Context-sensitive entries use `msgctxt` (e.g., background style, printer states, Wi‑Fi contexts).
  - Runtime-format entries marked `#, c-format` and plural entries use `msgid_plural` + `msgstr[0/1]`.
  - GTK mnemonic markers (`_`) are embedded in translated strings for shortcuts.
  - `#, fuzzy` flags indicate uncertain/stale translations needing review.
  - `#~` obsolete entries preserve removed historical strings.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, merge/update flow from POT).
  - GNOME Control Center source references (`panels/...`, `shell/...`) shown by `#:` comments.
  - UI frameworks consuming these strings (GTK UI files, C code paths).

- **Integration role**
  - Loaded when locale is Afrikaans, providing panel labels, dialogs, errors, policy prompts, and search keywords.
  - Affects usability, discoverability, and correctness of Settings UI behavior (especially mnemonics and security/network prompts).

- **Risks observed in this chunk**
  - Header dates suggest translation may lag template updates (`POT-Creation-Date` newer than `PO-Revision-Date`).
  - Presence of multiple `fuzzy` entries can ship unclear/incorrect wording.
  - Placeholder-sensitive strings (`%s`, `%d`, HTML anchors) are high-risk if altered incorrectly.
  - Mnemonic collisions are possible due to `_` accelerators across related dialogs.
  - Security/network text accuracy matters; mistranslation could mislead user decisions.

- **Study notes**
  - Validate with `msgfmt --check --check-format af.po`.
  - Review all `fuzzy` and empty `msgstr` entries, excluding intentional icon-name non-translations.
  - Audit `msgctxt` variants and pluralized strings for semantic correctness.
  - Compare mnemonic uniqueness within each panel dialog to avoid shortcut conflicts.
  - Chunk is partial (1/2), so final quality conclusions require reviewing the remaining file.

### Chunk 2: `chunk-742738fee139-00002-of-00002`

## `sources/desktop/gnome-control-center/po/af.po` (chunk `00002/00002`)

### Purpose
This chunk is a **localization catalog segment** for Afrikaans (`af`) in GNOME Control Center, largely containing **obsolete historical translations** (`#~`) and some previously fuzzy items.

### Important symbols / configuration
- `msgid` / `msgstr`: source string to Afrikaans translation mapping.
- `#~`: obsolete entry retained for translator history; typically not used in compiled `.mo`.
- `#, fuzzy`: translation marked uncertain/outdated.
- `msgctxt`: disambiguation context (example: contrast labels).
- `msgid_plural` + `msgstr[0..]`: plural handling.
- Format placeholders: `%s`, `%d`, `%u` must stay aligned with source.
- UI markup embedded in strings: `<b>`, `<i>`, `<span ...>`.
- Mnemonic markers: `_` in labels (keyboard accelerators).

### Dependencies
- GNU gettext toolchain semantics (`msgmerge`, `msgfmt`, fuzzy/obsolete behavior).
- GNOME Control Center modules that originally emitted these strings (appearance, keyboard, mouse, display, proxy, accessibility, themes, shortcuts, etc.).
- Runtime formatting/markup consumers in GTK/GNOME UI code.

### Integration role
- Acts as translator memory for legacy and renamed UI text across many capplets/preferences panels.
- Helps future merge/conflict resolution when similar strings reappear.
- Demonstrates broad coupling between one PO file and many control-center subcomponents.

### Risks
- High obsolete density can hide what is actually active in current UI.
- Fuzzy entries can propagate incorrect terms if reactivated without review.
- Placeholder or markup mismatch can cause runtime formatting/label issues if reused.
- Mnemonic underscore collisions may create conflicting shortcuts.
- Legacy GNOME2-era wording may be semantically outdated for modern panels.

### Study notes
- Treat this chunk as **historical/low-runtime-impact** unless corresponding non-`#~` entries exist elsewhere in file.
- If cleaning: separate active vs obsolete (`msgattrib --no-obsolete`, fuzzy audits).
- If reviving strings: validate `%` placeholders, plural forms, markup, and mnemonic uniqueness against current source strings.
