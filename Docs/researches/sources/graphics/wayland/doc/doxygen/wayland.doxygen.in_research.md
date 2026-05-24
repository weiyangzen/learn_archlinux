# Research: sources/graphics/wayland/doc/doxygen/wayland.doxygen.in

Source group: `group-022251-37b17d221b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/doc/doxygen/.gitignore`
- **Purpose**: Keeps generated Doxygen artifacts out of version control.
- **Important entries**:
  - `doxygen_sqlite3.db`: Doxygen cache/index database.
  - `html/`: generated HTML docs tree.
  - `wayland.doxygen`: generated config from template.
- **Dependencies**: Relies on build/documentation workflow producing these paths.
- **Integration role**: Prevents noisy diffs from local/build outputs in `doc/doxygen`.
- **Risks**:
  - If output paths change, stale generated files may start appearing in Git.
- **Study notes**:
  - This file implies doc generation is expected in-tree for this subtree, not only in external build dirs.

### `sources/graphics/wayland/doc/doxygen/gen-doxygen.py`
- **Purpose**: Runtime Doxygen config composer + executor used by Meson custom targets.
- **Important symbols/configuration**:
  - `doxygen_templates`: per-format append-only config fragments (`xml`, `html`, `man`).
  - `get_template(outformat)`: prefix match (`startswith`) enables `man3` to use `man` template.
  - `gen_doxygen_file(...)`: appends format/section/input overrides to base config.
  - CLI options: `--builddir`, `--section`, `--output-format`, `--stamp`.
  - Manpage post-filter: deletes non-`wl_` files when format starts with `man`.
- **Dependencies**:
  - Python stdlib: `argparse`, `datetime`, `errno`, `os`, `subprocess`, `sys`.
  - External tool: `doxygen` must be on `PATH`.
- **Integration role**:
  - Called by Meson `custom_target()` to generate XML/HTML/man docs from curated input file sets.
  - Stamp-file write provides a deterministic Meson output artifact.
- **Risks**:
  - `get_template` can return `None` for unknown formats, causing runtime failure.
  - `os.remove` assumes non-`wl_` entries are removable files; unexpected dirs/symlinks could fail.
  - Script depends on `doxygen -` stdin behavior and no explicit error output capture.
- **Study notes**:
  - The manpage pruning is intentional packaging control: generate broadly, install narrowly.

### `sources/graphics/wayland/doc/doxygen/mainpage.dox`
- **Purpose**: Doxygen main page content and top-level navigation entry point.
- **Important symbols/configuration**:
  - `@mainpage`, `@section ifaces`, `@section protocols`.
  - Hardcoded links to `Server`, `Client`, `Cursor` HTML indexes and Wayland website.
- **Dependencies**:
  - Doxygen markup processing.
  - Generated HTML structure matching linked relative paths.
- **Integration role**:
  - Included in per-section input lists (`extra_*_files`) so each API doc set gets consistent landing content.
- **Risks**:
  - Relative links may break if output layout changes.
- **Study notes**:
  - This file is a shared narrative doc, reused across multiple section builds.

### `sources/graphics/wayland/doc/doxygen/meson.build`
- **Purpose**: Defines documentation build graph in Meson.
- **Important symbols/configuration**:
  - `configure_file(...)` creates `wayland.doxygen` from `wayland.doxygen.in`.
  - File sets: `shared_files`, `client_files`, `server_files`, `cursor_files`.
  - Format/section matrix: currently HTML for `Client`, `Server`, `Cursor`.
  - `custom_target` loop generates per-format/per-section doc tasks with stamp outputs.
  - Separate `man-pages-3` target builds/installs `man3`.
- **Dependencies**:
  - Meson functions (`configuration_data`, `configure_file`, `custom_target`, `find_program`).
  - `gen-doxygen.py`.
  - Variables from broader build (`wayland_client_protocol_h`, `wayland_server_protocol_h`).
- **Integration role**:
  - Central coordinator between source headers/C files, generated protocol headers, and Doxygen execution.
  - Installs generated manpages to `prefix/mandir`.
- **Risks**:
  - Comment notes unresolved coupling: doxygen binary path not explicitly passed.
  - Missing/renamed inputs in file lists will directly break doc generation.
  - Uses stamp indirection due to Meson output requirements; debugging output provenance can be less direct.
- **Study notes**:
  - `subdir('xml')` indicates XML docs are handled partly in a dedicated sub-build unit.

### `sources/graphics/wayland/doc/doxygen/wayland.doxygen.in`
- **Purpose**: Base Doxygen configuration template with Wayland-specific parsing/output defaults.
- **Important symbols/configuration**:
  - Metadata: `PROJECT_NAME`, `PROJECT_NUMBER`, `OUTPUT_DIRECTORY`.
  - Parsing tweaks: `PREDEFINED` for `WL_EXPORT` and `WL_PRINTF(x,y)`, `MACRO_EXPANSION=YES`, `EXPAND_ONLY_PREDEF=YES`.
  - Extraction policy: `EXTRACT_ALL=YES`, `EXTRACT_STATIC=YES`, `OPTIMIZE_OUTPUT_FOR_C=YES`.
  - Format flags default OFF (`GENERATE_HTML/XML/MAN = NO`), intended to be overridden at runtime.
- **Dependencies**:
  - Meson substitution placeholders: `@VERSION@`, `@top_builddir@`.
  - Doxygen feature support for listed config keys.
- **Integration role**:
  - Serves as stable base config; `gen-doxygen.py` appends target-specific format/input directives.
- **Risks**:
  - Broad extraction (`EXTRACT_ALL`, static symbols) can surface internal APIs unintentionally in docs.
  - Preprocessor simplification via `PREDEFINED` may drift from real macro semantics over time.
- **Study notes**:
  - Clear split of concerns: template controls global behavior; generator controls per-target outputs/inputs.

