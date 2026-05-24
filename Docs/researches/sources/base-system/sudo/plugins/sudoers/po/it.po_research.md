# Research: sources/base-system/sudo/plugins/sudoers/po/it.po

Source group: `group-008344-f9d56fcf55e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/it.mo`

- **Purpose**
  - Compiled Italian gettext catalog for `sudoers` plugin messages (`.mo` binary).
  - Runtime artifact consumed by libc/gettext at execution time for localized prompts, errors, CLI help, and policy/audit/logserver text.

- **Important symbols/configuration**
  - Header metadata embedded in catalog: `Project-Id-Version: sudoers-1.9.18b1`, `Language: it`, `Plural-Forms: nplurals=2; plural=(n != 1);`, translator/team fields.
  - Contains broad message domains: parsing (`syntax error`), auth/PAM, sudoers policy, `visudo`, `cvtsudoers`, `sudoreplay`, TLS/log server, LDAP/SSSD, audit.

- **Dependencies**
  - Generated from `it.po` via gettext toolchain (`msgfmt`).
  - Used by sudo/sudoers binaries linked with gettext/libintl; depends on locale resolution (`LANG/LC_MESSAGES`) and install path conventions.

- **Integration role**
  - Final i18n payload shipped in system package; maps `msgid -> msgstr` at runtime without source `.po` parsing.
  - Must stay synchronized with source POT/template and corresponding sudo version.

- **Risks**
  - Binary is hard to diff/review directly; regressions can hide until runtime.
  - Placeholder mismatch risk (`%s`, `%d`, `%lld`, etc.) can cause formatting/runtime issues.
  - If `.mo` is stale vs `.po`, users see outdated or missing translations.

- **Study notes**
  - For auditing, treat `.mo` as build output; review `.po` as source of truth.
  - Use `msgunfmt`/`msgfmt --check-format` in validation pipelines when investigating localization bugs.

---

## FILE: `sources/base-system/sudo/plugins/sudoers/po/it.po`

- **Purpose**
  - Source Italian translation catalog for `sudoers` package (human-editable gettext PO).
  - Defines localized strings for almost all sudoers subsystems: parser, policy, auth, logging, replay, conversion tools, remote log server.

- **Important symbols/configuration**
  - Header fields indicate version and freshness: `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`, `Project-Id-Version: sudoers-1.9.18b1`.
  - Plural handling configured as `nplurals=2; plural=(n != 1);`.
  - Rich source references (`#: file:line`) map each `msgid` to upstream code locations.
  - Includes many `%` format strings and multiline help blocks; these are structurally sensitive.

- **Dependencies**
  - Upstream POT extraction from sudo source (`xgettext` flow).
  - Maintainer tooling noted in headers (`Loco`, `Poedit` charset metadata).
  - Compiled into `it.mo` via gettext build/install process.

- **Integration role**
  - Canonical translation input for release packaging; drives user-facing Italian UX for sudo policy and diagnostics.
  - Also acts as traceability map for where messages originate in C sources.

- **Risks**
  - At least one apparent untranslated/new string: `RestartMessage log_id path traversal attack` has empty `msgstr`.
  - Minor linguistic/consistency issues (e.g., typos like “specifiare”, “nel scrivere”; terminology variance) can reduce clarity.
  - Format-specifier integrity is critical; any mismatch can break runtime formatting.
  - Very large catalog size increases merge/conflict risk when upstream strings churn.

- **Study notes**
  - Prioritize QA on security-critical and operator-facing messages (auth failures, policy deny, TLS/log transport).
  - Run `msgfmt --check --check-format it.po` and compare against latest POT for fuzzy/missing entries.
  - Track untranslated entries and high-churn areas (`logsrvd/*`, `policy.c`, `logging.c`) for ongoing maintenance.

