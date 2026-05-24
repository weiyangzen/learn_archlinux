# Research: sources/base-system/sudo/plugins/sudoers/po/pt.mo

Source group: `group-008350-049b472e9626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/pt.mo`

- **Purpose**: Compiled GNU gettext catalog (`.mo`) for Portuguese (`pt`) translations used by `sudoers` components at runtime.
- **Important symbols/configuration**:
  - Embedded catalog metadata matches the PO source (`Project-Id-Version: sudoers-1.9.18b1`, `Language: pt`, `Plural-Forms: nplurals=2; plural=(n > 1);`).
  - Contains many formatted runtime strings with placeholders (`%s`, `%d`, `%u`, `%p`, `%lld`, etc.) and pluralized entries.
- **Dependencies**:
  - Generated from `pt.po` via gettext tooling (`msgfmt`/Poedit workflow).
  - Consumed by sudo/sudoers binaries via locale resolution (`libintl`/gettext runtime).
- **Integration role**:
  - Supplies localized messages for policy, auth, logging, `visudo`, `sudoreplay`, `cvtsudoers`, and log server tools (`logsrvd`, `sendlog`).
- **Risks**:
  - Binary format is hard to diff/review directly.
  - Drift risk if `.po` is updated but `.mo` is not rebuilt.
  - Placeholder mismatches can break output or cause runtime formatting issues.
- **Study notes**:
  - Treat as build artifact; primary review should happen in `pt.po`.
  - Validate with format checks before compile (`msgfmt --check-format`).

## FILE: `sources/base-system/sudo/plugins/sudoers/po/pt.po`

- **Purpose**: Source translation file for Portuguese (Portugal) sudoers messages; authoritative editable localization content.
- **Important symbols/configuration**:
  - Header metadata includes revision and translator info (`PO-Revision-Date: 2025-10-09`, translator Pedro Albuquerque).
  - Plural rule is explicit: `nplurals=2; plural=(n > 1);`.
  - Extensive `msgid`/`msgstr` coverage across parser, policy, auth, logging, I/O log server, replay, and CLI help text.
  - `#, c-format` entries require strict placeholder preservation.
- **Dependencies**:
  - Tracks upstream POT extracted from sudoers source tree (`gram.y`, `plugins/sudoers/*.c`, `logsrvd/*.c`, etc.).
  - Built into `pt.mo` for runtime use.
- **Integration role**:
  - Central localization source for Portuguese UX across sudo privilege checks, failure reasons, security warnings, and admin tooling.
- **Risks**:
  - Some entries appear potentially inconsistent or mistranslated (example patterns: swapped message labels, missing negation, typo-level issues like `sudores`/`shel`/`sme`).
  - Security/error strings are high-impact; translation ambiguity can mislead operators.
  - Large file size increases chance of stale or inconsistent terminology.
- **Study notes**:
  - Prioritize QA on security/auth/logging strings and all `c-format` entries.
  - Run gettext validation and linguistic linting before release.
  - Keep terminology consistent for key concepts (`sudoers`, `I/O log`, auth failures, policy denials).

