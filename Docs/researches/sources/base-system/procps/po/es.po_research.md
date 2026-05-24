# Research: sources/base-system/procps/po/es.po

Source group: `group-004374-78c3b93e9bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/es.po`

### Purpose
Spanish gettext catalog for `procps-ng` CLI tools. It localizes user-facing strings (usage/help text, diagnostics, headers, interactive prompts) across many binaries (`free`, `ps`, `top`, `vmstat`, `watch`, `w`, `kill`, `pgrep`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: procps-ng 4.0.4-rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2024-05-17`
  - `Language: es`, `charset=UTF-8`
- Core PO constructs:
  - `msgid` (source string) / `msgstr` (Spanish translation)
  - Source references (`#: src/...`) map each string to code locations.
  - Flags like `#, c-format` indicate format placeholders must be preserved.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` obsolete entries retained for history.
- Translation comments include hard constraints (max widths, alignment, behavior-coupled tokens like `ps --help` keywords, top’s `~1` style markers).

### Dependencies
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
- Tight coupling to procps source strings in many modules under `src/` and `local/`.
- Runtime output formatting constraints from terminal UIs (`top`, `slabtop`, `ps`, etc.).

### Integration role
- Part of i18n packaging for procps in the base system.
- Affects CLI UX, script-visible text, error diagnostics, and interactive help screens in Spanish locales.
- Some translations alter command parsing/help behavior (not just display), especially documented `ps` help tokens/abbreviations.

### Risks
- Multiple untranslated `msgstr ""` entries remain (new features/help lines).
- Numerous `fuzzy` entries suggest drift after POT updates.
- A few apparent mistranslations/typos/grammar issues may reduce clarity.
- Width/alignment-sensitive strings risk broken table layouts in `top/ps/slabtop`.
- `c-format` placeholder mismatches would be high-impact at runtime.
- Behavior-sensitive tokens (e.g., `ps` help keyword set) could break expectations if inconsistently translated.

### Study notes
- Prioritize cleanup in this order: empty `msgstr` -> `fuzzy` -> format/alignment validation.
- Run `msgfmt --check` and dedicated UI spot checks for `top`, `ps`, `free`, `watch`, `w`.
- Audit only strings with explicit width/length instructions before broad style edits.
- Reconcile header dates (`POT` 2026 vs `PO` revision 2024) as indicator of pending merge/update work.

