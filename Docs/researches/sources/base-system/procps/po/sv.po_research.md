# Research: sources/base-system/procps/po/sv.po

Source group: `group-004381-e099f63b2939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/sv.po`

**Purpose**
- Swedish (`sv`) GNU gettext catalog for `procps-ng` (header shows `Project-Id-Version: procps-ng 4.0.6rc1`).
- Localizes CLI help, errors, status lines, headers, and interactive UI text across many procps tools (`free`, `ps`, `top`, `vmstat`, `watch`, `w`, `sysctl`, etc.).

**Important symbols / configuration**
- PO metadata controls catalog identity and lifecycle: `Language: sv`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
- `msgid`/`msgstr` pairs map original English strings to Swedish.
- `#, c-format` and `#, no-c-format` flags indicate formatting-sensitive entries with `%` placeholders that must remain structurally valid.
- Many entries include strict translator constraints in comments (max width, fixed-length headers, alignment requirements).
- Some translations affect behavior, not just text:
  - `ps` help trigger word (`msgid "help"`).
  - `ps --help` category keywords/abbreviations (`simple/s`, `list/l`, etc.).
  - `top` interactive help strings with control tokens (`~1`…`~8`) and key labels that should not be altered.

**Dependencies**
- Depends on gettext toolchain (`.po` source, compiled `.mo` at build/install time).
- Coupled to upstream source string keys referenced by `#:` paths/line hints (e.g., `src/ps/parser.c`, `src/top/top_nls.c`).
- Runtime dependency on locale selection (`sv`) in procps programs.

**Integration role**
- Acts as a shared localization layer for a large multi-binary suite; one catalog serves multiple executables and UI modes (batch, interactive, diagnostics).
- Ensures Swedish users receive localized help/errors while preserving command semantics and formatting contracts.

**Risks**
- Placeholder/order mismatches in `c-format` entries can cause runtime formatting issues.
- Length/alignment constraints are easy to break in narrow TTY displays (`top`, `vmstat`, column headers), causing truncation or visual corruption.
- Behavior-coupled translations (help keywords/abbreviations, interactive tokens) can break parsing/help routing if changed incorrectly.
- At least one large help block (`src/top/top_nls.c` usage text) appears untranslated (`msgstr ""`), indicating partial localization coverage.
- Minor linguistic typos/inconsistencies are present; mostly quality risk, but in key-sensitive strings they could become functional risk.

**Study notes**
- When reviewing or updating this file, prioritize:
  - `c-format` placeholder parity.
  - Translator-note constraints (length, key names, token preservation).
  - Behavior-sensitive `ps` and `top` entries first.
- Good follow-up checks: `msgfmt --check` validation and UI spot checks in `sv_SE.UTF-8` for `top`, `ps --help`, and narrow terminal widths.

