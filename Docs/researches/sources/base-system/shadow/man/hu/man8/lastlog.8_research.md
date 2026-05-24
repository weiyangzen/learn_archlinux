# Research: sources/base-system/shadow/man/hu/man8/lastlog.8

Source group: `group-004481-ce45a4afff3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/man/hu/man8/lastlog.8`

### Purpose
Hungarian `man8` page for `lastlog`, documenting how to inspect and format `/var/log/lastlog` (last login records per UID).

### Important symbols / configuration
- Command: `lastlog`
- Documented options in synopsis: `-u uid`, `-t napok száma` (days)
- Description also references `-r` (stated to override `-u`), but `-r` is not shown in the synopsis
- Data source: `/var/log/lastlog`
- Output fields: login name, terminal/port, last login time
- Special output for never-used accounts: `**Never logged in**`

### Dependencies
- Runtime dependency on shadow utilities (`lastlog` binary behavior)
- File-format dependency on `/var/log/lastlog`
- Localization dependency: Hungarian translation quality/recency versus upstream English man page

### Integration role
- Part of localized admin documentation in `shadow` (`man8/hu`)
- Supports system administrators using Hungarian docs for account/login auditing workflows

### Risks / caveats
- Potential doc drift: `-r` mentioned in body but absent from synopsis suggests mismatch or stale translation
- Performance caveat is explicitly documented: sparse UID ranges can make output appear “stalled” while scanning gaps
- If binary behavior changed upstream, localized page may mislead users unless synchronized

### Study notes
- Verify against current upstream `lastlog(8)` option set, especially `-r`, `-u`, `-t` semantics
- Check whether wording “`-u login-név`” vs synopsis “`uid`” reflects accepted argument forms or translation inconsistency
- Keep this file aligned with other locale man pages to avoid support/documentation divergence

