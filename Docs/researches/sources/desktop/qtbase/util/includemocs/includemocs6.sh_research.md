# Research: sources/desktop/qtbase/util/includemocs/includemocs6.sh

Source group: `group-017469-7ee9a67eaaf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/includemocs/includemocs.pl`

- **Purpose:** Post-processes qmake-generated Makefiles, maps generated `moc_*.cpp` files to likely source `.cpp` hosts, and injects `#include "moc_*.cpp"` into those source files.
- **Important symbols/configuration:**
  - `MAKEFILE:` loop label: processes each Makefile argument independently.
  - Parses `# Project: ...` to derive `srcdir`; skips projects with `# Template: subdirs`.
  - Extracts `SOURCES = ...` (with line continuation handling) and splits into:
    - `@mocs`: entries matching `\.moc/(moc_.*\.cpp)`
    - `@sources`: regular source entries (ignores `.^rcc` / `.^uic` artifacts)
  - Candidate resolution logic strips `moc_` and extension, then tries basename and basename without `_p`.
  - Insertion strategy:
    1. Prefer inserting next to existing moc include.
    2. Otherwise insert near end, before trailing `#endif` block.
- **Dependencies:** Perl core features (`strict`, regex, file IO), Makefile comment conventions from qmake output, writable source tree.
- **Integration role:** Legacy Qt build utility for keeping moc includes colocated in source files instead of relying solely on separate moc compilation units.
- **Risks/limitations:**
  - Not idempotent: no duplicate-include check before writing.
  - Fragile parsing of `SOURCES` continuation (captures first token per continued line).
  - Heuristic host-file matching may pick wrong file when names collide.
  - Assumes `$ENV{PWD}` and parsed `srcdir` are valid; hard-fails otherwise.
  - Rewrites files in place without backup/atomic temp file.
- **Study notes:** Compare this qmake-era approach with Qt6/CMake flow (`mocs_compilation.cpp`) to understand why the newer shell script exists.

## `sources/desktop/qtbase/util/includemocs/includemocs6.sh`

- **Purpose:** Qt6-era helper that reads a `mocs_compilation.cpp`, finds each referenced `moc_*.cpp`, locates a corresponding source file, and injects `#include "moc_*.cpp"` after `QT_END_NAMESPACE` (or appends if missing).
- **Important symbols/configuration:**
  - `VERBOSE`, `CONTINUE_ON_FAILURE` control logging and failure behavior.
  - CLI contract: `includemocs6.sh <srcdir> <builddir> <mocs_compilation_file>`.
  - MOC name normalization:
    - `moc_*_p_p.cpp` -> tries `foo_p_p.cpp`, `foo_p.cpp`, `foo.cpp`
    - `moc_*_p.cpp` -> tries `foo_p.cpp`, `foo.cpp`
    - `moc_*.cpp` -> tries `foo.cpp`
  - Placement logic:
    - If `QT_END_NAMESPACE` exists as exact line, `sed` inserts include after first occurrence.
    - Else appends include and warns for manual review.
- **Dependencies:** Bash, `grep`, `cut`, `find`, `sed`; assumes Unix-like tool behavior and writable sources.
- **Integration role:** CMake/Qt6-compatible successor to the Perl utility, driven by the generated moc aggregation file instead of Makefile `SOURCES`.
- **Risks/limitations:**
  - Only searches for `.cpp` hosts (explicitly not `.cc/.cxx`).
  - `find` may return multiple matches; assignment to `CPPFILE` is ambiguous.
  - Not idempotent: no guard against re-inserting existing include.
  - `sed -i` behavior can vary slightly across platforms.
  - Include extraction assumes specific include-line shape in `mocs_compilation.cpp`.
- **Study notes:** Key behavior difference vs. Perl version is input source (`mocs_compilation.cpp` vs Makefile parsing) and stricter namespace-anchor insertion policy (`QT_END_NAMESPACE`).

