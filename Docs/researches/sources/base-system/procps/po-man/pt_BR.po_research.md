# Research: sources/base-system/procps/po-man/pt_BR.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/po-man/pt_BR.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/po-man/pt_BR.po/chunk-dd25e6ee3280-00001-of-00002_research.md` |
| 2 | 262144-378304 | `Docs/researches/chunks/sources/base-system/procps/po-man/pt_BR.po/chunk-dd25e6ee3280-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dd25e6ee3280-00001-of-00002`

## File: `sources/base-system/procps/po-man/pt_BR.po` (chunk 1/2)

- **Purpose**
  - Brazilian Portuguese (`pt_BR`) localization catalog for `procps-ng` man pages.
  - Maps English man-page strings (`msgid`) to translated output (`msgstr`) for commands like `free`, `kill`, `pgrep/pkill/pwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, `ps`, and start of `top`.

- **Important symbols/configuration**
  - PO header metadata:
    - `Project-Id-Version: procps-ng-man 3.3.17rc1`
    - `Language: pt_BR`
    - `Plural-Forms: nplurals=2; plural=(n > 1)`
    - `X-Generator: Gtranslator 3.38.0`
  - Uses gettext PO structure plus formatting-critical markers:
    - `#, no-wrap`, `#, fuzzy`
    - man macro syntax embedded in strings (`B<>`, `I<>`, `E<>`, escape sequences).
  - Source references (`#: ../*.1`, `../*.8`, `../*.5`) tie each translation to upstream man files.

- **Dependencies**
  - GNU gettext-compatible tooling for compile/check.
  - procps-ng manpage generation pipeline (translation consumed during manpage/doc build).
  - Correct troff/man macro rendering depends on preserving markup tokens verbatim.

- **Integration role**
  - Documentation i18n layer for base-system procps utilities; affects localized manual/help content, not binary command behavior.

- **Risks observed in this chunk**
  - Partial/incomplete translation appears in later `ps.1` section (`msgstr ""` on many entries).
  - `#, fuzzy` entries indicate uncertain/outdated mappings.
  - High formatting fragility: malformed macros/escapes can break rendered manpages.
  - Some semantic quality issues are visible (e.g., awkward or inconsistent phrasing; at least one likely unit typo in `--peta` translation text).

- **Study notes (next pass)**
  - Validate with strict checks (`msgfmt --check`, placeholder/macro integrity).
  - Review fuzzy/empty entries in `ps/top` regions for completion.
  - Confirm terminology consistency for technical terms (signals, memory units, process states).

### Chunk 2: `chunk-dd25e6ee3280-00002-of-00002`

## `sources/base-system/procps/po-man/pt_BR.po` (chunk `00002/00002`)

**Purpose**
- Gettext PO catalog for Brazilian Portuguese man-page localization in `procps` (`po-man` set).
- This chunk is the latter part of `top(1)` docs (sections 2a through 9), covering runtime display semantics, field definitions, interactive commands, config files, and troubleshooting text.

**Important symbols / configuration content**
- Standard PO units: `msgid` (English source), `msgstr` (pt_BR translation), source anchors like `#: ../top/top.1:<line>`.
- Translation state markers: `#, fuzzy` (needs review), many empty `msgstr ""` entries (untranslated).
- Obsolete entries at end use `#~ msgid/msgstr` (historical strings kept by gettext tooling).
- Heavy use of roff/procps macro tokens in strings (`\*(PU`, `\*(SA`, `\*(CI`, etc.) and inline key notation (`B<...>`, `E<lt>...E<gt>`), which must remain structurally valid.
- Documents key config paths/behavior for `top`:
  - Personal rcfile under XDG or legacy dotfile pattern.
  - System defaults file `topdefaultrc` in `/etc/`.
  - Restriction file `toprc` in `/etc/` (secure mode + delay).

**Dependencies**
- GNU gettext workflow (`msgmerge`, `msgfmt`, translators/editors) and manpage generation pipeline in procps.
- Upstream `top.1` source text; line references imply tight coupling to upstream content revisions.
- Roff formatting expectations: escaped macros and markup tokens must survive translation unchanged.

**Integration role**
- Provides localized `top(1)` manual text for pt_BR users, including:
  - CPU/memory/task field semantics.
  - Interactive command behavior (`f/F`, `o/O`, `S`, `V/v`, `Y`, `Z`, etc.).
  - Advanced features (alternate display mode, filtering/searching, inspect entries, secure restrictions).
- If entries are missing/fuzzy, output likely falls back to English or mixed-language man content.

**Risks**
- Coverage gap: large number of untranslated `msgstr ""` entries in this chunk.
- Quality risk: fuzzy/inaccurate translations present (example: `RUSER` line’s translation is semantically wrong).
- Format fragility: accidental edits to roff/gettext tokens can break rendering or semantic links in the manpage.
- Drift risk: upstream `top.1` changes can invalidate older translations and increase fuzzy/obsolete churn.

**Study notes**
- This chunk is operationally rich: it doubles as end-user behavior spec for `top`, not just prose.
- High-value review targets:
  - All `#, fuzzy` entries first.
  - Strings containing markup/macros and command key syntax.
  - Security/config sections (`/etc/toprc`, inspect `pipe/file` entries) where mistranslation can mislead admins.
- Since this is chunked view only, global PO metadata (headers/plural forms/catalog-wide consistency) is not assessable here.
