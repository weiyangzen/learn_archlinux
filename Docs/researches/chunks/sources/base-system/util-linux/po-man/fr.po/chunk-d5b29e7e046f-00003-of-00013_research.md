## `sources/base-system/util-linux/po-man/fr.po` (chunk `00003/00013`, bytes `524288-786432`)

### Purpose
French gettext catalog for util-linux manpage content. This chunk is a mid-file slice covering translated/untranslated strings for many commands (`su`, `sulogin`, `utmpdump`, `vipw`, `lsfd`, `blkid`, `cal`, `copyfilerange`, `enosys`, `exch`, `fadvise`, `fincore`, `findfs`, `findmnt`, `getino`, `getopt`, `hardlink`, `kill`, `lastlog2`).

### Important symbols/configuration
- PO structure: `msgid` (source), `msgstr` (French translation), references via `#:` to source `.adoc` files.
- Quality/state markers:
  - `#, fuzzy` indicates potentially stale or machine-carried translations needing review.
  - many `msgstr ""` entries show untranslated strings (notably newer manpages/features).
- Formatting-critical tokens present:
  - AsciiDoc/manpage markup (`*--option*`, `_arg_`, code blocks).
  - translator placeholders (`{asterisk}`, `{plus}`, `{colon}`, `{underscore}`) that must remain intact.
- Source mapping shows exact integration points (e.g., `../lsfd-cmd/lsfd.1.adoc`, `../misc-utils/findmnt.8.adoc`).

### Dependencies and integration role
- Depends on util-linux manpage sources (`*.adoc`) and gettext/PO tooling in the doc localization pipeline.
- Integrates as the French locale content for generated manpages; accuracy here directly affects CLI help/man usability for francophone users.

### Risks in this chunk
- High fuzzy density suggests drift from upstream English docs.
- New/complex tools (`lsfd`, `getino`, `lastlog2`, new `kill` forms) have many untranslated or partially updated entries.
- Security-sensitive wording (`su` TIOCSTI/TIOCLINUX warning, `sulogin --force`) can mislead if mistranslated.
- Option syntax can break meaning if markup/placeholders are altered (`--summary`, `--json`, `PID:pidfd_inode`, regex/filter examples).

### Study notes
- Prioritize review of `fuzzy` + empty `msgstr` entries for operational commands.
- Validate that all placeholders and inline formatting are preserved exactly.
- Cross-check long option semantics in rapidly evolving pages (`lsfd`, `findmnt`, `kill`).
- Because this is a partial chunk, resolve context by checking adjacent chunks before editing entries that start/end mid-block.
