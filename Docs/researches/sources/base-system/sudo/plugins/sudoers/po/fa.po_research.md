# Research: sources/base-system/sudo/plugins/sudoers/po/fa.po

Source group: `group-008338-551dab86f8fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/po/fa.po`

- **Purpose**
  - Persian (`fa`) gettext catalog for `sudoers` plugin/user-facing messages across parser, policy, auth, logging, I/O log server, `visudo`, `sudoreplay`, `cvtsudoers`, etc.

- **Important symbols / configuration**
  - Standard PO header fields: `Project-Id-Version: sudoers 1.9.17rc1`, bug URL, translator/team metadata, UTF-8 charset.
  - Marked `#, fuzzy` at top, indicating catalog may need review/finalization.
  - `Plural-Forms: nplurals=2; plural=(n==0 || n==1);` controls Persian plural selection in gettext.
  - `msgid`/`msgstr` pairs include many `%s`/`%d`/`%u` format placeholders and c-format entries that must stay structurally aligned.
  - Several entries are still untranslated (`msgstr ""`), while others are translated; includes RTL directionality notes/comments.

- **Dependencies**
  - GNU gettext toolchain and runtime locale loading (`po` source for generating `.mo`).
  - Tight coupling to upstream source message IDs from many C files; msgid text changes invalidate matches.

- **Integration role**
  - Source localization asset used during build/release to produce runtime message catalog for Persian users.
  - Affects operator-facing security/auth/error text quality and clarity in CLI flows.

- **Risks**
  - Incomplete coverage (many empty `msgstr`) leads to mixed Persian/English UX.
  - `fuzzy` state may ship unreviewed translations.
  - Placeholder or bidi mistakes can break formatting, readability, or produce misleading security prompts.

- **Study notes**
  - Prioritize QA on high-impact strings: password prompts, denial/audit/security messages, and parser errors.
  - Validate `%` placeholders and plural handling with `msgfmt --check`.
  - Track untranslated/fuzzy entries count over time as localization completeness metric.

---

## FILE: `sources/base-system/sudo/plugins/sudoers/po/fi.mo`

- **Purpose**
  - Compiled Finnish (`fi`) gettext message catalog (`.mo`) for sudoers-related binaries/plugins.

- **Important symbols / configuration**
  - Binary MO structure (not human-edit source) containing msgid/msgstr tables and metadata block.
  - Embedded metadata indicates older source revision lineage (`Project-Id-Version: sudoers 1.9.10b1`, Finnish translator/team, UTF-8, plural rule `plural=n != 1`).
  - Contains broad runtime string set (help text, policy errors, TLS/logserver/auth messages), matching sudoers ecosystem features.

- **Dependencies**
  - Loaded by gettext/libintl at runtime based on locale.
  - Typically generated from `fi.po` via `msgfmt`; editing should occur in `.po`, then rebuild `.mo`.

- **Integration role**
  - Runtime localization artifact actually consumed by sudo/sudoers components for Finnish UI/messages.
  - Acts as deployable output of localization pipeline.

- **Risks**
  - Binary corruption or stale build can silently regress localization.
  - Version drift risk: `.mo` appears from older message base than newer catalogs, so missing/new msgids may fall back to English.
  - Hard to review diff quality directly in binary form; requires source `.po` comparison.

- **Study notes**
  - Treat `.mo` as generated artifact; verify against corresponding `fi.po` and regeneration process.
  - Use `msgunfmt`/`msgfmt --check` in audits to inspect consistency and placeholder correctness.
  - Check locale fallback behavior for untranslated/new strings when sudoers message set changes.

