# Research: sources/desktop/gnome-control-center/po/da.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/da.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/da.po/chunk-623e5f43e048-00001-of-00002_research.md` |
| 2 | 262144-408618 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/da.po/chunk-623e5f43e048-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-623e5f43e048-00001-of-00002`

## Chunk: `sources/desktop/gnome-control-center/po/da.po` (bytes 0–262144, partial)

### Purpose
Danish gettext catalog for GNOME Control Center UI strings.  
This chunk shows the header metadata, translator glossary/conventions, and a large set of `msgid`/`msgstr` mappings used across many settings panels.

### Important symbols / configuration
- PO header fields define i18n behavior and provenance:
  - `Project-Id-Version`, `POT-Creation-Date: 2026-02-10`, `PO-Revision-Date: 2026-03-07`
  - `Language: da`, `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural`, `msgstr[0]`, `msgstr[1]`
  - contextual disambiguation via `msgctxt`
  - `#, c-format` markers for runtime format substitution
- Translator-maintained terminology conventions at top (e.g., guidance for “display”, “universal access”, key/tast wording), which act as local style policy.

### Dependencies
- Bound to source string keys from many GNOME Control Center modules (`panels/*`, `shell/*`, `.c`, `.blp`, `.ui`, `.desktop.in`, policy files).
- Depends on gettext tooling/msgfmt correctness checks.
- Runtime dependency is the app loading compiled `.mo` output for locale `da`.

### Integration role
- Central localization layer for Danish UI text across settings domains: apps, display, network, privacy/security, power, printers, users, etc.
- Includes search keywords for `.desktop` entries and many actionable UI labels/buttons, so translation quality directly affects discoverability and usability.

### Risks in this chunk
- **Placeholder/format risk:** `c-format` strings (`%s`, `%d`, `%u`, positional `%1$s`) must remain structurally compatible.
- **Mnemonic risk:** underscore accelerators (`_Add`, `_Cancel`, etc.) can collide or be lost, harming keyboard navigation.
- **Markup risk:** embedded markup (`<b>`, `<a href=...>`) must remain valid and semantically aligned.
- **Terminology drift:** very broad panel coverage increases inconsistency risk despite top glossary.
- **Security/UX sensitivity:** mistranslations in privacy, firmware security, networking, and auth dialogs can mislead user decisions.
- **Partial-view caveat:** chunk ends mid-entry, so full-file validation (duplicate keys, later overrides, completion) is not possible from this slice alone.

### Study notes
- This file is high-impact because it mixes common UI microcopy with technical/security messaging.
- Good review strategy: prioritize `c-format` + `msgctxt` entries, then accelerator uniqueness, then panel-specific terminology consistency.
- The top “Konventioner” block is key for maintaining coherent translations over time.

### Chunk 2: `chunk-623e5f43e048-00002-of-00002`

## `sources/desktop/gnome-control-center/po/da.po` (chunk `00002/00002`)

### Purpose
This chunk is the latter half of the Danish (`da`) gettext catalog for GNOME Control Center. It localizes user-facing UI text and runtime messages across multiple panels (Users, Accessibility, Wacom, Wellbeing, WWAN, shell/app metadata, and `gvc` audio strings).

### Important symbols / configuration
- Standard gettext entries: `msgid` (source), `msgstr` (Danish), with `msgctxt` where disambiguation is needed.
- Pluralization is active via `msgid_plural` + `msgstr[0/1]` (e.g., tries left, pixels, outputs/inputs).
- Format-sensitive entries use `#, c-format` placeholders (`%s`, `%d`, `%u`, `%ld`) and must preserve placeholder semantics.
- Accessibility/search metadata strings are included from `.desktop.in` entries, including semicolon-separated search terms that must keep delimiter rules.
- Obsolete/deprecated translations are present as `#~ msgid/...` history; these are not active runtime strings.

### Dependencies
- Bound to source references in GNOME Control Center code/UI definitions:
  - C files (e.g., `cc-wwan-device.c`, `run-passwd.c`, `cc-screen-time-statistics-row.c`)
  - Blueprint UI files (`*.blp`)
  - Desktop/appdata/schema templates (`*.desktop.in`, `*.metainfo.xml`, `*.gschema.xml`)
- Runtime i18n stack depends on gettext/libintl tooling during build/install.

### Integration role
- Supplies Danish localization for:
  - Security/account flows (password quality, auth failures, username validation)
  - Universal Access features (seeing/hearing/typing/zoom controls)
  - Wacom device configuration workflows
  - Wellbeing/screen-time analytics and labels
  - WWAN/mobile network setup, SIM unlock, modem modes, and error mapping
  - Main Settings shell strings, CLI option help text, and shortcuts dialog
- Maintains consistency of translated UX across panel-specific modules and shared shell surfaces.

### Risks
- Placeholder mismatch risk in `c-format` entries can break runtime formatting or produce incorrect output.
- Plural-form correctness is critical for Danish grammar and for logic tied to counts.
- Long/compound search-term lists in desktop files can degrade discoverability if mistranslated or malformed.
- Some translations show potential style/terminology inconsistencies (e.g., capitalization, old wording) because obsolete entries coexist in file history.
- Translator comments indicate uncertainty on select terms; these are potential QA hotspots.

### Study notes
- Focus QA on:
  - `c-format` parity (`msgid` vs `msgstr`) and plural entries.
  - High-impact flows: SIM PIN/PUK unlock, password validation errors, accessibility toggles.
  - Search keywords in `.desktop.in` strings (semicolon integrity and relevance).
- Treat `#~` blocks as archival context only; active behavior comes from non-obsolete entries.
- This chunk suggests broad panel coverage in one PO domain, so terminology consistency checks across panels are valuable.
