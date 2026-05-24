## `sources/base-system/procps/po-man/fr.po` (CHUNK `chunk-144f3eee8c9f-00003-of-00003`)

### Purpose
This chunk is a **French gettext PO localization segment** for procps manpages/help text (notably `ps`/`top` documentation).  
Most entries shown are **obsolete/deactivated** (`#~ msgid` / `#~ msgstr`), indicating retained historical translations rather than active catalog entries.

### Important symbols / configuration surfaced
- Gettext structures: `msgid`, `msgstr`, with obsolete marker `#~`.
- Roff/man markup embedded in strings: `B<...>`, `I<...>`, `E<lt>...E<gt>`, escape-heavy tokens.
- Procps field aliases and semantics: `sig_ignore`, `sig`, `rss`, `lwp`, `tid`, `tty`, `session`, `start_time`, etc.
- Behavior/config text for procps tools:
  - `PERSONALITY` values (`posix`, `old`, `linux`, `bsd`, `sun`, `digital`).
  - Format override hints (`DefSysV`, `DefBSD`, `-o`).
  - `top` interactive command lists and rcfile structure notes.
- Date/version stamp-like strings (`October 2019`, `2019-09-21`, etc.), also obsolete here.

### Dependencies
- GNU gettext PO processing toolchain.
- procps-ng manpage sources and their macro conventions.
- Groff/man rendering expectations (markup must remain syntactically valid after translation).

### Integration role
This file is part of the **localized manual/documentation pipeline** for base system packaging.  
Even obsolete entries can matter for translator workflow/history (fuzzy matching, merge context), but active runtime/doc output should come from non-`#~` entries.

### Risks
- Editing obsolete entries by mistake may have no user-visible effect while creating maintenance noise.
- High escape/macro density (`\\`, roff tags) makes breakage easy; minor punctuation/spacing changes can damage rendering.
- Terminology drift across aliases/commands (`top` command keys, filters, rcfile semantics) can desync from upstream behavior.
- Mixed typographic characters and escaped whitespace may cause subtle formatting inconsistencies.

### Study notes
- Treat this chunk as **historical translation inventory** first; verify active counterparts elsewhere in the same PO.
- When reviewing localization quality, prioritize:
  1. Macro/escape integrity parity with English source.
  2. Correct command/key literals (must remain exact).
  3. Consistency of technical vocabulary (signals, scheduling, memory units, filtering).
- If updating, confirm whether corresponding active `msgid` exists before spending effort on `#~` blocks.
