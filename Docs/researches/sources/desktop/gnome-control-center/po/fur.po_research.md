# Research: sources/desktop/gnome-control-center/po/fur.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gnome-control-center/po/fur.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fur.po/chunk-0a8e92022cb0-00001-of-00002_research.md` |
| 2 | 262144-418041 | `Docs/researches/chunks/sources/desktop/gnome-control-center/po/fur.po/chunk-0a8e92022cb0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0a8e92022cb0-00001-of-00002`

## `sources/desktop/gnome-control-center/po/fur.po` (chunk `0a8e92022cb0-00001-of-00002`)

**Purpose**
- Friulian (`fur`) gettext catalog for GNOME Control Center UI text.
- Maps English source strings (`msgid`) to Friulian translations (`msgstr`) across many panels (Applications, Network, Privacy, Power, Printers, Users, etc.).

**Important symbols / configuration**
- PO header metadata defines translation behavior and provenance:
  - `Language: fur`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-07-05`
  - `PO-Revision-Date: 2025-07-06`
- Uses standard gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - context keys via `msgctxt` (disambiguation)
  - format-marked entries (`#, c-format`) requiring placeholder parity.
- Source references (`#:`) point to originating UI/code files (`.blp`, `.ui`, `.c`, `.desktop.in`), enabling traceability.

**Dependencies**
- Depends on gettext/i18n tooling in the GNOME build pipeline (PO -> MO compilation).
- Coupled to upstream source message catalogs generated from GNOME Control Center code and UI templates.
- Runtime dependency is GNOME locale loading for `fur` to render translated strings.

**Integration role**
- Acts as the language layer for GNOME Settings in Friulian.
- Covers both visible UI labels and operational/system messages (errors, auth prompts, security states), so accuracy impacts usability and safety comprehension.

**Risks / issues visible in this chunk**
- Placeholder-sensitive strings (`%s`, `%d`, `%u`, `%1$s`) can break UI/runtime messaging if mismatched.
- This chunk contains at least one suspicious control character artifact (`...tastierestandard`) suggesting encoding/content QA needed.
- The chunk ends mid-string (`"Login;Name;Fingerprint;Avatar;Logo;Face;Password;Parenta`), so review requires chunk 2 for completeness.
- Terminology consistency risk across long catalogs (same concept translated differently in different panels).

**Study notes**
- For validation, prioritize:
  - `msgfmt --check` (format/plural checks),
  - grep for malformed characters,
  - consistency checks for recurring technical terms (security, network, power, login/auth).
- Focus high-impact areas first: authentication, privacy/security warnings, and destructive-action confirmations.

### Chunk 2: `chunk-0a8e92022cb0-00002-of-00002`

## Chunk Notes: `sources/desktop/gnome-control-center/po/fur.po` (bytes `262144-418041`)

**Purpose**
- This chunk is a Friulian (`fur`) gettext catalog segment for GNOME Control Center (`gnome-control-center`), mapping English UI/source strings (`msgid`) to localized strings (`msgstr`).
- It covers runtime UI text, accessibility labels, error messages, panel metadata, and CLI/help text.

**Important Symbols / i18n Constructs**
- Uses standard gettext keys: `msgid`, `msgstr`, plus source references (`#:`) to `.c`, `.blp`, `.desktop.in`, `.xml`, `.gschema.xml`.
- Context-sensitive translations via `msgctxt` (e.g., password hints, cursor size labels, weekday abbreviations).
- Pluralization via `msgid_plural` + `msgstr[0]` / `msgstr[1]`.
- Format-sensitive entries marked `#, c-format` with placeholders (`%s`, `%d`, `%u`, `%ld`) that must stay structurally compatible.
- Translator directives appear in comments (notably “do not translate semicolons” for search keyword lists ending with `;`).

**Functional Coverage in This Chunk**
- `users` panel strings: account management, password-strength hints/errors, username validation.
- `universal-access` panel strings: seeing/hearing/typing/mouse/zoom options and accessibility descriptors.
- `wacom` panel strings: tablet/stylus mappings, calibration, button actions.
- `wellbeing` panel strings: screen-time stats, break reminders, chart accessibility text.
- `wwan` panel strings: SIM/PIN/PUK flows, modem/network modes, APN, telecom errors.
- `shell`/app metadata strings: app description, options, menu/help labels, schema descriptions.
- `subprojects/gvc` strings: sound input/output count and “System Sounds.”
- Large obsolete block (`#~`) containing removed/legacy translations retained for history/merge context.

**Dependencies**
- Depends on gettext tooling and GNOME build/i18n pipeline consuming `.po` catalogs.
- Semantics depend on upstream source keys in C/Blueprint/XML/schema files; key changes upstream invalidate translations until merged.
- Runtime formatting correctness depends on exact placeholder compatibility with source.

**Integration Role**
- This file is a locale payload: it does not implement behavior, but it directly controls end-user language in GNOME Settings for Friulian.
- It integrates across many panels, so one catalog update can affect broad UI surface area.

**Risks / Review Hotspots**
- Placeholder mismatch risk in `c-format` entries (crash, broken text, or runtime warnings).
- Search keyword list integrity risk (`;` separators and terminal semicolon are required by comments).
- Context collision risk when identical English strings appear in different UI contexts.
- Obsolete (`#~`) entries can create maintenance noise; accidental resurrection or confusion during merges is possible.
- Accessibility text (chart descriptions, alerts, screen-reader labels) should be checked for clarity because it affects assistive UX quality.

**Study Notes**
- For audits, prioritize `c-format`, plural forms, and `msgctxt` entries first.
- When reconciling with source updates, track panel-wise (`users`, `ua`, `wacom`, `wellbeing`, `wwan`, `shell`) to reduce regression scope.
- Treat obsolete entries as reference only unless intentionally reactivated by source key reintroduction.
