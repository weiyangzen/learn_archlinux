# Research: sources/base-system/sudo/plugins/sudoers/po/zh_CN.mo

Source group: `group-008361-aaf6ac4fc009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/vi.po`

- **Purpose**: Vietnamese gettext PO catalog for `sudoers` plugin/user-facing messages (errors, prompts, help text, policy/audit/logging output).
- **Important symbols/config**:
  - PO header fields define catalog identity and behavior: `Project-Id-Version: sudoers 1.8.26b1`, `Language: vi`, `charset=UTF-8`, `Plural-Forms: nplurals=1; plural=0;`.
  - Core translation units are `msgid`/`msgstr`; many are `#, c-format`, so placeholder order/types (`%s`, `%d`, `%u`, `%m`, etc.) are ABI-critical.
  - Source references (`#: file:line`) map each string back to sudoers components (`policy.c`, `visudo.c`, `ldap.c`, `sudoreplay.c`, etc.).
  - Contains obsolete entries (`#~`) showing historical string churn.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, `msgmerge`, `msgattrib`) and runtime `libintl`.
  - Sudo/sudoers build system that compiles `.po` to `.mo` and installs locale catalogs.
- **Integration role**:
  - Localization layer across nearly all sudoers subsystems: auth backends (PAM/Kerberos/SecurID), parsing/visudo, LDAP, I/O logging, replay, audit.
  - Acts as the translator-visible source-of-truth for Vietnamese before compilation.
- **Risks**:
  - Format-string mismatches can crash or misrender critical diagnostics.
  - Security/policy wording drift can mislead operators (especially denial/audit text).
  - Old project version in header suggests potential lag versus newer upstream strings.
- **Study notes**:
  - Validate with `msgfmt -c` to catch placeholder/plural issues.
  - Compare against latest POT to measure untranslated/fuzzy/obsolete entries.
  - Prioritize QA on high-impact strings: auth failures, sudoers parse errors, and policy denial messages.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/zh_CN.mo`

- **Purpose**: Compiled Simplified Chinese gettext catalog (`.mo`) for sudoers runtime localization.
- **Important symbols/config**:
  - Binary MO structure (not human-editable directly) plus embedded header text indicates `Project-Id-Version: sudoers 1.9.17rc1`, `Language: zh_CN`, `Plural-Forms: nplurals=1; plural=0;`.
  - Embedded string table includes classic sudoers strings and newer features (e.g., log server/TLS/relay/protobuf-related messages), implying broader coverage than older catalogs.
- **Dependencies**:
  - Loaded by gettext/libintl at runtime based on locale (`zh_CN`).
  - Produced from a corresponding `zh_CN.po` via `msgfmt`.
- **Integration role**:
  - Runtime artifact actually consumed by sudo/sudoers binaries; this is what users see in Chinese.
  - Bridges many modules (policy, audit, logging, I/O relay, visudo, LDAP, auth).
- **Risks**:
  - Binary-only artifact is hard to review in code diffs; source `.po` should be canonical for review.
  - Version skew risk versus other locales (here appears newer than `vi.po`), which can create inconsistent UX and partial localization across languages.
  - Encoding/corruption risk if the binary is hand-modified or generated with incompatible tooling.
- **Study notes**:
  - Use `msgunfmt` to decompile for audit/diff.
  - Prefer editing `.po`, then regenerate `.mo`; do not patch `.mo` directly.
  - Check placeholder integrity post-decompile and run `msgfmt -c` during CI to prevent runtime formatting faults.

