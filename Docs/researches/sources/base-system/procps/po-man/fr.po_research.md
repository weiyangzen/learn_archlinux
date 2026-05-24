# Research: sources/base-system/procps/po-man/fr.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/po-man/fr.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/po-man/fr.po/chunk-144f3eee8c9f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/procps/po-man/fr.po/chunk-144f3eee8c9f-00002-of-00003_research.md` |
| 3 | 524288-554292 | `Docs/researches/chunks/sources/base-system/procps/po-man/fr.po/chunk-144f3eee8c9f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-144f3eee8c9f-00001-of-00003`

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

### Chunk 2: `chunk-144f3eee8c9f-00002-of-00003`

## CHUNK: `sources/base-system/procps/po-man/fr.po` (bytes 262144–524288)

**Purpose**
- French gettext catalog for procps manpages, mainly `top(1)` in this chunk (plus tail of `ps(1)`).
- Maps English `msgid` strings to French `msgstr` for localized manual output.

**Important symbols / configuration**
- Core PO constructs: `msgid`, `msgstr`, source refs (`#: ../top/top.1:<line>`), and flags like `#, no-wrap`.
- Heavy roff/man macro content must be preserved: `B<>`, `I<>`, `E<lt>...E<gt>`, `\\*(...)`, escaped sequences, and inline tables.
- Defines many reusable doc strings via `ds` macros (`Em`, `WE`, `CL`, `SA`, `TA`, etc.), then uses them throughout `top(1)`.
- Contains some untranslated entries (`msgstr ""`) and obsolete historical entries (`#~ msgid ...`).

**Dependencies**
- Depends on procps manpage sources (`../top/top.1`, `../ps/ps.1`) and gettext/manpage localization tooling.
- Render correctness depends on groff/man parser behavior; placeholder/macro integrity is required.

**Integration role**
- Feeds French manpage generation/runtime localization for procps in distro packaging.
- This chunk specifically carries most of `top(1)` user-facing docs: CLI options, interactive keys, filtering/searching, config files, secure mode, and troubleshooting.

**Risks**
- Placeholder drift: changing/removing roff tokens (`\\*(XX`, `B<>`, `E<lt>`) can break rendering or semantics.
- `no-wrap` blocks/tables are fragile; reflow can corrupt layout.
- Empty `msgstr` causes English fallback and inconsistent localization.
- Potential semantic mismatch risk in technical lines (units, kernel versions, operators) if translation diverges from `msgid`.

**Study notes**
- Audit priority: untranslated `msgstr ""`, formatting-token parity, and technical-value parity (units, limits, key bindings).
- Validate that translated field names/commands still match what users type in `top` (`o/O`, `u/U`, `E/e`, filter syntax).
- Keep obsolete `#~` entries separate from active maintenance focus.

### Chunk 3: `chunk-144f3eee8c9f-00003-of-00003`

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
