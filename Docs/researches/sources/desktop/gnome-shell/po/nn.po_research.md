# Research: sources/desktop/gnome-shell/po/nn.po

Source group: `group-010282-3c4e37476dbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/nl.po`

- **Purpose**: Dutch (`nl`) gettext catalog for GNOME Shell and bundled subprojects (Shell UI, GDM flows, Extensions app/tool, GVC audio strings, schema descriptions, desktop files).
- **Important symbols/configuration**:
  - PO header metadata: `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language: nl`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Damned Lies metadata (`X-DL-*`) and `X-DamnedLies-Scope: partial`.
  - Heavy use of `msgctxt` (e.g., `search-result`, `window-menu`, `title`, `button`) to disambiguate identical English strings.
  - Plural blocks with `msgid_plural` + `msgstr[0/1]`.
  - Format-sensitive entries: `javascript-format`, `c-format`, `no-c-format` with `%s/%d/%H/%M/%p/%OB`.
  - Obsolete history retained as `#~` entries.
- **Dependencies**:
  - gettext toolchain/runtime loading of compiled catalogs.
  - GNOME Shell JS/C sources and schemas referenced in `#:` comments (`js/ui/*`, `js/misc/*`, `src/*`, `data/*.xml`, `data/*.gschema.xml.in`, `subprojects/extensions-*`, `subprojects/gvc`).
- **Integration role**:
  - Provides end-user Dutch UI text for core shell surfaces: login/session, notifications, quick settings, network/bluetooth, power, screenshots/screencasts, accessibility, extension management, and CLI help for `extensions-tool`.
- **Risks**:
  - Placeholder or format drift (`%s`, `%d`, date/time specifiers) can cause runtime formatting issues.
  - Context-sensitive strings may regress if translated inconsistently across `msgctxt` variants.
  - Search keyword lines (semicolon-separated) can hurt discoverability if separators/terms are malformed.
  - Large catalog breadth increases chance of terminology inconsistency (e.g., “dash”, “quick settings”, auth/security wording).
- **Study notes**:
  - Prioritize validation of format-flagged entries and plural pairs.
  - Audit consistency for high-frequency UX terms (notifications, lock/logout, app pinning, extensions).
  - Treat `#~` entries as historical context only; active coverage is in non-obsolete blocks.

## `sources/desktop/gnome-shell/po/nn.po`

- **Purpose**: Norwegian Nynorsk (`nn`) gettext catalog for the same GNOME Shell and subproject string domains.
- **Important symbols/configuration**:
  - Header metadata includes `Language: nn`, `Plural-Forms: nplurals=2; plural=(n != 1);`, recent translator update in 2026.
  - Uses `msgctxt`, plural forms, and format flags similarly to `nl.po`.
  - Includes localized date/time layouts (`%OB`, `%-d`, `kl.` forms) and semicolon keyword lists for search actions.
  - Contains obsolete `#~` legacy translations.
- **Dependencies**:
  - gettext compilation/runtime plus GNOME Shell source references across JS/C, schemas, desktop entries, and extensions tooling.
- **Integration role**:
  - Supplies Nynorsk UI and CLI localization for shell UX, authentication/session flows, system actions, extension lifecycle, and settings-related strings.
- **Risks**:
  - Same formatting/placeholder risk class as Dutch file; especially critical in countdown and auth/error strings.
  - Terminology/style consistency risks across very broad domains (desktop UX + CLI + developer-facing schema docs).
  - Keyword-list translation quality directly affects command/search matching behavior.
- **Study notes**:
  - Verify all `*-format` entries and plural sections first.
  - Review critical-path security/session text for precision (remote login conflicts, auth prompts, force-stop warnings).
  - Keep consistency checks between shell UI and extensions subproject wording (same concepts appear in multiple modules).

