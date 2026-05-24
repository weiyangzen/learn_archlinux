# Research: sources/desktop/gnome-control-center/po/gl.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/gl.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/gl.po/chunk-c6ca68a12c46-00001-of-00002_research.md` |
| 2 | 262144-352800 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/gl.po/chunk-c6ca68a12c46-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c6ca68a12c46-00001-of-00002`

## `sources/desktop/gnome-control-center/po/gl.po` (Chunk `chunk-c6ca68a12c46-00001-of-00002`)

### Purpose
Galician (`gl`) gettext catalog for GNOME Control Center UI.  
This chunk contains header metadata plus a large set of `msgid`/`msgstr` entries spanning many panels (Apps, Network, Display, Privacy, Power, Printers, Users, etc.).

### Important symbols / configuration
- Catalog header:
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-21`
- Localization mechanics used heavily:
  - `msgctxt` for disambiguation
  - `msgid_plural` + `msgstr[0]/[1]`
  - `#, c-format` entries with `%s`, `%d`, `%u`, `%1$s` formatting
  - Mnemonic markers with `_` (e.g., `_Cancel`)
  - Inline markup (`<b>`, `<a href=...>`) in translatable strings
- Source references (`#:`) map strings to concrete UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt/msgmerge`) and GNOME l10n workflow.
- Upstream GNOME Control Center source string stability (IDs from panels and dialogs).
- Runtime GTK/libadwaita UI expects correct mnemonics, placeholders, and markup in translations.

### Integration role
This file is the Galician language layer for Settings.  
At build/runtime, compiled MO output is used to render localized labels, dialogs, errors, accessibility descriptions, search keywords, and action buttons across nearly all control-center modules.

### Risks noted in this chunk
- **Format/placeholder risk:** many `c-format` strings; any mismatch can break rendering or cause runtime warnings.
- **Plural correctness risk:** some entries look suspicious (example: `%u type`/`%u types` mapped to `%u tipos` in both forms).
- **Translation quality drift:** visible typo-like strings in this chunk (e.g., `Horizontalp`, `PassadoU`, `Nobre de rede`) suggest QA needed.
- **Mnemonic collisions/usability:** dense `_` accelerator usage can conflict in dialogs.
- **Markup integrity:** translated strings containing HTML-like tags must preserve tag structure.

### Study notes
- Validate with `msgfmt --check --check-format` and run l10n QA scripts.
- Prioritize review of:
  - pluralized entries
  - `c-format` entries
  - strings with markup and mnemonics
  - `.desktop` keyword lists (search discoverability impact)
- This is only chunk 1/2; final assessment should include the remainder of `gl.po`.

### Chunk 2: `chunk-c6ca68a12c46-00002-of-00002`

## `sources/desktop/gnome-control-center/po/gl.po` (chunk `c6ca68a12c46-00002-of-00002`)

**Purpose**
- Galician (`gl`) localization catalog for GNOME Control Center UI.
- This chunk covers strings for multiple panels: `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, shell metadata/CLI, and some `gvc` audio strings.
- Includes active entries plus many obsolete (`#~`) historical translations.

**Important symbols / configuration**
- `msgid` / `msgstr`: source string to localized string mapping.
- `msgctxt`: disambiguation for identical source text in different contexts (for example password mode, shortcut dialogs, network mode).
- `msgid_plural` + `msgstr[0|1]`: plural forms for count-sensitive text.
- `#, c-format`: format-string contract; placeholders like `%s`, `%u`, `%d`, `%ld` must stay compatible.
- Source references (`#:`) map each string back to `.blp`, `.c`, `.desktop.in`, `.gschema.xml`, etc.
- Translator comments enforce search-keyword formatting (semicolon-separated list ending with `;`).

**Dependencies**
- GNU gettext toolchain (`xgettext/msgfmt`) and runtime locale loading.
- GNOME Control Center code/UI files referenced by `#:` comments.
- GLib/GNOME i18n behavior for plural rules, contexts, and accelerator markers.

**Integration role**
- Drives visible text in Settings panels and app metadata.
- Affects accessibility labels, auth/security prompts, SIM/WWAN workflows, and desktop search discoverability.
- Obsolete entries provide translation history but should not be used at runtime.

**Risks observed in this chunk**
- Potential placeholder/grammar defects if edited carelessly (`c-format`, plural indexing).
- Keyboard accelerator conflicts due to `_` markers in translated labels.
- Search-term quality risk if semicolon rules are broken.
- Possible translation QA issues visible in chunk (typos/inconsistencies), which can degrade UX and trust.

**Study notes**
- High-sensitivity areas to review first: authentication/password errors, SIM unlock/PUK flows, and accessibility options.
- Validate with `msgfmt --check` and accelerator collision checks after any edits.
- Keep context-aware consistency for repeated terms across panels (for example “Screen Time”, “Network Mode”, “Unlock”).
