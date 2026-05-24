# Research: sources/base-system/sudo/plugins/sudoers/po/id.mo

Source group: `group-008343-be4943de638d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/id.mo`

- **Purpose**: Compiled GNU gettext catalog (`.mo`) for Indonesian (`id`) translations used by sudo/sudoers-related binaries and plugins at runtime.
- **Important symbols/config**:
  - Contains translated runtime strings for auth prompts, policy denials, logging, `visudo`, `sudoreplay`, `cvtsudoers`, TLS/log-server, LDAP, PAM, parser errors, etc.
  - Header metadata embedded in catalog: `Project-Id-Version: sudoers 1.9.18b1`, `PO-Revision-Date: 2025-10-08`, `Plural-Forms: nplurals=1; plural=0;`.
- **Dependencies**:
  - GNU gettext runtime lookup (`msgid` -> localized `msgstr`).
  - Locale selection (`LANG/LC_MESSAGES=id*`) and the sudoers plugin message domains.
- **Integration role**:
  - Final runtime artifact loaded by sudo components; generated from `id.po` (not source-edited directly).
  - Affects user-facing output and operational diagnostics across many sudo subsystems.
- **Risks**:
  - Binary format is not review-friendly; regressions are hard to spot without comparing against `.po`.
  - Placeholder/order issues (e.g., `%s`, `%d`, `%lld`) can cause broken output if mismatched.
  - Stale `.mo` vs `.po` can ship outdated text.
- **Study notes**:
  - Treat as build output; validate by diffing source `.po`, rebuilding with `msgfmt`, then runtime smoke tests in `id` locale.

---

## `sources/base-system/sudo/plugins/sudoers/po/id.po`

- **Purpose**: Source translation catalog for Indonesian localization of sudoers ecosystem messages.
- **Important symbols/config**:
  - Standard gettext structure: `msgid` (English source), `msgstr` (Indonesian translation), source refs (`#: file:line`).
  - Header fields define translation scope/versioning and locale behavior:
    - `Project-Id-Version: sudoers 1.9.18b1`
    - `POT-Creation-Date: 2025-10-05`
    - `PO-Revision-Date: 2025-10-08`
    - `Plural-Forms: nplurals=1; plural=0;`
  - Includes plural entry handling (`msgid_plural` + `msgstr[0]`), many `c-format` entries requiring placeholder integrity.
- **Dependencies**:
  - Upstream POT/template updates from sudo source.
  - Build tooling (`msgfmt`, Poedit) to produce `id.mo`.
  - Tight coupling to source callsites listed in references (e.g., `plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`).
- **Integration role**:
  - Canonical editable localization source for all sudoers-facing Indonesian strings.
  - Drives runtime UX, error clarity, and operator troubleshooting quality.
- **Risks**:
  - **Format-string safety**: mistranslating `%` placeholders can break output.
  - **Semantic drift**: policy/security messages must remain precise.
  - **Observed quality issues in provided content**:
    - `--expand-aliases` help line translated as `--expand-alias` (option text inconsistency).
    - `toke.l:965` translation appears to include an extra line (`terlalu banyak level include`) that belongs to a different msgid.
    - Minor typos/inconsistencies (e.g., “overvlow”, capitalization/style variance).
- **Study notes**:
  - Prioritize QA on `c-format` entries and command-line help blocks.
  - Run `msgfmt --check-format` and compare with POT on every upstream sync.
  - Add review pass focused on high-impact strings: auth prompts, denial reasons, TLS/logging errors, and `visudo` safety prompts.

