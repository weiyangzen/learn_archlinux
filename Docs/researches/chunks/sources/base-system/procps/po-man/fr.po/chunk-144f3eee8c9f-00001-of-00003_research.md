### `sources/base-system/procps/po-man/fr.po` (chunk `00001/00003`)
**Purpose**
- French gettext PO catalog for `procps-ng` manpages (`po-man`), mapping English `msgid` strings to French `msgstr`.
- This chunk covers substantial translations for `free`, `kill`, `pgrep/pkill/pwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, and a large part of `ps`.

**Important symbols/configuration**
- PO metadata header defines translation behavior:
  - `Project-Id-Version: procps-ng-man 3.3.17rc1`
  - `POT-Creation-Date: 2021-01-21`
  - `PO-Revision-Date: 2021-08-20`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Source references (`#: ../free.1:...`) link each translation unit to specific manpage lines.
- Formatting-sensitive markers present throughout:
  - roff/gettext escapes (`B<>`, `I<>`, `E<...>`, `no-wrap`, table rows).
  - translator flags like `#, fuzzy` indicate possibly stale/inexact translations.
- Evidence of incomplete units:
  - Several entries have empty `msgstr ""` (untranslated) and some changed upstream strings marked fuzzy.

**Dependencies**
- Depends on gettext PO toolchain semantics (headers, flags, msgid/msgstr pairing).
- Depends on procps manpage sources (`../*.1`, `../*.5`, `../*.8`, `../ps/ps.1`, `../top/top.1`) remaining in sync with this catalog.
- Depends on roff/man rendering conventions; translation must preserve macro structure and placeholders.

**Integration role**
- Feeds localized manpage generation for French docs in procps packaging/build flows.
- Acts as user-facing documentation layer for many core system commands; translation quality directly affects CLI help comprehension on French locales.

**Risks observed in this chunk**
- **Staleness risk:** many `fuzzy` units suggest upstream English changed without full French update.
- **Coverage gaps:** empty `msgstr` entries indicate untranslated text segments.
- **Formatting fragility:** mixed macros/escapes/tables can break rendered manpages if punctuation, escapes, or placeholders are altered incorrectly.
- **Semantic drift:** some translated examples/wording differ from current English behavior (notably where English now includes `pwait`, new options, or updated exit semantics).

**Study notes**
- Prioritize review of `#, fuzzy` and empty `msgstr` units first; they are highest-value correctness targets.
- For this file, validate not only language meaning but also structural fidelity (`B<>`, `I<>`, escapes, commas/periods in option syntax).
- Because this is chunk `1/3`, final quality assessment requires cross-checking remaining chunks for consistency in terminology and macro handling.
