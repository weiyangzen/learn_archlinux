# Research: sources/base-system/procps/po/pt_BR.po

Source group: `group-004379-9f206142b866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/procps/po/pt_BR.po](/home/sansha/Github/learn_archlinux/sources/base-system/procps/po/pt_BR.po)

- **Purpose**: Brazilian Portuguese gettext catalog for `procps-ng` user-facing strings (help text, errors, headers) across tools like `free`, `pgrep/pkill`, `ps`, `top`, `vmstat`, `watch`, `w`, `sysctl`, etc.
- **Important symbols/config**:
  - PO metadata is internally inconsistent/stale: `POT-Creation-Date: 2026-01-06` but `PO-Revision-Date: 2021-02-02`.
  - `Plural-Forms: nplurals=2; plural=(n > 1)` defines pt_BR plural handling.
  - Many entries are marked `#, fuzzy` and several `msgstr ""` are untranslated, indicating partial merge from newer POT.
  - Numerous `#, c-format` entries require strict placeholder preservation (`%s`, `%d`, `%lu`, etc.).
  - Several translation comments explicitly say wording affects runtime behavior (`ps --help` keywords like `help/simple/list/...`) and width/alignment constraints (top/slabtop headers).
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, PO merge/update flow).
  - Direct coupling to source message IDs referenced by `#: src/...` and `local/...` line tags.
  - Runtime output formatting constraints from terminal UIs (`top`, `ps`, `vmstat`, `slabtop`) and escape sequences (`~1`, `~2`, etc.).
- **Integration role**:
  - This file is locale data consumed at build/install time for `pt_BR`; it does not change core logic but changes CLI UX, diagnostics, and interactive help text.
  - It is broad-impact because one catalog covers many procps binaries.
- **Risks**:
  - Stale + fuzzy strings can cause mixed-language output and low translation quality.
  - Behavior-sensitive tokens (notably `ps` help command words/abbreviations) can break command parsing/help routing if altered incorrectly.
  - Formatting regressions are likely if translators break specifiers, alignment hints, or special escape tokens in `top` help pages.
  - Some mistranslations are semantically risky (e.g., confusing option descriptions, wrong short-option letters in translated text).
- **Study notes**:
  - Prioritize review of `fuzzy` and empty `msgstr` entries introduced after 2021.
  - Validate with `msgfmt --check-format` and placeholder audits before packaging.
  - Re-verify behavior-coupled `ps` help tokens and fixed-width/escape-heavy `top` strings first; these are highest regression surface.


