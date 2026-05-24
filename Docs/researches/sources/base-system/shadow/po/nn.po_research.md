# Research: sources/base-system/shadow/po/nn.po

Source group: `group-004528-1f0a83849598`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/nn.po`
- **Purpose**: Norwegian Nynorsk gettext catalog for `shadow` tools (login/account/password/group management), mapping English `msgid` strings to `msgstr` shown to users/admins.
- **Important symbols/config**:
  - PO header metadata: `Language: nn`, `Plural-Forms: nplurals=2; plural=(n != 1);`, `POT-Creation-Date: 2025-12-30`.
  - Uses gettext markers: `#, c-format`, `msgid_plural` + `msgstr[0..]`, `#, fuzzy`, and many `#~` obsolete entries.
  - Multiple entries are still untranslated (`msgstr ""`) and many marked fuzzy.
- **Dependencies**:
  - GNU gettext/libintl runtime and build tooling (`msgfmt`/`xgettext` flow).
  - Upstream `shadow` source message keys must stay stable for translations to match.
- **Integration role**:
  - Provides localized CLI output for commands like `passwd`, `login`, `useradd`, `usermod`, `groupadd`, `su`, `vipw`, etc.
  - Directly affects operator-facing diagnostics, prompts, and help text.
- **Risks**:
  - Large untranslated/fuzzy surface can fall back to English, causing mixed-language UX.
  - Stale translation age (`PO-Revision-Date: 2004`) vs very new POT date implies drift.
  - `c-format` entries risk runtime issues if placeholders diverge.
  - Security-critical prompts/errors (auth, SELinux, account locking) may be unclear if incomplete.
- **Study notes**:
  - Prioritize completion/review of `msgstr ""` and `fuzzy` entries first.
  - Validate plural and format-string correctness across high-impact auth/account messages.
  - Trim/refresh obsolete `#~` history once merge/update workflow is stabilized.

## `sources/base-system/shadow/po/pl.po`
- **Purpose**: Polish gettext catalog for the same `shadow` command suite, localizing operational and security/account-management messages.
- **Important symbols/config**:
  - Header: `Language: pl`, `Plural-Forms: nplurals=3; ...`, `POT-Creation-Date: 2025-12-30`.
  - Extensive use of `c-format`, plural forms (`msgid_plural` with `msgstr[0..2]`), fuzzy flags, and obsolete `#~` entries.
  - Coverage is higher than `nn.po`, but still contains fuzzy/untranslated strings.
- **Dependencies**:
  - Same gettext/libintl pipeline and upstream `shadow` message IDs.
  - Correct Polish plural logic is essential for grammatical runtime output.
- **Integration role**:
  - User-visible localization for interactive prompts, warnings, usage/help blocks, and failure diagnostics across account/group/password tools.
  - Supports admin workflows where precise error text matters.
- **Risks**:
  - `PO-Revision-Date: 2007` is old relative to POT, so new/changed strings may be missing or fuzzy.
  - Potential placeholder/plural mismatches in `c-format` and multi-plural entries.
  - Some translations appear partially modernized, increasing inconsistency risk in help/error UX.
- **Study notes**:
  - Focus QA on newly added security/configuration strings (SELinux, subuid/subgid, chroot, audit).
  - Reconcile fuzzy entries against current upstream semantics, not legacy phrasing.
  - Verify format specifiers and plural branches for all `%`-based messages before release.

