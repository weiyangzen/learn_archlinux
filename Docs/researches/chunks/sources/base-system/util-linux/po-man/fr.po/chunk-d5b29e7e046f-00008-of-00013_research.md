## Chunk Notes — `sources/base-system/util-linux/po-man/fr.po` (chunk-d5b29e7e046f-00008-of-00013)

### Purpose
This chunk is a French gettext catalog segment for util-linux manpages. It maps English `msgid` strings from AsciiDoc sources to French `msgstr` translations for multiple manuals (`swapon`, `switch_root`, `tunelp`, `umount`, `unshare`, `wdctl`, `zramctl`, `agetty`, `mesg`, `script*`, `setterm`, `wall`).

### Important symbols / configuration
- PO structure markers:
  - `msgid` / `msgstr`
  - source refs like `#: ../sys-utils/umount.8.adoc:...`
  - translator state flags: `#, fuzzy`, `#, no-wrap`
  - previous-source hints: `#| msgid ...`
- AsciiDoc/manpage formatting tokens are embedded and must be preserved:
  - emphasis/macros like `*cmd*(1)`, `_path_`, `**option**`
  - literal command examples and option signatures.
- Notable in this chunk:
  - many `fuzzy` entries (needs review)
  - multiple empty `msgstr ""` (untranslated strings)
  - version-specific wording updates (`since v2.36`, `2.41`, etc.) visible in source text.

### Dependencies
- Upstream manpage content from `../sys-utils/*.adoc` and `../term-utils/*.adoc`.
- GNU gettext/PO toolchain behavior (`fuzzy`, wrap handling, merge/update flow).
- util-linux release text churn (options, defaults, exit codes, security notes).

### Integration role
This file feeds French localized manpage output. Accuracy here directly affects end-user operational guidance for system-critical commands (mount/swap/namespaces/login/session recording/terminal behavior).

### Risks
- **Semantic drift**: fuzzy entries may reflect outdated behavior (e.g., `swapon` priority rules, `umount`/`unshare` semantics, new options).
- **Missing translations**: empty `msgstr` can leak English into French docs.
- **Formatting breakage**: incorrect handling of `*`, `_`, escapes, or option syntax can damage rendered manpages.
- **Security/ops misunderstanding**: mistranslating warnings (`switch_root` recursive deletion, logging passwords in `script`, unprivileged namespace mapping) can cause real operational harm.

### Study notes
- Prioritize review of:
  1. `fuzzy` + empty `msgstr` entries.
  2. Version-tagged behavior changes.
  3. Safety-critical warnings and exit-status sections.
  4. Option signatures/macros to ensure render-safe localization fidelity.
