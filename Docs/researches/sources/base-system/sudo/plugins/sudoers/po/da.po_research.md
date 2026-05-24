# Research: sources/base-system/sudo/plugins/sudoers/po/da.po

Source group: `group-008334-cb72cd351a81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/da.po`

- **Purpose**
  - Danish gettext catalog (`.po`) for the `sudoers` plugin user-facing and diagnostic strings.
  - Maps `msgid` (English source strings) to `msgstr` (Danish translations).

- **Important symbols / configuration**
  - PO header metadata: `Project-Id-Version: sudoers 1.8.24b2`, `Language: da`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Extensive `#, c-format` usage and many placeholders (`%s`, `%u`, `%d`, `%p`, `%m`, `%lld`), which must stay format-compatible.
  - Source references (`#: ...`) span parser, policy, auth backends, LDAP, logging, visudo, sudoreplay, etc., showing broad message coverage.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`, `xgettext`) and runtime `libintl` locale loading.
  - Depends on message keys emitted by many `plugins/sudoers/*` compilation units.

- **Integration role**
  - Loaded at runtime for Danish locale (`LC_MESSAGES`) to localize sudoers/visudo/sudoreplay output.
  - Acts as a compatibility contract between code-side `msgid`s and translated UI/diagnostic text.

- **Risks**
  - **Version skew**: catalog header is from 2018 (`1.8.24b2`), likely behind newer codepaths.
  - **Format-string risk**: any placeholder mismatch can cause runtime formatting errors or broken messages.
  - **Translation quality drift**: visible typos/inconsistencies (e.g., wording/spelling issues) can reduce operator clarity for security tooling.

- **Study notes**
  - Validate with `msgfmt --check-format`.
  - Compare against current template (`.pot`) to identify obsolete/missing entries.
  - Prioritize review of security-critical prompts/errors (auth, policy denial, logging, audit failures).

---

## `sources/base-system/sudo/plugins/sudoers/po/de.mo`

- **Purpose**
  - German compiled gettext catalog (`.mo`) for sudoers messages; machine-consumable binary generated from a PO source.
  - Provides runtime localization without parsing text PO files.

- **Important symbols / configuration**
  - Embedded metadata indicates newer base: `Project-Id-Version: sudoers 1.9.18b1`, `Language: de`, `PO-Revision-Date: 2025-10-08`.
  - String pool includes classic sudoers text plus newer feature areas (intercept/log server/TLS/protobuf-related diagnostics), implying broader/newer message set.
  - Contains pluralized message variants and many formatted diagnostics with strict placeholder contracts.

- **Dependencies**
  - Gettext runtime loader and locale directory conventions.
  - Build-time dependency on `msgfmt` (or equivalent) from corresponding German PO source.

- **Integration role**
  - Runtime localization artifact for German users; consumed directly by sudo/sudoers components.
  - Complements text catalogs by shipping precompiled translations for performance and deployment simplicity.

- **Risks**
  - **Binary artifact management**: hard to review in diffs; accidental corruption is easy if treated as text.
  - **Cross-locale/version inconsistency**: this file appears much newer than `da.po`, which can create uneven UX/features across languages.
  - **Placeholder integrity risk** remains, but harder to audit directly in `.mo` form.

- **Study notes**
  - Use `msgunfmt` to reconstruct readable PO for audit/review.
  - Verify with `msgfmt --check-format` on source PO before compilation.
  - Track locale parity across catalogs to avoid missing translations for new security/logging paths.

