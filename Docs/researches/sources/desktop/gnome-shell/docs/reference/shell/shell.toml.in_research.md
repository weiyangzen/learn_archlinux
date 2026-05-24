# Research: sources/desktop/gnome-shell/docs/reference/shell/shell.toml.in

Source group: `group-010224-c308e4dafe0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/docs/reference/shell/meson.build`

- **Purpose**: Defines the GNOME Shell API docs build step using `gi-docgen`, including config generation and install rules.
- **Important symbols/config**
  - `shell_toml = configure_file(...)`: materializes `shell.toml` from `shell.toml.in` using `doc_conf` substitutions.
  - `custom_target('shell-doc', ...)`: builds doc output directory `shell`.
  - Inputs: generated `shell.toml` and `libshell_gir[0]` (the Shell GIR XML).
  - `command`: `gidocgen generate` with `gi_docgen_common_args`, include-paths, config/content/output wiring.
  - `install: true`, `install_dir: docs_dir`: integrates with install phase.
- **Dependencies**: `gidocgen`, Meson variables (`doc_conf`, `gi_docgen_common_args`, `libshell_gir`, `mutter_dep`, `docs_dir`), GIR include dirs from Shell, St, Mutter, and subproject `gvc`.
- **Integration role**: Bridges introspection output (GIR) and docs metadata (`shell.toml`) into publishable API docs.
- **Risks**
  - Relative include paths (`../../../...`) are layout-sensitive and can break on tree/build-dir changes.
  - Assumes `mutter_dep.get_variable('girdir')` is available and correct.
  - If `libshell_gir[0]` is missing/stale, docs generation fails or is incomplete.
- **Study notes**: Trace where `doc_conf`, `gi_docgen_common_args`, and `libshell_gir` are defined to understand full doc pipeline and version substitution behavior.

## FILE: `sources/desktop/gnome-shell/docs/reference/shell/shell.toml.in`

- **Purpose**: Template config for `gi-docgen` describing Shell library metadata, external dependency docs, theme, and source links.
- **Important symbols/config**
  - `[library]`: namespace `Shell`, version `@MUTTER_API_VERSION@`, project URLs, license, description.
  - `dependencies = [...]`: ties docs to GI namespaces, including versioned `Meta`/`Clutter`.
  - Per-dependency blocks provide human-readable names/descriptions/docs URLs.
  - `devhelp = true`, `search_index = true`: enables Devhelp integration and search indexing.
  - `[source-location].base_url`: points symbol/source links to GNOME Shell GitLab `HEAD`.
  - `[extra].urlmap_file = "urlmap.js"`: custom cross-link mapping.
- **Dependencies**: Build-time substitution via `@MUTTER_API_VERSION@`; runtime docs rendering depends on referenced external doc sites.
- **Integration role**: Central metadata contract consumed by `gi-docgen` in `meson.build`.
- **Risks**
  - Version-token mismatch can generate wrong dependency namespace names.
  - `HEAD` source URL is non-pinned; links may drift as code moves.
  - External docs URLs can change and cause dead links.
- **Study notes**: Verify how `MUTTER_API_VERSION` is sourced in Meson and whether release builds should prefer pinned source refs instead of `HEAD`.

## FILE: `sources/desktop/gnome-shell/docs/reference/shell/urlmap.js`

- **Purpose**: Provides base URL mappings used by docs tooling to resolve external namespace links.
- **Important symbols/config**
  - `baseURLs` array of `[namespace, url]` pairs.
  - Covers core GNOME/Mutter ecosystem namespaces: `GLib`, `GObject`, `Gio`, `GdkPixbuf`, `Meta`, `Mtk`, `Cogl`, `Clutter`, `St`.
- **Dependencies**: Referenced by `shell.toml` (`urlmap_file`); relies on target docs sites being available.
- **Integration role**: Improves cross-reference navigation from Shell docs to upstream API docs.
- **Risks**
  - Namespace coverage gaps can leave unresolved links.
  - URL drift (site moves/versioning changes) can silently degrade doc UX.
  - Static map may lag behind dependency changes in `shell.toml`.
- **Study notes**: Compare mapped namespaces against actual GIR references to detect missing entries; consider automated link checking in CI.

