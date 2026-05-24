# Research: sources/desktop/flatpak/po/gl.po

Source group: `group-009683-e0dec3b4a842`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/gl.po`

- **Purpose:** Galician (`gl`) gettext catalog for Flatpak. It localizes CLI help text, runtime/install/update errors, transaction prompts, repository/authentication messages, portal prompts, and system helper policy strings.
- **Important symbols/configuration:**
  - Header metadata: `Project-Id-Version`, `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2019-12-28`, `Language: gl`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - `#: path:line` source references map each message to C sources and policy templates.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `msgid`/`msgstr` pairs include many `c-format` strings and placeholders (`%s`, `%d`, `%u`), plus argument tokens (`ARCH`, `REF`, `KEY=VALUE`).
  - `#~` obsolete entries preserve removed historical strings.
- **Dependencies:** GNU gettext tooling (`msgfmt`, `msgmerge`, PO editors), Flatpak source message extraction from `app/`, `common/`, `portal/`, `system-helper/`, and policy `.in` templates.
- **Integration role:** This file is consumed at build/install time into translation catalogs; at runtime Flatpak uses it to render localized UX for command output, prompts, warnings/errors, and privileged auth/policy dialogs.
- **Risks:**
  - Translation staleness is likely: POT is 2026 while PO revision is 2019.
  - Many `fuzzy`/empty strings imply partial localization and possible English fallback.
  - Placeholder/token mismatch risk in `c-format` entries can break formatting or produce confusing output.
  - Security/policy prompt mistranslation could mislead users during install/update/auth decisions.
- **Study notes:**
  - Prioritize reviewing `fuzzy` and empty `msgstr` entries.
  - Validate format safety with `msgfmt --check --check-format`.
  - Re-sync with template via `msgmerge` and re-review high-impact strings (auth, policy, install/update, error flows).
  - Spot-check consistency of terminology (`runtime`, `branch`, `commit`, `remote`, `collection ID`) across commands.

