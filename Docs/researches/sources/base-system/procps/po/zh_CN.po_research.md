# Research: sources/base-system/procps/po/zh_CN.po

Source group: `group-004384-6964de70c488`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/zh_CN.po`

### Purpose
Chinese (Simplified) localization catalog for `procps-ng` user-facing text across many tools (`free`, `ps`, `top`, `vmstat`, `watch`, `w`, `sysctl`, etc.). It maps English `msgid` strings to zh_CN `msgstr` translations, including help text, errors, headers, and interactive prompts.

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: procps-ng 4.0.6rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2026-01-07`
  - `Language: zh_CN`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
- Format-sensitive flags:
  - `#, c-format` and `#, no-c-format` entries require placeholder/signature fidelity.
- Behavior-coupled translation keys:
  - `ps` help selector words (`help`, `simple/s`, `list/l`, etc.) explicitly affect runtime parsing behavior.
- `top` special markup strings include escape tokens like `~1`…`~8`; comments state they must be preserved/handled carefully.
- Obsolete historical entries are retained as `#~ msgid/msgstr` (not active at runtime).

### Dependencies
- GNU gettext toolchain/runtime locale loading (`.po` -> compiled `.mo`).
- Directly tied to source callsites listed by references (e.g., `src/ps/*`, `src/top/top_nls.c`, `src/vmstat.c`).
- Depends on formatting/width assumptions in terminal UIs (many comments specify max width/alignment).

### Integration Role
- Provides full zh_CN UX layer for procps utilities in this repository’s base-system sources.
- Acts as a cross-cutting locale asset shared by multiple binaries, not a single command.
- Supports both static CLI output and interactive TUI flows (especially `top`/`ps` help systems).

### Risks
- One visible untranslated entry: `src/top/top_nls.c:408` long `Usage/Options` block has empty `msgstr ""` (will fall back to English).
- High fragility around:
  - `%` placeholders, numeric specifiers, and argument ordering.
  - Special tokens (`~n`) and no-newline requirements in specific help pages.
  - Fixed-width headers and alignment-sensitive strings (risk of truncation/UI breakage).
- Behavior-risk strings in `ps` help keywords if translated inconsistently with parser expectations.
- Minor typo risk in translated text (e.g., “GLOB_TLIDE” appears to reflect source typo context).

### Study Notes
- Treat this file as both translation data and partial UI contract.
- When updating, validate with `msgfmt -c` and targeted runtime checks in `ps`/`top` interactive help screens.
- Prioritize review of:
  - empty/unfinished entries,
  - `c-format` correctness,
  - strings explicitly marked as behavior-affecting in comments,
  - width-constrained headers for `top`, `vmstat`, `w`, `slabtop`.

