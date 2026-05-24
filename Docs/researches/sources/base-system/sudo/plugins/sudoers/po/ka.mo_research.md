# Research: sources/base-system/sudo/plugins/sudoers/po/ka.mo

Source group: `group-008346-5dfa1be0d714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/ka.mo`

- **Purpose**: Compiled GNU gettext catalog (`.mo`) for Georgian (`ka`) sudoers plugin messages; runtime artifact loaded by `sudo`/`sudoers` for localized output.
- **Important symbols/configuration**:
  - Embedded metadata shows `Project-Id-Version: sudoers 1.9.17rc1`, `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Contains translated runtime strings for auth prompts, parser errors, logging/protocol/TLS/LDAP/I/O-log messages.
- **Dependencies**:
  - GNU gettext/libintl message lookup at runtime.
  - Must stay in sync with source `.po` and upstream msgids from sudoers code.
- **Integration role**:
  - Deployed locale binary under sudoers `po/`; consumed when process locale is Georgian.
  - Complements `ka.po` as build output (typically via `msgfmt`).
- **Risks**:
  - Binary file is not review-friendly; translation diffs are opaque.
  - If `.mo` not regenerated after `.po` edits, runtime strings can drift.
- **Study notes**:
  - Use `msgunfmt`/`msgfmt --check` during audits.
  - Validate critical security/user-facing prompts in Georgian on an actual sudo path.

---

## `sources/base-system/sudo/plugins/sudoers/po/ka.po`

- **Purpose**: Source translation catalog for Georgian sudoers messages.
- **Important symbols/configuration**:
  - Header: `POT-Creation-Date: 2025-06-08`, `PO-Revision-Date: 2025-09-20`, `Language: ka`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Extensive `#: file:line` references map msgids to sudoers subsystems (`gram.y`, `logging.c`, `policy.c`, `logsrvd/*`, `auth/*`, etc.).
  - Includes plural entry (`%u incorrect password attempt/attempts`) and many `c-format` strings.
- **Dependencies**:
  - Upstream sudoers msgids from parser, policy, logging, remote log server, auth backends.
  - gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`).
- **Integration role**:
  - Primary editable localization source; compiled into `ka.mo` for runtime.
  - Affects CLI UX, diagnostics, and security/audit-related operator messages.
- **Risks**:
  - Multiple untranslated entries (`msgstr ""`) are present; fallback to English likely.
  - Format-string safety risk if placeholders/order are altered incorrectly in translations.
  - Coverage drift likely as sudoers evolves rapidly (many logsrvd/TLS strings).
- **Study notes**:
  - Run `msgfmt --check-format` and track translation completeness.
  - Prioritize reviewing auth failure, policy denial, and log/timestamp integrity messages.
  - Compare against upstream POT for newly added/deprecated msgids.

---

## `sources/base-system/sudo/plugins/sudoers/po/ko.mo`

- **Purpose**: Compiled GNU gettext catalog (`.mo`) for Korean (`ko`) sudoers localization.
- **Important symbols/configuration**:
  - Embedded metadata indicates `Project-Id-Version: sudoers 1.9.18b1`, `PO-Revision-Date: 2025-10-13`, `Plural-Forms: nplurals=1; plural=0;`.
  - Contains a very broad message set including sudoers policy, cvtsudoers, visudo, sudoreplay, logsrvd, TLS/auth paths, and newer/deprecation strings.
- **Dependencies**:
  - Runtime gettext/libintl locale resolution.
  - Tight coupling to exact msgid set from specific sudoers version.
- **Integration role**:
  - Runtime language pack for Korean users; loaded based on locale.
  - Build artifact generated from a Korean `.po` source (not provided here).
- **Risks**:
  - Version skew signal: this `.mo` advertises `1.9.18b1`, while Georgian files are `1.9.17rc1`; mixed-version catalogs can cause inconsistent localization coverage across languages.
  - As with all `.mo`, hard to audit directly for correctness/regressions.
- **Study notes**:
  - Confirm corresponding `ko.po` and source POT version in repo to detect drift.
  - Rebuild all locales from the same POT/release to avoid cross-locale inconsistency.
  - Spot-check newly added strings (deprecation/protocol/security messages) in runtime flows.

