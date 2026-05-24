### `sources/base-system/procps/po-man/uk.po` (chunk 1/4)  

**Purpose**
- Ukrainian localization catalog for `procps-ng` man pages.
- Maps original English man-page strings (`msgid`) to Ukrainian translations (`msgstr`) for many tools (`free`, `kill`, `pgrep/pkill/pidwait`, `pidof`, `pmap`, `pwdx`, `skill/snice`, `slabtop`, `sysctl`, `sysctl.conf`, `tload`, `uptime`, `vmstat`, `w`, `watch`, `ps`).

**Important symbols / configuration**
- Standard PO structure: translator comments, `msgid`, `msgstr`, section markers from man macros (`TH`, `SH`, `TP`, plain text).
- Header metadata includes:
  - `Project-Id-Version: procps-ng-man-4.0.6rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2026-01-07`
  - `Language: uk`
  - `Plural-Forms: nplurals=3; ...`
- Markup/escape tokens that must stay intact: `B<...>`, `I<...>`, `E<...>`, `\[ ... ]`, backslash escapes.

**Dependencies**
- Depends on upstream manpage source templates referenced as `../man/*.1`, `../man/*.5`, `../man/*.8`, `../man/*.3`.
- Consumed by localization tooling for PO catalogs and manpage generation/install workflows.

**Integration role**
- Acts as the Ukrainian text layer for procps documentation in distro/base-system packaging.
- Tightly coupled to source man strings: any upstream msgid change invalidates old translations until refreshed.

**Risks**
- High breakage risk if formatting tokens/options are translated or altered (`-x`, `--system`, `B<...>` etc.).
- Semantic drift risk in operational docs (signals, `/proc` paths, exit codes, kernel-version notes).
- Translation quality inconsistencies can mislead users (there are signs of possible wording/term glitches in this chunk).
- This is only chunk 1/4, so completeness/consistency across full file is not yet verifiable.

**Study notes**
- Review per-manpage blocks using `#: ../man/...` anchors; treat each block as an independent doc unit.
- Validate “do-not-translate” technical tokens first, then language quality.
- Prioritize correctness in safety-relevant pages: `kill`, `pgrep/pkill`, `sysctl`, `ps`, `watch`.
- On next chunks, check for fuzzy/obsolete entries and cross-chunk terminology consistency (e.g., memory, process states, namespaces).
