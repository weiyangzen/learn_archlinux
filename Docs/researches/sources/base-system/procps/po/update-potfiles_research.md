# Research: sources/base-system/procps/po/update-potfiles

Source group: `group-004382-cefb9b2ea5e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/procps/po/uk.po`

**Purpose**
- Ukrainian gettext catalog for `procps-ng` CLI/tools (`free`, `ps`, `top`, `vmstat`, `watch`, etc.).
- Maps English `msgid` strings from source to Ukrainian `msgstr` for localized help, errors, headers, and interactive UI text.

**Important symbols/configuration**
- PO header metadata is current and explicit:
  - `Project-Id-Version: procps-ng-4.0.6rc1`
  - `POT-Creation-Date: 2026-01-06`
  - `PO-Revision-Date: 2026-01-07`
  - `Language: uk`
  - `Plural-Forms: nplurals=3; ...` (critical for correct Ukrainian pluralization logic).
- Source references (`#: src/...`) tie each translation to C files and line origins.
- Contains translator hints about width/length/alignment constraints (not cosmetic only; affects TUI readability and in some cases parser behavior).
- Includes many `c-format` entries; placeholder order/arity correctness is required.
- Some entries intentionally keep English tokens (`help`, `simple`, `list`, etc.) in `ps` help-keyword logic, consistent with comments saying translation can affect behavior.
- At least one untranslated entry remains (`msgstr ""` for a long `top` usage block), which implies fallback to English at runtime for that string.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, `xgettext`) and locale loading at runtime.
- Tight coupling to source string stability in procps C modules.
- Runtime consumers include both simple CLI output and `top` interactive screens with formatting constraints.

**Integration role**
- Part of `po/` localization pipeline, compiled into `.mo` and loaded when locale is Ukrainian.
- Acts as user-facing contract for diagnostics/help across the procps utility suite.
- Also encodes behavior-sensitive words for `ps --help` subtopics and `top` key-help screens.

**Risks**
- Format-string mismatch risk in `c-format` messages can cause runtime issues or broken output.
- Width-constrained headers in `top`/`slabtop`/`vmstat` may truncate or misalign if translations drift.
- Behavior-coupled tokens in `ps` help translation are fragile if changed without understanding parser expectations.
- Large file size increases merge-conflict and regression risk during upstream string churn.
- Presence of untranslated strings may produce mixed-language UX.

**Study notes**
- Prioritize checking:
  - `msgfmt --check-format` results,
  - behavior-sensitive `ps` help keywords,
  - `top` interactive pages with escape markers (`~1`, `~2`, ...),
  - constrained-width headers and units.
- Obsolete (`#~`) entries are retained for history; not active in runtime catalogs but useful for translation drift review.

---

## FILE: `sources/base-system/procps/po/update-potfiles`

**Purpose**
- Regenerates `po/POTFILES.in` from repository `.c` files for gettext extraction scope.

**Important symbols/configuration**
- Shebang: `#!/bin/sh`.
- Guard: requires execution from repo top-level by checking `po/Makevars`.
- Pipeline:
  - `find . -name '*.c' | sort | sed ... > po/POTFILES.in`
  - strips leading `./`
  - excludes paths matching `^contrib` and `^procps-ng`
- Appends `local/c.h` manually after generated list.

**Dependencies**
- POSIX shell plus `find`, `sort`, `sed`, `echo`.
- Depends on repository layout conventions (`po/Makevars`, `local/c.h`, excluded directory names).

**Integration role**
- Maintainer utility script for keeping gettext source-file manifest synchronized with C sources.
- Ensures translation template generation includes all relevant C files plus non-`.c` local header strings (`local/c.h`).

**Risks**
- No `set -e`; partial failures in pipeline could silently produce incomplete `POTFILES.in`.
- Exclusion patterns are path-prefix based; directory renames can unintentionally change extraction coverage.
- Only scans `*.c` + manual `local/c.h`; translatable strings in other extensions require explicit handling.
- Script overwrites `po/POTFILES.in` each run (expected, but destructive to manual edits).

**Study notes**
- Practical check after run: diff `po/POTFILES.in` and verify expected additions/removals.
- If project adds translatable `.h`/`.cpp`/generated files, this script needs extension, not just translator updates.

