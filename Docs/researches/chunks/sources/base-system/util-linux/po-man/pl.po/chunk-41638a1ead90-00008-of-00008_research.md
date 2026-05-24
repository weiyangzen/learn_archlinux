## CHUNK Notes — `sources/base-system/util-linux/po-man/pl.po` (chunk `...00008-of-00008`)

### Purpose
This chunk is the tail of the Polish manpage translation catalog (`po-man`) for util-linux and related components.  
It maps English manpage source strings (`msgid`) to Polish translations (`msgstr`) for many tools, notably `script*`, `setterm`, `wall`, `write`, `col*`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`, plus newer docs for `bits`, `liblastlog2`, and `pam_lastlog2`.

### Important symbols / configuration patterns
- Standard gettext PO structure: `msgid`, `msgstr`, source refs (`#:`), flags (`#, fuzzy`, `#, no-wrap`), translator notes.
- Cross-file source references point to AsciiDoc man sources (e.g., `../text-utils/column.1.adoc`), showing this PO is generated/maintained against those docs.
- Many entries for newer manpages are still untranslated (`msgstr ""`), especially:
  - `scriptlive(1)`, `scriptreplay(1)` sections
  - `pg(1)`, `bits(1)`
  - `lastlog2`/`ll2_*` APIs and `pam_lastlog2(8)`
- Obsolete historical entries are present (`#~`), indicating churn and prior string versions.
- `fuzzy` markers indicate uncertain/needs-review translations after upstream text changed.

### Dependencies
- GNU gettext PO tooling and merge workflow.
- Upstream util-linux AsciiDoc manpage sources referenced in comments.
- Downstream manpage localization pipeline (build/install of localized man docs).

### Integration role
This file is the localization bridge between upstream English man docs and Polish output.  
Changes here directly affect Polish help/manpage quality and consistency across core user/admin tools, including security-relevant docs (`script --log-in`, `more` secure mode, PAM login history).

### Risks
- **Coverage gaps:** empty `msgstr` entries likely fall back to English, causing mixed-language manuals.
- **Staleness risk:** `fuzzy` and obsolete entries may leave Polish text semantically behind newer options/behavior.
- **Operational/security misunderstanding:** untranslated or outdated text around logging, replay/execution, and PAM/lastlog2 could mislead admins.
- **Terminology drift:** mixed old/new option naming in fast-evolving pages (notably `column`, `hexdump`, `more`) can reduce trust in docs.

### Study notes
- Prioritize review of untranslated high-impact pages: `scriptlive`, `scriptreplay`, `lastlog2`, `pam_lastlog2`, `bits`, `pg`.
- Resolve all `fuzzy` entries in heavily changed pages (`column`, `setterm`, `hexdump`, `more`) first.
- Validate option semantics against referenced `.adoc` sources before finalizing translations.
- Keep translator-note tokens intact (`{plus}`, `{copyright}`, formatting markers) to avoid rendering/build issues.
