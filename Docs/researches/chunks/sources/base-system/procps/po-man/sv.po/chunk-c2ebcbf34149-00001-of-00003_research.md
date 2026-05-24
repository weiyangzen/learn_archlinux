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
