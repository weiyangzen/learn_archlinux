# Research: sources/base-system/sudo/plugins/sudoers/po/hu.mo

Source group: `group-008342-84a701c1aee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/hr.po`

- **Purpose**: Croatian gettext catalog for `sudoers` plugin/user-facing messages (errors, prompts, policy, logging, TLS/logsrvd, visudo, sudoreplay, LDAP, PAM, etc.).
- **Important symbols/config**:
  - PO header is current-ish for this tree: `Project-Id-Version: sudoers-1.9.18b1`, `POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`, `Language: hr`.
  - `Plural-Forms: nplurals=3; ...` (Croatian plural logic).
  - Heavy use of format strings (`%s`, `%d`, `%zu`, `%lld`, `%p`) and source refs (`#:`) across many modules.
- **Dependencies**: GNU gettext toolchain (`msgfmt/msgmerge`), runtime locale loading via `libintl`; correctness depends on format-placeholder parity with upstream msgids.
- **Integration role**: Primary Croatian localization source; likely compiled into `hr.mo` during build/install and used by sudo/sudoers at runtime.
- **Risks**:
  - Placeholder mismatch or punctuation/quote changes can break runtime formatting.
  - Very large surface area (including logsrvd protocol/TLS paths) increases drift risk when upstream strings change.
  - Contains deprecated-feature strings too; needs periodic pruning/sync.
- **Study notes**:
  - Use `msgfmt --check-format hr.po` and `msgmerge` against latest POT on updates.
  - Spot-check security-critical/admin-facing strings (auth failures, policy denials, TLS/log server errors) for precision.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/hu.mo`

- **Purpose**: Compiled Hungarian message catalog (binary `.mo`) consumed at runtime.
- **Important symbols/config**:
  - Binary string table includes metadata showing old base: `sudoers 1.8.22b2`, PO revision `2018-01-20`.
  - Embedded strings include older option/help text (e.g., legacy `visudo -x --export` wording) and older message set.
- **Dependencies**: Generated from PO via `msgfmt`; loaded by gettext at runtime for `hu` locale.
- **Integration role**: Deployable runtime artifact; performance-friendly lookup versus parsing `.po`.
- **Risks**:
  - **Version skew**: appears older than current Croatian catalog/upstream message set.
  - Potential missing newer msgids and stale/deprecated translations.
  - Binary file is not review-friendly; accidental corruption is hard to detect without tooling.
- **Study notes**:
  - Treat as build artifact; do not hand-edit.
  - Regenerate from updated `hu.po` and validate with `msgfmt --check --check-format`.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/hu.po`

- **Purpose**: Hungarian translation source for sudoers plugin strings.
- **Important symbols/config**:
  - Header indicates older template baseline: `Project-Id-Version: sudoers 1.8.22b2`, `POT-Creation-Date: 2017-12-18`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many entries translated, but many newer entries are still empty `msgstr ""` (notably later `def_data/defaults/env/set_perms/sssd/...` additions).
- **Dependencies**: gettext PO workflow (`msgmerge`, `msgfmt`), and strict format-string compatibility.
- **Integration role**: Canonical editable Hungarian source; should be the source-of-truth for generating `hu.mo`.
- **Risks**:
  - Incomplete translation coverage (empty `msgstr`) leads to fallback to English at runtime.
  - Old source references/modules and obsolete strings suggest lag behind current sudoers code.
  - Formatting-token mismatch risk in translated `c-format` entries.
- **Study notes**:
  - High-priority maintenance target: rebase with latest POT, fill untranslated entries, remove obsolete carryover.
  - Compare against a newer locale file (like `hr.po`) to identify newly introduced domains/messages quickly.

