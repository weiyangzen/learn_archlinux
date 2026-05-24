# Research: sources/desktop/glib/docs/reference/girepository/gi-compile-repository.rst

Source group: `group-009741-f1c3362ee260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/docs/reference/girepository/gi-compile-repository.rst`

- **Purpose**: Manpage source for `gi-compile-repository(1)`, documenting conversion of GIR XML into binary typelib output.
- **Important symbols/config**:
  - CLI synopsis: `gi-compile-repository [OPTION…] GIRFILE`
  - Key options: `--output/-o`, `--includedir` (multi-use, first path has highest precedence), `--shared-library/-l` (multi-use), `--verbose`, `--debug`, `--version`.
- **Dependencies**:
  - Conceptual dependency on GIR inputs and typelib format.
  - References GI tooling ecosystem (`g-ir-scanner` indirectly via related docs ecosystem).
- **Integration role**:
  - Source file for generated manpage (`.rst` -> `.1`) in docs build.
  - User-facing contract for the renamed utility replacing `g-ir-compiler` (as reflected elsewhere in migration docs).
- **Risks**:
  - Misuse risk around `--shared-library` naming rule (no suffix expected).
  - Search-path precedence can cause unexpected include resolution if order is wrong.
- **Study notes**:
  - Output defaults to stdout unless `--output` is set.
  - Good baseline for understanding forward path: GIR -> typelib.

## `sources/desktop/glib/docs/reference/girepository/gi-decompile-typelib.rst`

- **Purpose**: Manpage source for `gi-decompile-typelib(1)`, describing reverse conversion from typelib to GIR XML.
- **Important symbols/config**:
  - CLI synopsis supports multiple `TYPELIB` inputs.
  - Key options: `--output/-o`, `--includedir` (multi-use, first path precedence), `--all`, `--version`.
  - Explicit caveat: typelib stores only subset of GIR metadata.
- **Dependencies**:
  - Uses repository API to read typelibs.
  - Mentions `g-ir-scanner(1)` as preferred source-of-truth generator path.
- **Integration role**:
  - Another manpage input in the docs/man build pipeline.
  - Documents behavior differences vs older `g-ir-generate` (expanded in migration doc).
- **Risks**:
  - High expectation mismatch risk: decompiled GIR may be incomplete by design.
  - Potential confusion when comparing generated GIR to original GIR from source.
- **Study notes**:
  - Tool is diagnostic/inspection-oriented, not a full fidelity regeneration path.
  - Example includes practical `diff` workflow to visualize information loss.

## `sources/desktop/glib/docs/reference/girepository/gi-inspect-typelib.rst`

- **Purpose**: Manpage source for `gi-inspect-typelib`, focused on querying typelib metadata (shared libs and typelib deps).
- **Important symbols/config**:
  - Two primary modes: `--print-shlibs` and `--print-typelibs`.
  - `--typelib-version` disambiguates namespace version; otherwise newest is selected.
- **Dependencies**:
  - Depends on installed typelibs for namespace resolution.
  - Output reflects runtime/platform library naming (example uses Linux SONAME).
- **Integration role**:
  - Third GI utility manpage in this docs area.
  - Supports migration from `g-ir-inspect` tooling semantics.
- **Risks**:
  - Namespace-only input (single namespace) can surprise users expecting multi-arg behavior from legacy tooling.
  - “Newest installed” default can produce non-reproducible results across systems.
- **Study notes**:
  - Useful for build/debug dependency tracing: namespace -> shlibs / dependent typelibs.

## `sources/desktop/glib/docs/reference/girepository/girepository.toml.in`

- **Purpose**: `gidocgen` config template for GIRepository API docs site generation.
- **Important symbols/config**:
  - `[library]`: metadata (`name`, `version=@VERSION@`, URLs, license, description, dependency list).
  - Dependency detail tables for `GLib-2.0`, `GModule-2.0`, `GObject-2.0`, `Gio-2.0`.
  - `[theme]` toggles index summary and class hierarchy.
  - `[source-location]` maps symbols to upstream GitLab blob URL.
  - `[extra]`: `urlmap_file` and ordered `content_files` (`migrating-gi.md`).
- **Dependencies**:
  - Build-time substitution of `@VERSION@`.
  - Consumed by `gidocgen generate`.
- **Integration role**:
  - Central configuration bridge between API GIR input and published reference site.
  - Controls cross-project linking and supplemental narrative content inclusion.
- **Risks**:
  - URL drift risk if repo/docs base URLs change.
  - Dependency metadata mismatch can degrade generated cross-links.
- **Study notes**:
  - `content_files` order matters for generated index ordering.

## `sources/desktop/glib/docs/reference/girepository/meson.build`

- **Purpose**: Meson build logic for GIRepository docs/manpage generation and installation.
- **Important symbols/config**:
  - `man-pages` option gate: builds `gi-compile-repository`, `gi-decompile-typelib`, `gi-inspect-typelib` manpages via `rst2man`.
  - `documentation && enable_gir` gate: generates API docs with `gidocgen`.
  - `configure_file()` produces `girepository.toml` from `.toml.in`.
  - `custom_target('girepository-docs', ...)` sets include paths for sibling modules (`gobject`, `gmodule`, `gio`) and installs docs.
- **Dependencies**:
  - Tooling: `rst2man`, `gidocgen`.
  - Inputs: generated TOML, `girepository_gir[0]`, `migrating-gi.md`.
- **Integration role**:
  - Wires source docs into build artifacts and install layout (`man1_dir`, `docs_dir`).
  - Ensures GIRepository docs are built with cross-include context from related GLib components.
- **Risks**:
  - Conditional gates can silently skip docs/man output if options/features are off.
  - Relative include path assumptions may break with layout changes.
- **Study notes**:
  - `depend_files: expand_content_files` keeps markdown content changes triggering docs rebuilds.

## `sources/desktop/glib/docs/reference/girepository/migrating-gi.md`

- **Purpose**: Migration guide from `girepository-1.0` (in gobject-introspection) to `girepository-2.0` (moved into GLib), including API/tooling rename matrix.
- **Important symbols/config**:
  - Package/introspection version pivots: `girepository-2.0.pc`, `GIRepository-3.0.typelib`.
  - Core model change: `BaseInfo` now based on `GObject.TypeInstance`, with ref/unref lifecycle.
  - Broad symbol prefix rename: `g_` -> `gi_`.
  - Detailed replacement tables for functions/types and CLI utility renames.
  - CLI behavior changes: `--typelib-version`, `--includedir` precedence semantics, removed unimplemented options.
- **Dependencies**:
  - Heavy conceptual coupling to GIRepository API, GObject type system, and GI utility CLIs.
- **Integration role**:
  - Included as extra content in generated docs (via TOML + Meson).
  - Primary compatibility map for downstream consumers upgrading code/tooling.
- **Risks**:
  - Large-scale mechanical renames can mask semantic changes (ownership, return types, array length outputs).
  - Legacy assumptions about singleton repository and linked-list returns may cause runtime bugs.
- **Study notes**:
  - Treat this as an upgrade checklist: API rename, memory management changes, type checks, CLI script updates.
  - Particularly important for consumers with strict compiler warnings (integer type changes like `guint32` -> `size_t`).

