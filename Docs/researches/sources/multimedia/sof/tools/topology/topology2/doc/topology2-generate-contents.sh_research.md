# Research: sources/multimedia/sof/tools/topology/topology2/doc/topology2-generate-contents.sh

Source group: `group-026196-8beefb8d34c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/doc/CMakeLists.txt`
- **Purpose**: Defines a standalone CMake doc build for Topology2 sources, generating Doxygen HTML from `.conf` plus supplemental `.doxy` content.
- **Important symbols/config**
  - `project(SOF_TOPOLOGY2_DOC NONE)`: no language toolchain required.
  - `SOF_ROOT_SOURCE_DIRECTORY`, `top_srcdir`, `top_bindir`: drive template substitution and source discovery.
  - `configure_file(... sof.doxygen.in -> sof.doxygen)`: injects source/build paths into Doxygen config.
  - `file(GLOB_RECURSE topology2_sources "*.conf")`, `extra_sources "*.doxy"`: dynamic input set.
  - Custom outputs/targets:
    - `contents.doxy` via `topology2-generate-contents.sh`
    - `doc-contents` depends on `contents.doxy`
    - `doxygen/html/index.html` via `doxygen sof.doxygen`
    - `doc` target marked `ALL` to build docs by default.
- **Dependencies**
  - Runtime tools: `doxygen`, shell, Python filter (`topology2-filter.py`), content generator script.
  - File-level dependency graph is explicit in `DEPENDS`.
- **Integration role**: Orchestrator for the doc pipeline; binds generator script + filter + doxygen template into one reproducible build target.
- **Risks**
  - `GLOB_RECURSE` can miss regeneration edge cases in some CMake workflows.
  - Assumes `doxygen` exists in PATH.
  - Path-sensitive scripts can fail if run outside expected directory semantics.
- **Study notes**
  - Good entry point for understanding full doc flow.
  - Follow target chain: `doc` -> `index.html` -> `doc-contents` -> `contents.doxy`.

### `sources/multimedia/sof/tools/topology/topology2/doc/README`
- **Purpose**: Minimal operator instructions for building Topology2 docs locally.
- **Important symbols/config**
  - Build commands: `cmake -B build/` then `cmake --build build/ -v`.
  - Output location: `.../doc/build/doxygen/html`.
- **Dependencies**
  - Implicitly requires CMake and Doxygen/tool dependencies from CMakeLists.
- **Integration role**: Human-facing quickstart aligned with the CMake doc target.
- **Risks**
  - No prerequisites troubleshooting; failures depend on reading CMake/scripts.
- **Study notes**
  - Confirms intended invocation directory (`tools/topology/topology2/doc`).

### `sources/multimedia/sof/tools/topology/topology2/doc/sof.doxygen.in`
- **Purpose**: Doxygen template for converting Topology2 `.conf` sources (plus generated content) into navigable API-style docs.
- **Important symbols/config**
  - `INPUT`: top source dir, `doc/extra-contents/`, and generated `contents.doxy`.
  - `FILE_PATTERNS = *.conf,*.doxy`, `RECURSIVE = YES`.
  - `EXTENSION_MAPPING = conf=C,doxy=C`: treats config/doc files as C-like input.
  - `FILTER_PATTERNS = *.conf=@top_srcdir@/doc/topology2-filter.py`: central transformation hook.
  - `EXTRACT_ALL/STATIC = YES`, `WARN_LOGFILE = doxygen_warnings.txt`, `QUIET = YES`.
  - Output: HTML + XML; LaTeX/RTF/MAN disabled.
- **Dependencies**
  - Requires configured substitutions for `@top_srcdir@`/`@top_bindir@`.
  - Relies on Python filter semantics to produce parseable pseudo-C.
- **Integration role**: Contract between CMake orchestration and parser/filter logic.
- **Risks**
  - Misconfigured filter path breaks all `.conf` parsing.
  - Quiet logging can hide problems unless warning log is checked.
- **Study notes**
  - Most important line for behavior is `FILTER_PATTERNS`; rest is largely output policy.

### `sources/multimedia/sof/tools/topology/topology2/doc/topology2-filter.py`
- **Purpose**: Translates Topology2 config syntax into Doxygen-friendly pseudo-C with anchors/pages/refs so docs become linkable and navigable.
- **Important symbols/config**
  - Core helpers: `cbracket_count`, `sbracket_count`, `doxy_check_add`, `trim_value`, `trim_c_id`.
  - Parsing pipeline:
    - includes/macros: `parse_include*`, `parse_define_block`
    - classes/attributes: `parse_class*`, `parse_attribute_constraints`, `parse_attributes_block`
    - objects/instances: `parse_object`, `parse_members`, `parse_object_and_make_raw_code_page`
  - Emits:
    - `struct` definitions for classes
    - initialized `struct` instances for `Object...`
    - Doxygen pages for raw source blocks
    - file header with GitHub source link.
  - Logging to `filter_debug.txt`.
- **Dependencies**
  - Python stdlib (`sys`, `os`, `re`, `io`, `logging`).
  - Assumes ASCII input (`open(..., encoding="ascii")`).
  - Depends on rigid Topology2 syntax patterns and relative include paths (`../../` for inline include in class parsing).
- **Integration role**: Critical semantic bridge used by Doxygen filter mapping; without it, `.conf` docs lose structure/cross-linking.
- **Risks**
  - Heuristic parsing is format-sensitive (brace placement, expected token positions, “assume” comments throughout).
  - Relative path assumptions can break on layout changes.
  - Default mutable arg in `parse_object(..., objects={})` is a Python pitfall (safe here only if behavior remains controlled).
  - Limited error handling; malformed inputs may silently degrade output.
- **Study notes**
  - Read from `main` loop upward for control flow, then deep-dive `parse_class_contents` and `parse_object` as highest-complexity areas.
  - Many branches are intentionally narrow to documented syntax conventions.

### `sources/multimedia/sof/tools/topology/topology2/doc/topology2-generate-contents.sh`
- **Purpose**: Auto-generates a Doxygen contents page listing classes grouped by predefined class types.
- **Important symbols/config**
  - `generate_contents()` prints `\page doc_contents` and per-type `\subsection`.
  - Iterates fixed types: `Base Widget Control Dai Pipeline`.
  - Uses `find .. -name *.conf | xargs awk` to extract lines matching `^Class.$ctype.` and emit `\li \ref <class_name>`.
  - Normalizes names by removing quotes and replacing `-` with `_`; sorts unique refs.
- **Dependencies**
  - Shell utilities: `find`, `xargs`, `awk`, `sort`, `cat`.
  - Expects to run from script directory (`cd "$(dirname "$0")"`).
- **Integration role**: Produces `contents.doxy` consumed by Doxygen input and CMake `doc-contents` dependency chain.
- **Risks**
  - Class taxonomy is hardcoded; new class families won’t appear unless script updated.
  - Parsing assumes class declaration pattern at line start.
  - Uses shell pipeline behavior; unusual filenames/content could stress assumptions.
- **Study notes**
  - Fast way to understand “table of contents” generation logic and class grouping policy.

