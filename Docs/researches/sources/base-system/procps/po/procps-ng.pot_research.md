# Research: sources/base-system/procps/po/procps-ng.pot

Source group: `group-004378-66bb502487d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/po/pl.po`
**Purpose:** Polish localization catalog for `procps-ng` CLI tools (`ps`, `top`, `free`, `vmstat`, `watch`, etc.), mapping English `msgid` to Polish `msgstr`.

**Important symbols/config:**
- PO header metadata is filled (`Project-Id-Version: procps-ng-4.0.6rc1`, `POT-Creation-Date: 2026-01-06`, `PO-Revision-Date: 2026-01-07`, translator/team fields).
- Uses gettext flags like `c-format`/`no-c-format`; many entries include strict translator hints (max widths, alignment, exact lengths, no trailing newline, preserved key tokens).
- Contains behavior-coupled strings (not just UI text), e.g. `help`, `simple/list/output/...` abbreviations for `ps --help` parsing, and `top` control markup (`~1`..`~8`).

**Dependencies:** GNU gettext tooling and procps source references (`#: src/...`) generated from C files; correctness depends on libc `printf` format compatibility and runtime locale loading.

**Integration role:** Language pack consumed at build/install time (compiled to `.mo`) so procps binaries show Polish help/errors/prompts while keeping option semantics and interactive key docs intact.

**Risks:**
- Format/token integrity risk: `%` placeholders, escaped sequences, and newline rules must match source exactly.
- Behavior risk: mistranslating parser-sensitive strings can alter command behavior (`ps --help` selector words/shortcuts).
- UI constraint risk: many `top`/`vmstat` headers have strict width limits; overflow truncates or misaligns TUI output.
- Observed consistency risk: a few entries appear potentially inconsistent/typo-prone (e.g., one large `top` help block left empty; possible option-label mismatch in one `watch` help line), worth targeted QA.

**Study notes:**
- Validate with `msgfmt --check --check-format`.
- Diff against POT after updates (`msgmerge`) and re-check all behavior-coupled entries first.
- Prioritize testing interactive `top` help screens and `ps --help` subtopic routing in Polish locale.

---

## `sources/base-system/procps/po/procps-ng.pot`
**Purpose:** Canonical gettext template (English source strings) for all translatable procps-ng messages; foundation for all language `.po` files.

**Important symbols/config:**
- Template header is generic (`PACKAGE VERSION`, placeholder translator fields) and marked `#, fuzzy` (expected for template scaffolding).
- Every `msgid` has empty `msgstr`, with source file/line mapping and translator notes.
- Contains extensive constraints and “do not translate blindly” guidance for:
  - `c-format` specifiers,
  - `top` escape markup (`~N`),
  - fixed-length headers/abbreviations,
  - strings that influence parsing/behavior.

**Dependencies:** Generated from procps C sources via gettext extraction workflow; consumed by `msginit/msgmerge` to maintain language catalogs.

**Integration role:** Single source of truth for localization drift control; updates here propagate to all locales and define what translators must cover.

**Risks:**
- Any source-string churn in POT can invalidate existing translations or break format compatibility.
- Long interactive `top` blocks are high-risk due to strict layout and special token handling.
- Behavior-sensitive strings (especially `ps` help selector words/shortcuts) are easy to mistranslate without understanding parser coupling.

**Study notes:**
- Treat POT comments as part of the interface contract, not optional guidance.
- For research/maintenance, categorize entries into: pure UI text vs parser-/layout-sensitive strings before translation review.
- Track POT date/version deltas closely; even small text edits can require broad locale regression checks.

