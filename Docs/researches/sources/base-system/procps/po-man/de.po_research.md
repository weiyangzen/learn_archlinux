# Research: sources/base-system/procps/po-man/de.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/procps/po-man/de.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/procps/po-man/de.po/chunk-f5d49d004c28-00001-of-00002_research.md` |
| 2 | 262144-518751 | `Docs/researches/chunks/sources/base-system/procps/po-man/de.po/chunk-f5d49d004c28-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f5d49d004c28-00001-of-00002`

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

### Chunk 2: `chunk-f5d49d004c28-00002-of-00002`

## CHUNK Notes — `sources/base-system/procps/po-man/de.po` (bytes `262144-518751`)

### Purpose
This chunk is a German gettext catalog segment for procps-ng manpages, not executable code.  
It localizes large parts of:
- `ps(1)` field descriptions + environment/personality sections
- `top(1)` (major portion: overview, options, fields, interactive commands, files/config, filters, tricks)
- `procps(3)`, `procps_misc(3)`, `procps_pids(3)` API docs

### Important symbols / configuration surfaces
- PO structure: `msgid` (source text), `msgstr` (German translation), with source anchors like `#: ../man/top.1:...`.
- Formatting-critical flags/macros:
- `#, no-wrap`, `#, fuzzy`
- troff/man escapes: `B<>`, `I<>`, `E<lt>`, `\\[oq]`, `\\*(...)`, `\\et`
- Env/config knobs documented in text (user-facing behavior):
- `PS_PERSONALITY`, `CMD_ENV`, `LIBPROC_HIDE_KERNEL`, `PS_FORMAT`, `POSIXLY_CORRECT`
- top config files: personal/system `toprc`, `topdefaultrc`, secure restrictions file

### Dependencies and interfaces reflected
- Manpages describe runtime dependence on Linux `/proc` and scheduler/memory internals.
- API docs reference `libproc2` headers and linking with `-lproc2`.
- External conceptual deps include cgroups, namespaces, capabilities, signals, NUMA, and systemd-related process metadata (as documented behavior in `ps`/`top` fields).

### Integration role
This file feeds the localized manpage build pipeline (gettext + man source generation).  
It directly impacts German help/man output quality, CLI discoverability, and correctness of operational guidance for `ps/top` and libproc2 APIs.

### Risks observed in this chunk
- **Coverage gaps:** several untranslated entries (`msgstr ""`) remain, especially in `top(1)` content and some `ps` fields (e.g., OOM/OOMADJ text).
- **Fuzzy entries:** many `#, fuzzy` strings indicate potentially stale/inexact translations after upstream text changes.
- **Formatting fragility:** malformed spacing/escape composition appears in some lines (example patterns like merged tokens around `B<...>`), which can break rendered man formatting.
- **Terminology consistency risk:** mixed or awkward German terms across sections (e.g., scheduling/memory wording) may reduce clarity.
- **Potential section-number mismatch:** `msgid "9. BUGS"` maps to `msgstr "8. FEHLER"` in this snippet, which may be intentional legacy or a translation drift issue worth verification.

### Study notes
- Prioritize resolving `fuzzy` + empty `msgstr` entries in `top(1)` first (largest user-facing impact).
- Validate rendered output (`man -l` or build artifacts) to catch troff escape/spacing regressions, not just textual translation quality.
- Keep terminology uniform across `ps(1)` and `top(1)` for shared concepts (`RSS/PSS/USS`, namespaces, cgroups, scheduling classes).
- Cross-check API doc translations (`procps*.3`) against current header semantics to avoid drift between docs and library behavior.
