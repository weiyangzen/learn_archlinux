# Research: sources/base-system/procps/po/vi.po

Source group: `group-004383-120426944574`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/vi.po`

### Purpose
Vietnamese gettext catalog for `procps-ng` user-facing text. It localizes help, errors, headers, and interactive prompts across many tools (`free`, `ps`, `top`, `vmstat`, `watch`, `w`, `sysctl`, etc.).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: procps-ng 3.3.10-rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2014-09-13` (very old vs POT date)
  - `Language: vi`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation state markers:
  - `#, fuzzy` indicates uncertain/outdated translations needing review.
  - Empty `msgstr ""` indicates untranslated strings.
  - `#, c-format` / `#, no-c-format` require format/placeholder safety.
  - `#~` marks obsolete historical entries.
- Special behavior-sensitive strings:
  - `ps` help keywords/abbreviations (`help`, `simple/s`, `list/l`, etc.) explicitly affect runtime help parsing.
  - `top` help pages include `~<digit>` style escape tokens and strict layout notes; these are not pure prose and must preserve control semantics.
  - Multiple “max width/length” translator hints for headers and columns.

### Dependencies
- GNU gettext PO workflow (`msgid`/`msgstr`, flags, extraction from source refs).
- Tight coupling to procps-ng source message keys referenced via `#:` paths (e.g., `src/top/top_nls.c`, `src/ps/parser.c`).
- Runtime formatting dependencies on libc `printf`-style placeholders and terminal-width expectations.

### Integration role
- Loaded when Vietnamese locale is active; defines CLI UX quality and clarity for core system monitoring/process tools.
- Impacts both non-interactive outputs (errors, usage text) and interactive TUIs (`top`), including instructional and status messages.
- Serves as one locale component in procps-ng i18n packaging and release pipeline.

### Risks
- **Staleness risk:** Header dates show a large gap; many new options/messages appear fuzzy or untranslated.
- **Functional risk:** Mis-translating behavior-coupled tokens (help keywords, abbreviations, `~N` control markers, format placeholders) can break parsing, navigation hints, or output rendering.
- **Usability risk:** Truncation/misalignment in constrained headers (`top`, `vmstat`, `slabtop`) if translator hints are ignored.
- **Quality risk:** Inconsistent terminology across tools (`PID/TID`, memory units, namespaces) may confuse operators.

### Study notes
- Prioritize audit of:
  - All `fuzzy` and empty `msgstr` entries.
  - `c-format` entries for placeholder/order correctness.
  - Behavior-sensitive sections (`src/ps/help.c`, `src/ps/global.c`, `src/top/top_nls.c`).
- Validate with locale-enabled runtime smoke tests (`LANG=vi_VN.UTF-8`) for `ps --help`, `top -h`, `free --help`, `vmstat --help`, `watch --help`.
- Keep terminology/style consistent and preserve strict translator constraints embedded in comments.

