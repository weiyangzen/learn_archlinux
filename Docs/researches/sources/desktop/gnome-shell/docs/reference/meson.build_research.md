# Research: sources/desktop/gnome-shell/docs/reference/meson.build

Source group: `group-010223-f785178d0fd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/docs/reference/meson.build`

### Purpose
Top-level Meson build fragment for GNOME Shell reference documentation. It sets shared doc-generation configuration and delegates actual doc targets to subdirectories (`shell`, `st`).

### Important symbols / configuration
- `gidocgen = find_program('gi-docgen', required: get_option('gtk_doc'))`
  - Locates `gi-docgen`.
  - Hard requirement only when `gtk_doc` build option is enabled.
- `doc_conf = configuration_data()`
  - Creates config object for doc templates.
- `doc_conf.set('MUTTER_API_VERSION', mutter_api_version)`
  - Injects Mutter API version into doc config; implies versioned docs or template substitution downstream.
- `gi_docgen_common_args`
  - Common CLI flags for gi-docgen:
    - `--quiet`
    - `--no-namespace-dir`
- `if get_option('werror') ... '--fatal-warnings'`
  - Escalates doc warnings to errors when project-wide `werror` is on.
- `docs_dir = datadir / 'doc'`
  - Computes installation base path for docs.
- `subdir('shell')`, `subdir('st')`
  - Entrypoints for module-specific documentation build logic.

### Dependencies
- Build tool: Meson.
- External program: `gi-docgen`.
- Build options consumed: `gtk_doc`, `werror`.
- Upstream variable dependency: `mutter_api_version` (must be defined by parent Meson scope).
- Install path dependency: `datadir` from Meson/project configuration.

### Integration role
Acts as the shared “docs reference root”:
- Centralizes doc generator discovery and common flags.
- Propagates shared config (`doc_conf`) to child doc modules.
- Ensures consistent warning policy and output structure across `shell` and `st` docs.

### Risks / gotchas
- If `gtk_doc=true` and `gi-docgen` is missing, configure/build fails early.
- `werror` can make documentation generation brittle across toolchain/version changes due to warning promotion.
- `mutter_api_version` must exist in parent scope; missing/incorrect value can break template generation or produce wrong versioned docs.
- `--no-namespace-dir` flattens output layout, which can conflict with expectations from tooling/scripts that assume namespace subdirs.

### Study notes
- Check child files in `docs/reference/shell/meson.build` and `docs/reference/st/meson.build` to see where `doc_conf`, `gidocgen`, and `gi_docgen_common_args` are consumed.
- Review project Meson options for `gtk_doc`/`werror` defaults to understand CI behavior.
- Verify how `MUTTER_API_VERSION` appears in generated output/templates to confirm coupling with Mutter release/versioning.

