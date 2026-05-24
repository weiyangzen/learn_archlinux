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
