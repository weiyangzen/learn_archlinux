# Research: sources/base-system/sudo/plugins/sudoers/po/zh_TW.mo

Source group: `group-008362-96f7768c8501`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/zh_CN.po`

- **Purpose**: Simplified Chinese gettext catalog for `sudoers` plugin/user tools (`sudo`, `visudo`, `cvtsudoers`, `sudoreplay`, log server/client paths, auth backends, parser/runtime errors).
- **Important symbols/configuration**:
  - Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata, `Plural-Forms: nplurals=1; plural=0`.
  - Massive `msgid` coverage across parser, policy, logging, TLS, LDAP, PAM, SSSD, replay, and CLI help text.
  - Presence of `#, fuzzy` entries and several `msgstr ""` (untranslated) entries in newer strings.
- **Dependencies**:
  - Built from upstream POT and consumed by gettext/libintl at runtime.
  - Tight coupling to source `msgid` stability and C format placeholders (`%s`, `%d`, `%zu`, positional `%1$s` style).
- **Integration role**:
  - User-facing localization for most sudoers execution paths, including security/audit/logging failures.
  - Impacts operator usability during incidents (auth failures, policy denial, TLS/relay issues).
- **Risks**:
  - Fuzzy/untranslated strings can leak English in Chinese locale.
  - Any placeholder mismatch can cause runtime formatting issues or misleading diagnostics.
  - Some wording quality inconsistencies suggest translation drift as new upstream strings land.
- **Study notes**:
  - Prioritize QA on `fuzzy` and empty `msgstr` entries first.
  - Validate format-spec compatibility with `msgfmt --check-format`.
  - Track upstream POT delta cadence; this file appears updated mid-2025 and is broad in scope.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/zh_TW.mo`

- **Purpose**: Compiled Traditional Chinese message catalog (`.mo`) used directly at runtime by gettext.
- **Important symbols/configuration**:
  - Binary catalog contains embedded header metadata and full message table.
  - Embedded header indicates `Project-Id-Version: sudoers 1.9.18b1`, `PO-Revision-Date: 2025-11-12`, `Language: zh_TW`.
  - Contains both source English strings and Traditional Chinese translations in compiled form.
- **Dependencies**:
  - Runtime dependency for locale resolution (`zh_TW`) via gettext.
  - Build-time dependency on corresponding `.po` source and `msgfmt`.
- **Integration role**:
  - Final shipped localization artifact; sudo binaries read this file, not editable PO text, during execution.
  - Covers same operational surfaces as zh_CN (policy/auth/logging/replay/log-server CLI and errors).
- **Risks**:
  - Being binary, reviewability/diffability is low; source-of-truth should be `.po`.
  - Potential version skew vs `zh_CN.po` (1.9.18b1 vs 1.9.17rc1 lineage shown here) can create cross-locale inconsistency.
  - Any stale compile step can leave runtime strings out of sync with source.
- **Study notes**:
  - For maintainability, inspect/update the corresponding `zh_TW.po` and regenerate `.mo`.
  - Use `msgunfmt` for auditing compiled output and `msgfmt --check` before packaging.
  - Add locale regression checks that compare key critical strings (auth denial, logging/TLS errors) across `zh_CN` and `zh_TW`.

