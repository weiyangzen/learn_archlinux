# Research: sources/desktop/gnome-control-center/po/fa.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/fa.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fa.po/chunk-e496057f5ab7-00001-of-00002_research.md` |
| 2 | 262144-403655 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fa.po/chunk-e496057f5ab7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e496057f5ab7-00001-of-00002`

### CHUNK: `sources/desktop/gnome-control-center/po/fa.po` (bytes `0-262144` of `00002`)
**Purpose**
- Persian (`fa`) gettext catalog for GNOME Control Center UI.
- Maps English source strings (`msgid`) to localized strings (`msgstr`) across many settings panels (Apps, Display, Network, Privacy, Power, Printers, etc.).

**Important symbols/configuration**
- PO header defines locale behavior and metadata:
  - `Language: fa`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2026-02-10`
  - `PO-Revision-Date: 2026-02-17`
- Uses gettext features heavily:
  - `msgctxt` for disambiguation (same English word, different meaning)
  - `msgid_plural` + indexed `msgstr[0/1]`
  - `#, c-format` entries with positional/typed placeholders (`%s`, `%d`, `%1$s`, etc.)
- Source references (`#:`) point to `.blp`, `.ui`, `.c`, `.desktop.in`, `.xml.in` files, showing exact integration points.
- Desktop keyword entries preserve semicolon-separated search tokens (translator note warns not to localize delimiters).

**Dependencies**
- Runtime: GNOME Control Center i18n domain loading via gettext.
- Build/validation: PO tooling (`msgfmt`/gettext checks), plus GNOME UI/resource build consuming referenced strings.

**Integration role**
- Central localization layer for virtually all visible Settings labels, dialog text, warnings, permission descriptions, and search keywords in Persian.
- Affects both UI rendering and discoverability (search terms in `.desktop` metadata).

**Risks**
- Format-string mismatch risk in `c-format` messages (placeholder count/order/type must match source exactly).
- Mnemonic/accelerator risk with `_` markers (collisions or missing mnemonics can hurt keyboard UX).
- Markup-sensitive strings (`<a href=...>`, `<b>...</b>`, entities like `&amp;`) can break UI if altered incorrectly.
- Plural/number formatting consistency is critical; incorrect plural indexing or specifier changes can produce runtime i18n issues.
- Header anomaly to verify: `Project-Id-Version: amberol` appears inconsistent with GNOME Control Center context (may be harmless metadata drift but worth checking).

**Study notes**
- This chunk is a partial file view; it ends mid-string in the Remote Desktop section.
- For auditing/fixes, prioritize:
  - `msgfmt --check-format` style validation
  - mnemonic conflict review in frequently used panels
  - placeholder/markup parity review on `c-format` and linked-text entries.

### Chunk 2: `chunk-e496057f5ab7-00002-of-00002`

## `sources/desktop/gnome-control-center/po/fa.po` (chunk `e496057f5ab7-00002-of-00002`)

### Purpose
Persian (`fa`) localization catalog for GNOME Control Center UI text.  
This chunk covers many system panels (remote desktop/login, secure shell, users/fingerprint/password, universal access, Wacom, wellbeing, WWAN, shell/app metadata), including current and obsolete translations.

### Important symbols/configuration
- Gettext entry structure:
  - `msgid` / `msgstr`
  - contextual keys via `msgctxt`
  - pluralization via `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - format-sensitive entries marked `#, c-format`
- Source mapping comments (`#: path:line`) tie each string to exact UI code (`.blp`, `.c`, `.desktop.in`, `.gschema.xml`, policy files).
- Translator guidance comments appear for semantics and constraints (for example desktop search-term semicolon rules).
- Obsolete history entries (`#~ ...`) are present at the end; they are retained for reference, not active runtime strings.

### Dependencies
- GNU gettext/i18n pipeline in GNOME build.
- Upstream modules that consume these keys:
  - `panels/*` UI definitions and C handlers
  - desktop metadata (`*.desktop.in`, `metainfo`)
  - schema descriptions (`*.gschema.xml`)
  - policy/auth descriptions (`*.policy.in.in`)

### Integration role
This file is the Persian text layer for GNOME Settings.  
At runtime, translated strings are loaded by gettext and surfaced across panel UIs, help text, prompts, errors, accessibility labels, and policy/auth dialogs.

### Risks
- Format-string integrity risk: placeholders like `%s`, `%u`, `%1$u`, `%Id`, and date/time formats must stay exactly compatible with source.
- Markup risk: strings with XML/HTML-like tags (`<b>%s</b>`) must preserve valid tag structure.
- Search discoverability risk: translated search-term lists must preserve delimiter rules (semicolon-terminated token lists).
- Consistency/quality risk: visible lexical inconsistencies/typos can reduce UX quality and clarity.
- Because this is chunk 2/2, header-level locale metadata (for example plural-form rule definition) is not visible here and cannot be validated from this chunk alone.

### Study notes
- This chunk is dense in security- and auth-adjacent UX copy (remote access, SSH, user/password, SIM/PIN/PUK), which are high-impact for mistranslation.
- It also includes accessibility and wellbeing strings with many state labels; consistency of terminology is important for usability.
- Obsolete block is large; when auditing active UX text, separate active vs `#~` entries to avoid false positives.
