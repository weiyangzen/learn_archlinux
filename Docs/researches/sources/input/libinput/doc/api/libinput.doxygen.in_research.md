# Research: sources/input/libinput/doc/api/libinput.doxygen.in

Source group: `group-022653-457971e3147a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/doc/api/libinput.doxygen.in`
- **Purpose**: Doxygen template for generating libinput C API docs from build-generated inputs.
- **Important symbols/configuration**:
  - Project metadata placeholders: `@PACKAGE_NAME@`, `@PACKAGE_VERSION@`.
  - C-focused extraction: `OPTIMIZE_OUTPUT_FOR_C=YES`, `EXTRACT_ALL=YES`, `EXTRACT_STATIC=YES`.
  - Macro handling: `MACRO_EXPANSION=YES`, `EXPAND_ONLY_PREDEF=YES`, `PREDEFINED=LIBINPUT_ATTRIBUTE_PRINTF... LIBINPUT_ATTRIBUTE_DEPRECATED`.
  - Output controls: HTML enabled (`GENERATE_HTML=YES`), LaTeX disabled, search disabled.
  - Styling/customization: `HTML_HEADER`, `HTML_FOOTER`, and 3 CSS files from build dir.
  - Graph support: `HAVE_DOT=YES`, `DOTFILE_DIRS=@builddir@`.
- **Dependencies**: Doxygen, Graphviz `dot`, generated assets in `@builddir@` (header/footer/css, examples, images).
- **Integration role**: Consumed by Meson `configure_file()` to produce `libinput.doxygen`, then executed by a doc build target.
- **Risks**:
  - `MATHJAX_RELPATH` points to `https://cdn.mathjax.org/mathjax/latest` (external CDN dependency; availability/version drift risk).
  - `EXTRACT_ALL/STATIC` may expose internal/static API details if headers include them.
  - Requires builddir-populated style/assets; missing files can break doc generation.
- **Study notes**: Good example of templated doc config tied to build system; macro predef strategy is key for clean C API rendering.

### `sources/input/libinput/doc/api/mainpage.dox`
- **Purpose**: Main API landing page for libinput developers (especially Wayland compositor authors), with usage model and compatibility policy.
- **Important symbols/configuration**:
  - Core API flow references: `libinput_udev_create_context`, `libinput_path_create_context`, `libinput_dispatch`, `libinput_get_event`, `libinput_get_fd`.
  - Concept sections: initialization, event loop discipline, seats, capabilities, configuration.
  - Example code includes required `open_restricted`/`close_restricted` interface callbacks.
  - Build guidance via `pkg-config --cflags --libs libinput`.
  - Commit stamp placeholder: `__GIT_VERSION__` for source traceability.
- **Dependencies**: Doxygen processing; link target docs at wayland.freedesktop.org; git hash substitution done by build.
- **Integration role**: Entry page for generated docs; anchors cross-link into API sections (`@ref base`, `@ref event`, etc.).
- **Risks**:
  - Operational requirement is strict: must dispatch immediately when fd readable; consumers may misuse and see undefined/erroneous behavior.
  - Example is intentionally minimal; readers could miss full lifecycle/error-handling needs.
  - If git substitution fails, commit trace may degrade to fallback value.
- **Study notes**: This file encodes the intended integration contract for clients more than API syntax alone; event loop semantics are central.

### `sources/input/libinput/doc/api/meson.build`
- **Purpose**: Meson recipe to build API docs, validate doc tooling, copy style/header assets, inject git version, and run Doxygen.
- **Important symbols/configuration**:
  - Tool discovery and hard failure: `find_program('doxygen')`, `find_program('dot')` with explicit `error(...)`.
  - `vcs_tag(...)` runs `git log -1 --format=%h` to replace `__GIT_VERSION__` in `mainpage.dox`.
  - `configure_file(copy:true)` mirrors source/header/style assets into build dir.
  - `configuration_data()` populates `PACKAGE_NAME`, `PACKAGE_VERSION`, `builddir` for `libinput.doxygen.in`.
  - `custom_target('doxygen', ... build_by_default:true)` executes `doxygen` and outputs `html`.
- **Dependencies**: Meson functions (`vcs_tag`, `configure_file`, `custom_target`), git, doxygen, graphviz dot.
- **Integration role**: Build-time glue between source docs, styled HTML assets, and generated doc artifacts.
- **Risks**:
  - Docs are build-default; missing tools fail build unless documentation is disabled upstream.
  - Git-based version stamping depends on VCS context; shallow/exported trees may fall back to `unknown`.
  - Input list includes copied/generated files plus originals; mis-sync could cause confusing rebuild behavior.
- **Study notes**: Clear separation of templating, asset staging, and generation; useful pattern for reproducible API docs in Meson projects.

### `sources/input/libinput/doc/api/page-hierarchy.dox`
- **Purpose**: Defines a Doxygen page and subpage link for tablet-related documentation hierarchy.
- **Important symbols/configuration**:
  - `@page Tablets`
  - Subpage reference: `@subpage tablet serial numbers`
- **Dependencies**: Requires a matching Doxygen page with identifier/title compatible with `tablet serial numbers` elsewhere in docs.
- **Integration role**: Navigation structure element in generated docs (tablet docs discoverability).
- **Risks**:
  - If the referenced subpage is absent or mismatched, link/navigation warnings or broken hierarchy may occur.
  - Minimal content means this file is purely structural and easy to overlook during refactors.
- **Study notes**: Lightweight hierarchy stub; verify referenced subpages exist when auditing doc completeness.

