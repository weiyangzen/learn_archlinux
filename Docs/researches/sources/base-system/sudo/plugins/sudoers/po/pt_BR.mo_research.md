# Research: sources/base-system/sudo/plugins/sudoers/po/pt_BR.mo

Source group: `group-008351-d27acfa38b84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/pt_BR.mo`

**Purpose**
- Compiled GNU gettext catalog (`.mo`) for Brazilian Portuguese (`pt_BR`) used at runtime by the `sudoers` plugin and related sudo components.
- Provides localized user-facing strings for auth prompts, policy denials, logging, parsing errors, LDAP/TLS/logserver flows, `visudo`, `cvtsudoers`, and `sudoreplay`.

**Important symbols/configuration**
- Binary includes gettext header metadata (project/version, language, plural forms):
  - `Project-Id-Version: sudoers 1.9.17rc1`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Contains many `%`-formatted messages (`%s`, `%d`, `%u`, `%lld`, etc.) that must stay placeholder-compatible with source.
- Includes both singular/plural password-attempt variants and many multiline help/usage blocks.

**Dependencies**
- GNU gettext runtime lookup (`libintl`) in sudo binaries/plugins.
- Produced from `pt_BR.po` (typically via `msgfmt`) during build/package process.

**Integration role**
- Runtime localization artifact consumed by sudo/sudoers when locale resolves to Brazilian Portuguese.
- Not a source-of-truth for edits; generated output aligned to `.po`.

**Risks**
- Binary file is not review-friendly; direct edits are unsafe and non-maintainable.
- Placeholder/order mismatch can break formatting or crash paths in C `printf`-style calls.
- If stale versus `.po`/POT, users see outdated or mixed-language UX.

**Study notes**
- Treat `.mo` as generated; verify with `msgfmt --check-format`.
- When troubleshooting localization behavior, inspect `.po` and build/install locale paths, not `.mo` internals.

---

## `sources/base-system/sudo/plugins/sudoers/po/pt_BR.po`

**Purpose**
- Primary translation source for `pt_BR` sudoers messages; human-editable gettext catalog.
- Maps `msgid` (English) to `msgstr` (Portuguese) across parser, policy, auth, logging, TLS/log server, and tooling modules.

**Important symbols/configuration**
- Header config is critical:
  - `Language: pt_BR`, UTF-8, plural rule `n > 1`.
  - Revision metadata (translator/team/date) indicates active maintenance.
- Source references (`#: file:line`) span many modules (`gram.y`, `plugins/sudoers/*`, `logsrvd/*`, `lib/eventlog/*`), useful for tracing behavior.
- Contains active entries plus obsolete (`#~`) historical strings.

**Dependencies**
- Upstream POT template generation from sudo source.
- gettext toolchain (`msgmerge`, `msgfmt`) for sync/compile.
- Tight coupling with C format strings and newline/control formatting.

**Integration role**
- Canonical localization asset from which `.mo` is compiled.
- Acts as a cross-module UX surface for all sudoers-related CLI messaging in pt_BR.

**Risks**
- Format-string safety: any `%` specifier mismatch is high risk.
- Semantic drift from upstream English after POT changes can cause wrong operational guidance.
- A few visible quality issues/awkward strings suggest review need (terminology/grammar inconsistencies).
- Large file with many security/error messages increases regression risk during manual edits.

**Study notes**
- Prioritize automated checks: `msgfmt --check --check-format`.
- Review entries touching auth, denial, and recovery prompts first (highest user impact).
- Track upstream POT diffs regularly; minimize stale/obsolete entries and keep terminology consistent (`sudoers`, `runas`, `I/O log`, TLS/LDAP terms).

