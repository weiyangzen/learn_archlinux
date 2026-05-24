# Research: sources/base-system/procps/po-man/sv.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/po-man/sv.po`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/po-man/sv.po/chunk-c2ebcbf34149-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/procps/po-man/sv.po/chunk-c2ebcbf34149-00002-of-00003_research.md` |
| 3 | 524288-605449 | `Docs/researches/chunks/sources/base-system/procps/po-man/sv.po/chunk-c2ebcbf34149-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c2ebcbf34149-00001-of-00003`

## `sources/base-system/procps/po-man/sv.po` (chunk 1/3)

### Purpose
Swedish gettext catalog for `procps-ng` man pages. It localizes manpage strings (`msgid` → `msgstr`) for core procps tools (`free`, `kill`, `pgrep/pkill/pidwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, and a large portion of `ps`).

### Important symbols / configuration
- PO metadata header:
  - `Project-Id-Version: procps-ng-man 4.0.6rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2026-01-17`
  - `Language: sv`, translator/team fields.
- Source linkage via comments like `#: ../man/free.1:14` ties each translation to exact man source locations.
- Roff/man markup is embedded in strings and must remain intact:
  - Examples: `B<...>`, `I<...>`, `E<lt>...E<gt>`, escapes and table macros.
- Structure markers (`#. type:`, `#, no-wrap`) affect formatting behavior and should be preserved during edits.

### Dependencies
- GNU gettext toolchain and PO/MO processing.
- Upstream procps man sources under `../man/*.1`, `*.5`, `*.8`.
- Manpage/troff macro conventions; translation correctness depends on preserving markup semantics.

### Integration role
This file is the Swedish localization layer in procps manpage build/distribution flow. It does not change runtime behavior of tools, but directly affects Swedish CLI documentation quality, correctness, and usability.

### Risks
- Markup corruption risk: changing/removing troff escapes or `B<>/I<>` wrappers can break rendered manpages.
- Drift risk vs upstream English `msgid` updates; stale translations can silently become outdated.
- Terminology consistency risk across many commands/options in one file.
- Observable language-quality issues (typos/grammar inconsistencies) indicate QA debt that can reduce trust.
- Chunk ends mid-entry (`ps` specifier section), so semantic review is partial in this slice.

### Study notes
- This chunk is broad but still only part 1/3; it covers file header plus many full manpages and enters deep `ps` format-specifier tables.
- High-value review strategy for later chunks:
  1. Validate markup-preservation first.
  2. Compare option/flag semantics line-by-line for `kill/pgrep/sysctl/watch/ps`.
  3. Run localized manpage rendering checks to catch wrapping/table/macro regressions.

### Chunk 2: `chunk-c2ebcbf34149-00002-of-00003`

## `sources/base-system/procps/po-man/sv.po` (chunk `c2ebcbf34149-00002-of-00003`)

### Purpose
This chunk is Swedish (`sv`) localization data for procps-ng manpages, mainly:
- `ps(1)` field glossary + environment/personality/standards/history sections
- Start of `top(1)` (macros, overview, CLI options, display/fields/interactive commands, filtering)

It maps English `msgid` strings to Swedish `msgstr` via gettext PO format.

### Important symbols/configuration
- PO structure: translator comments/refs (`#: ../man/ps.1:...`, `#: ../man/top.1:...`), `msgid`/`msgstr`, `#, no-wrap`.
- Heavy use of roff/groff markup that must be preserved:
  - Font macros: `B<...>`, `I<...>`
  - Escapes/macros: `\\*(WE`, `\\*(SA`, `\\[oq]`, `\\[cq]`, `\\[em]`, etc.
- Table-like content and option docs are embedded as plain translated strings; correctness depends on exact markup retention.
- `top(1)` defines many reusable string macros (`.ds Em`, `.ds WE`, `.ds WX`, etc.) that translations reference later.

### Dependencies
- Upstream man sources: `../man/ps.1`, `../man/top.1`.
- gettext toolchain (`msgfmt`, PO merge/update flow).
- man rendering stack (groff/man-db), since many strings contain direct roff syntax.

### Integration role
This file is a documentation-localization artifact: it does not change procps runtime behavior, but directly affects Swedish manpage output quality/readability and correctness of option/field explanations for `ps` and `top`.

### Risks observed in this chunk
- **Terminology drift/inconsistency** in translated field labels/acronyms (examples like altered abbreviations for canonical headers), which can mislead users cross-referencing real `ps/top` output.
- **Numerous typos and malformed Swedish** (spelling/grammar), reducing documentation reliability.
- **Potential markup fragility**: translations include dense roff escapes; small mistakes can break formatting or cross-references.
- **Chunk is truncated mid-entry** at the end, so full integrity of surrounding PO entries cannot be confirmed from this slice alone.

### Study notes
- Validate syntax and placeholders with strict checks (`msgfmt --check --check-format`).
- Render-test `man ps` / `man top` in Swedish locale to catch roff/layout regressions.
- Prioritize QA on:
  - field-name/alias rows (`ps`/`top` columns),
  - option semantics (`-u/-U/-p`, scaling toggles, filtering syntax),
  - macro/escape preservation in long command reference blocks.

### Chunk 3: `chunk-c2ebcbf34149-00003-of-00003`

## `sources/base-system/procps/po-man/sv.po` (chunk `00003/00003`)  

### Purpose
This chunk is the tail of the Swedish gettext catalog for procps manpages (`po-man`).  
It localizes:
- `top(1)` (sections on filtering examples, config files, inspect entries, env vars, “stupid tricks”, bugs/see also)
- `procps(3)` generic libproc2 API
- `procps_misc(3)` misc `/proc` API
- `procps_pids(3)` process enumeration API

### Important symbols/configuration in this chunk
- PO structure: `msgid` (source English), `msgstr` (Swedish), refs like `#: ../man/top.1:...`, and `#, no-wrap`.
- `top(1)` config/env semantics translated here:
  - personal rc path logic (`$XDG_CONFIG_HOME`, `$HOME/.config`, legacy dotfile naming)
  - system files `/etc/topdefaultrc`, `/etc/toprc`
  - secure-mode restrictions (`k`, `r`, `d/s`)
  - env var `LIBPROC_HIDE_KERNEL`
  - inspect-entry schema (`file|pipe`, tab-separated 3 fields, `%d` PID formatting)
- libproc2 API identifiers documented in translated manpages:
  - generic: `procps_new/ref/unref/get/select/reap/sort`
  - misc: `procps_cpu_count`, `procps_hertz_get`, `procps_uptime*`, namespace helpers, mask-name resolvers
  - pids: `procps_pids_new/get/reap/select/sort/reset`, `fatal_proc_unmounted`
  - debug hook: `-DXTRA_PROCPS_DEBUG`, `libproc2/xtra-procps-debug.h`

### Dependencies and integration role
- Depends on gettext PO processing and procps manpage build pipeline (`po4a`/gettext-style extraction flow).
- Tightly coupled to roff/man macro text (`\[oq]`, `\*(We`, `E<gt>`, etc.); translator must preserve escape/macro tokens.
- Integration role: this file is the Swedish localization source that feeds installed/manpackaged Swedish docs for procps/libproc2.

### Risks observed in this chunk
- Token/escape fragility: any altered roff/gettext placeholders (`%d`, `\et`, `E<gt>`, macro markers) can corrupt rendered manpages.
- Apparent translation-quality/typo issues (spelling/grammar inconsistencies) and at least one suspicious malformed escape (`\\{oq]`), plus some garbled text fragments; these can degrade readability or formatting.
- Because this is the final chunk, regressions here impact high-value reference docs (API usage, caveats, debug guidance), increasing user misconfiguration risk.

### Study notes
- Treat this file as documentation-localization data, not executable code.
- For review, focus on:
  1. placeholder fidelity (`%d`, tabs, redirection tokens),
  2. roff escape integrity,
  3. path/env var exactness,
  4. consistency of API symbol names vs upstream English `msgid`.
- Especially verify entries with command examples and rcfile syntax, since minor character mistakes can change meaning.
