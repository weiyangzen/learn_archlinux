## `sources/base-system/procps/po-man/de.po` (chunk `00001/00002`)

### Purpose
German gettext PO catalog for `procps-ng` man pages. This chunk localizes many manuals (`free`, `kill`, `pgrep/pkill/pidwait`, `pidof`, `pmap`, `pwdx`, `skill`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, and large parts of `ps`).

### Important symbols/configuration
- PO header metadata defines catalog behavior:
  - `Project-Id-Version: procps-ng-man-4.0.6rc1`
  - `Language: de`, UTF-8 encoding
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date` / `PO-Revision-Date` timestamps
- Translation units are standard `msgid`/`msgstr` pairs with source refs like `#: ../man/ps.1:...`.
- Formatting-sensitive man/groff markup is embedded and must be preserved:
  - `B<>`, `I<>`, `E<lt>`, `E<gt>`, escapes, table fragments, and `no-wrap` entries.
- Translator/process notes appear inline:
  - `TRANSLATORS` guidance, many `# FIXME` comments, and at least one `#, fuzzy` entry.

### Dependencies
- GNU gettext PO tooling (`msgfmt`, `msgmerge`, etc.).
- Upstream procps manpage sources (`../man/*.1`, `*.5`, `*.8`, `*.3`) referenced by location.
- Manpage/groff syntax correctness, since strings contain macro markup and tables.

### Integration role
Acts as the German localization layer for procps man documentation. During docs/man localization build steps, this PO maps English source strings to German output while keeping manpage structural markup intact.

### Risks observed in this chunk
- High formatting fragility: broken spacing/markup around inline macros can corrupt rendered manpages.
- `FIXME` markers indicate known unresolved translation/format issues.
- One fuzzy entry in `ps` section suggests possibly outdated/unverified translation.
- Very large `ps` block increases drift risk when upstream man text changes.
- Subtle semantic mismatch risk in technical statements (options, kernel-version caveats, units) can mislead users.

### Study notes
- Treat this file as both translation data and structured markup; validate with strict PO checks plus rendered man output checks.
- Prioritize review of entries flagged `FIXME`/`fuzzy`.
- In chunk 2, expect continuation of `ps` specifier tables and remaining man pages; consistency and macro preservation should be the main audit focus.
