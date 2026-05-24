# Research: sources/base-system/zstd/contrib/gen_html/gen-zstd-manual.sh

Source group: `group-009562-8b2a2482fd68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/contrib/gen_html/.gitignore`
- **Purpose**: Keeps generated/manual build artifacts out of version control.
- **Important entries**: `gen_html` (compiled tool), `zstd_manual.html` (generated manual output).
- **Dependencies/assumptions**: Assumes default artifact names from local `Makefile` and script usage.
- **Integration role**: Prevents noise in `contrib/gen_html` during manual regeneration workflows.
- **Risks**: On Windows, binary may be `gen_html.exe`; this ignore file does not explicitly list it.
- **Study notes**: Minimal, artifact-focused ignore; tightly coupled to this directory’s build outputs.

## `sources/base-system/zstd/contrib/gen_html/Makefile`
- **Purpose**: Builds `gen_html` and regenerates `../../doc/zstd_manual.html` from `../../lib/zstd.h`.
- **Important symbols/config**:
  - `CXXFLAGS` includes aggressive warnings and optional `MOREFLAGS`.
  - `ZSTDAPI`, `ZSTDMANUAL` define input/output paths.
  - `LIBVER_*_SCRIPT` extracts version macros from `zstd.h` via `sed`; `LIBVER` assembled as `major.minor.patch`.
  - `EXT` adds `.exe` when `OS` matches `Windows%`.
  - Targets: `default`→`gen_html`, `all`/`manual`→manual generation, `clean`.
- **Dependencies**: Requires `CXX`, `sed`, and relative tree structure under `../../lib` and `../../doc`.
- **Integration role**: Canonical automation entrypoint for keeping the checked-in zstd manual synchronized with header/API changes.
- **Risks**:
  - Version extraction is text-pattern brittle (macro naming/format changes break it).
  - Path assumptions fail if run outside expected repo layout.
  - `clean` removes only `gen_html$(EXT)`, not generated HTML.
- **Study notes**: `$(ZSTDMANUAL)` rule prints explicit intent (“Update zstd manual in /doc”), signaling this directory is a doc-generation helper, not core library build logic.

## `sources/base-system/zstd/contrib/gen_html/README.md`
- **Purpose**: Documents parser conventions and usage for `gen_html`.
- **Important symbols/config**:
  - Defines meaning of comment prefixes: `/*!`, `/**`, `/*-`, `/*=`, `/**=`, and ignored `/*X`.
  - Notes special handling: remove `ZSTDLIB_API`, include `typedef` blocks, handle `/**<`/`/*!<`.
  - CLI contract: `gen_html [zstd_version] [input_file] [output_html]`.
- **Dependencies**: Depends on source comments in `zstd.h` following documented structure.
- **Integration role**: Human contract between zstd header-comment style and generated manual formatting.
- **Risks**: Example uses `gen_html.exe`; platform-specific wording may confuse non-Windows readers.
- **Study notes**: This is effectively the parser spec; when output looks wrong, first compare offending header comments against these marker rules.

## `sources/base-system/zstd/contrib/gen_html/gen-zstd-manual.sh`
- **Purpose**: Small shell wrapper to generate `zstd_manual.html` with auto-detected version.
- **Important symbols/config**:
  - `LIBVER_*_SCRIPT` extracted from `../../lib/zstd.h` via `sed`.
  - `LIBVER_SCRIPT` composed and echoed as `ZSTD_VERSION=...`.
  - Executes `./gen_html $LIBVER_SCRIPT ../../lib/zstd.h ./zstd_manual.html`.
- **Dependencies**: Requires built `./gen_html`, `sed`, and expected relative paths.
- **Integration role**: Convenience path for local/manual regeneration independent of `make manual`.
- **Risks**:
  - Duplicates version-extraction logic from `Makefile` (maintenance drift risk).
  - No strict error handling (`set -e` absent); failures may cascade with partial output.
- **Study notes**: Script assumes current working directory is `contrib/gen_html`; callers must `cd` correctly.

## `sources/base-system/zstd/contrib/gen_html/gen_html.cpp`
- **Purpose**: Parses `zstd.h` comments/declarations and emits a single-page HTML API manual with chapter TOC.
- **Important symbols/config**:
  - `trim`, `get_lines`, `print_line` are core helpers.
  - Comment marker dispatch in `main`:
    - `/*!` => declaration + comment paragraph.
    - `/*=` / `/**=` => `<h3>` plus following declarations until blank line.
    - `/**` / `/*-` => chapter `<h2>` entries added to TOC.
    - `/**<` / `/*!<` => bold declaration formatting.
  - `ZSTDLIB_API` stripping for readability.
  - Tracks chapter anchors via `chapters` vector and `chapter` counter.
- **Dependencies**: C++ standard library only; behavior depends on exact textual conventions in `zstd.h`.
- **Integration role**: Core implementation behind both `Makefile` and shell script manual-generation workflows.
- **Risks**:
  - Parser is heuristic/string-based, not syntax-aware; fragile to formatting changes.
  - Uses many `substr` calls without robust length guards; malformed/short lines can risk exceptions.
  - No HTML escaping for extracted content; unusual characters in comments/signatures could render incorrectly.
  - `trim_comments()` is defined but unused (dead code/maintenance smell).
  - Writes `charset=ISO-8859-1`; potential mismatch if header comments include non-Latin-1 text.
- **Study notes**:
  - This tool is deterministic and simple, optimized for zstd’s established header style.
  - When extending behavior, safest path is adding explicit marker rules rather than broadening implicit parsing heuristics.

