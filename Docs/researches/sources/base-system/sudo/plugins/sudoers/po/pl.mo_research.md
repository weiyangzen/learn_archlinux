# Research: sources/base-system/sudo/plugins/sudoers/po/pl.mo

Source group: `group-008349-15ab8cded1e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/po/pl.mo`
- **Purpose:** Compiled Polish gettext catalog (`.mo`) for `sudoers` and related sudo components (policy plugin, `visudo`, `sudoreplay`, `cvtsudoers`, log server paths).
- **Important symbols/config:** Contains runtime message keys and translated strings, including many format placeholders (`%s`, `%d`, `%u`, `%lld`, `%p`) and pluralized messages; metadata mirrors the PO header (`Project-Id-Version: sudoers 1.9.18b1`, `Language: pl`, Polish `Plural-Forms` rule).
- **Dependencies:** Consumed by gettext/libintl at runtime via locale resolution (`pl`), produced from `pl.po` by gettext tooling (typically `msgfmt`).
- **Integration role:** This is the artifact actually loaded by binaries at runtime; it localizes operational, auth, policy, parser, LDAP/TLS, logging, and CLI-help output across sudoers-related executables.
- **Risks:** If regenerated from a different PO/POT state, runtime text can drift from source; placeholder or plural-form mismatches here can cause malformed output at runtime and are harder to review in binary form.
- **Study notes:** Treat as generated/binary; review and edit `pl.po` as source of truth, then rebuild `.mo` and verify with locale-based smoke tests.

## `sources/base-system/sudo/plugins/sudoers/po/pl.po`
- **Purpose:** Source Polish translation catalog for sudoers ecosystem messages.
- **Important symbols/config:**
- Header fields: `Project-Id-Version: sudoers 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-09`, translator/team metadata.
- Plural logic: `nplurals=3` with Polish-specific expression.
- Extensive `#: ...` source references across parser (`gram.y`, `toke.l`), plugin code (`plugins/sudoers/*`), and log server (`logsrvd/*`).
- Uses `msgid`/`msgstr`, plus `msgid_plural` with `msgstr[0..2]`.
- **Dependencies:** GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`), and upstream sudo source locations used for reference mapping.
- **Integration role:** Canonical maintainable localization source; drives generated `pl.mo` used in shipped/runtime binaries.
- **Risks:**
- Placeholder integrity risk (`%` specifiers and ordering must stay exact).
- High churn surface: many security/auth/logging strings; upstream POT updates can quickly stale translations.
- Visible translation quality issues/typos exist (for example lexical typos in some strings), which can reduce operator clarity.
- **Study notes:**
- Prioritize QA on security-critical and operational prompts (auth failures, policy denials, TLS/LDAP errors).
- Validate plural branches and newline-preserving multi-line entries.
- Run catalog checks (`msgfmt --check`) and compare against latest POT on each sudo version bump.

