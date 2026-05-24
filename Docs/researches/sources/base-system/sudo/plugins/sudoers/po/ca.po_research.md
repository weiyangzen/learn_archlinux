# Research: sources/base-system/sudo/plugins/sudoers/po/ca.po

Source group: `group-008332-480a11483ad5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/ca.po`

- **Purpose**: Catalan gettext PO catalog for the `sudoers` plugin and related sudo/log server tools. It localizes user-facing prompts, errors, help text, parser diagnostics, and policy/audit/logging messages.
- **Important symbols/configuration**:
  - PO header fields define catalog identity and behavior: `Project-Id-Version: sudoers 1.9.17rc1`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team, UTF-8 encoding.
  - `Plural-Forms: nplurals=2; plural=n != 1;` controls Catalan plural selection.
  - Uses many format placeholders (`%s`, `%d`, `%u`, `%zu`, `%lld`, `%m`, `%p`, `%h`) that must stay structurally compatible with `msgid`.
  - Contains translator glossary comments (e.g., terminology for “principal”, “tty”) and obsolete entries marked `#~`.
- **Dependencies**:
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime `libintl`.
  - Tight coupling to upstream source message keys from `plugins/sudoers/*`, `logsrvd/*`, lexer/parser files (`gram.y`, `toke.l`), and event/iolog libs.
- **Integration role**:
  - Loaded at runtime when locale is Catalan (`LANG/LC_MESSAGES=ca`) to present localized sudo/sudoers behavior and diagnostics.
  - Supports multiple executables/features: `sudo`, `visudo`, `cvtsudoers`, `sudoreplay`, remote log client/server flows.
- **Risks**:
  - Placeholder mismatch risk in translated strings can cause runtime format issues.
  - Version skew risk: header indicates `1.9.17rc1`; newer upstream msgids may be missing/fuzzy if code is newer.
  - Security/ops messaging must remain precise; translation ambiguity can impact operator response.
  - Visible linguistic/typo inconsistencies suggest QA debt in parts of catalog.
- **Study notes**:
  - High-value review targets are authentication prompts, denial/audit messages, timeout/network/TLS errors, and CLI help blocks.
  - Run `msgfmt --check-format` and compare coverage against current POT to catch unsafe or stale entries early.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/cs.mo`

- **Purpose**: Czech compiled gettext MO catalog (binary) for the same sudoers/logging message domain; runtime artifact generated from a PO source.
- **Important symbols/configuration**:
  - Embedded metadata shows `Project-Id-Version: sudoers 1.9.18b1`, Czech locale, UTF-8, and plural rule:
    - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
  - Contains compiled originals/translations for extensive sudoers, visudo, cvtsudoers, sudoreplay, TLS/logsrvd/auth text.
  - Includes strings indicating newer message set than the Catalan file (e.g., deprecation/path-traversal-related texts), implying locale/version divergence.
- **Dependencies**:
  - Produced/consumed by gettext (`msgfmt` output consumed by `libintl` at runtime).
  - Depends on exact msgid hashing/indexing in MO binary; not human-editable safely.
- **Integration role**:
  - Runtime localization for Czech users (`LANG/LC_MESSAGES=cs`) across sudo policy evaluation, logging, auth, parser errors, and admin tooling UX.
- **Risks**:
  - Binary format is hard to diff/review manually; regressions are easy to miss without regenerating from PO and running checks.
  - Placeholder integrity problems are harder to detect post-compilation unless validated before `msgfmt`.
  - Locale drift risk vs other catalogs and source POT versions.
- **Study notes**:
  - Treat `.mo` as build artifact; prefer reviewing corresponding `.po` for semantic and placeholder QA.
  - Verify with `msgunfmt`/`msgfmt --check` in localization CI to catch format/plural issues and stale catalogs.

