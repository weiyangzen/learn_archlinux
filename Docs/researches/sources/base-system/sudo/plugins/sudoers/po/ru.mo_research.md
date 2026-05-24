# Research: sources/base-system/sudo/plugins/sudoers/po/ru.mo

Source group: `group-008353-11a434847e98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/ru.mo`

- **Purpose**: Compiled GNU gettext catalog (`.mo`) for Russian (`Language: ru`) localization of the `sudoers` plugin and related sudo tooling messages.
- **What it contains**: Runtime UI/error/help strings for `sudo`, `visudo`, `cvtsudoers`, and `sudoreplay` paths, including auth/PAM/LDAP/TLS/logging/protocol/syntax diagnostics and CLI option help text.
- **Important symbols/configuration**:
  - Gettext metadata: `Project-Id-Version: sudoers 1.9.18b1`, `PO-Revision-Date: 2025-10-08`, translator/team fields.
  - Plural logic: `Plural-Forms: nplurals=3; ...` (Russian pluralization rule).
  - Format placeholders heavily used: `%s`, `%d`, `%u`, `%lld`, `%zu`, `%p` (must stay placeholder-compatible with source msgids).
- **Dependencies**: Loaded via sudo’s i18n/gettext stack (`LC_MESSAGES` locale resolution). Functionally depends on matching English msgids from sudoers source at build/runtime.
- **Integration role**: Non-code resource in the sudo build/package; it provides localized operator-facing text without changing policy/authorization behavior.
- **Risks**:
  - Placeholder mismatch or translation drift can cause malformed output or runtime formatting issues.
  - Stale catalog vs newer source msgids can reduce coverage (fallback to English/inconsistent UX).
  - Security-critical prompts/warnings rely on translation quality; ambiguity can impact operator response.
  - Binary `.mo` is hard to review directly in diffs; source-of-truth should be `.po`.
- **Study notes**:
  - Treat this as generated/compiled artifact; review/edit corresponding `ru.po` for meaningful changes.
  - Validate with gettext tooling (`msgfmt --check-format`, `msgunfmt`) and runtime locale tests (`LANG=ru_RU.UTF-8 sudo ...`).
  - Pay extra attention to high-impact strings: auth prompts, denial reasons, TLS/log-server failures, and policy warnings.

