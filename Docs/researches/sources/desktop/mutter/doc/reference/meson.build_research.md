# Research: sources/desktop/mutter/doc/reference/meson.build

Source group: `group-011566-0f6c83d82d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/doc/reference/meson.build`

### Purpose
Defines the top-level Meson setup for generating Mutter API reference docs (via GI introspection + `gi-docgen`) and dispatches into per-component doc subdirectories.

### Important symbols / configuration
- `have_introspection` gate:
  - Hard requirement; build fails with `error('API reference requires introspection.')` if disabled.
- `toml_conf = configuration_data()`:
  - Injects doc metadata:
    - `version = libmutter_api_version`
    - `vcs_tag = 'main'`
- `gidocgen = find_program('gi-docgen')`:
  - Resolves external doc generator tool.
- `gidocgen_common_args`:
  - Default: `--quiet`, `--no-namespace-dir`
  - Adds `--fatal-warnings` when `get_option('werror')` is enabled.
- `docs_dir = pkgdatadir / 'doc'`:
  - Output/install docs root path basis.
- `subdir('clutter'|'cogl'|'meta'|'mtk')`:
  - Delegates actual per-namespace doc build logic.

### Dependencies
- Build-time introspection support (`have_introspection`).
- `gi-docgen` executable in build environment.
- Meson option `werror`.
- Variables expected from parent scope (`libmutter_api_version`, `pkgdatadir`).

### Integration role
Acts as the orchestration entrypoint for API docs under `doc/reference`, normalizing common docgen args and metadata before handing off to module-specific doc configs (`clutter`, `cogl`, `meta`, `mtk`).

### Risks
- Docs are non-optional here: missing introspection aborts configuration.
- `vcs_tag` is hardcoded to `'main'`; may diverge from actual branch/tag in release or downstream builds.
- `--fatal-warnings` under `werror` can make doc generation brittle across tool/version changes.
- Assumes `gi-docgen` is available; missing tool causes configure/build failure.

### Study notes
- Follow into each listed `subdir()` Meson file to see how `toml_conf`, `gidocgen`, and `gidocgen_common_args` are consumed.
- Check parent Meson files for where `have_introspection`, `libmutter_api_version`, and `pkgdatadir` are defined and whether docs can be feature-gated elsewhere.

