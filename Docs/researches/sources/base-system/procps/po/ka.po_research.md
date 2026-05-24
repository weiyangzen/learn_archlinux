# Research: sources/base-system/procps/po/ka.po

Source group: `group-004376-6f874187c5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/ka.po`

### Purpose
Georgian (`ka`) gettext catalog for `procps-ng` CLI tools (`ps`, `top`, `free`, `vmstat`, `watch`, `sysctl`, etc.). It localizes user-facing help text, errors, column headers, and interactive prompts.

### Important symbols / configuration
- Header metadata defines locale behavior:
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-01-06`, but `PO-Revision-Date: 2023-08-20` (catalog lag vs template).
- Many entries are marked `#, c-format`; format specifiers (`%s`, `%d`, `%lu`, etc.) must stay exact.
- Behavior-sensitive translation tokens are present in `ps` help/personality strings (e.g., `"help"`, `"simple"/"s"`, `"list"/"l"`). Comments explicitly warn these alter runtime parsing/behavior.
- Width/alignment-constrained strings exist (notably `top_nls.c`, `free.c`, `slabtop.c`) and are important for TUI layout.

### Dependencies
- GNU gettext toolchain (`msgfmt`, runtime i18n loading by `procps-ng` binaries).
- Tight coupling to source string keys referenced by file/line comments (e.g., `src/ps/*`, `src/top/top_nls.c`).
- Runtime terminal/UI rendering constraints from `top`/`ps`/`w`.

### Integration role
- Ships as part of procps locale assets; selected when `LANG/LC_MESSAGES` is Georgian.
- Affects diagnostics, option help, and interactive UX across multiple commands, including script-visible outputs in some modes.

### Risks
- Multiple untranslated entries (`msgstr ""`) and `#, fuzzy` markers indicate incomplete/possibly stale localization.
- Some translations appear semantically mismatched (likely copied from unrelated strings), which can mislead users.
- Behavior-coupled tokens and abbreviations can break option/help routing if changed incorrectly.
- TUI width-sensitive strings can cause truncation/misalignment in `top` and other formatted outputs.
- `c-format` placeholder mismatches would cause runtime format issues or crashes.

### Study notes
- Prioritize QA on:
  - `fuzzy` + empty `msgstr` entries.
  - `ps` help keyword/abbreviation mappings with behavioral notes.
  - `top_nls` constrained headers/prompts and escape-sequence-bearing help text (`~1` etc.).
  - `c-format` validation (`msgfmt --check-format`) and plural-form correctness.
- Compare against current POT to quantify drift and missing keys before functional translation review.

