# Research: sources/desktop/gnome-shell/docs/reference/st/meson.build

Source group: `group-010225-b7a30831d1c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/docs/reference/st/meson.build`

- **Purpose**: Defines the build pipeline for St API reference docs using `gi-docgen`.
- **Important symbols/config**:
  - `st_toml = configure_file(...)`: materializes `st.toml` from template `st.toml.in` using `doc_conf`.
  - `custom_target('st-doc', ...)`: generates docs output directory `st` from:
    - `@INPUT0@` = configured TOML
    - `@INPUT1@` = `libst_gir[0]` (GIR input)
  - `install: true`, `install_dir: docs_dir`: ships generated docs with install step.
  - Include paths added for local GIR/type resolution:
    - build `src`
    - build `src/st`
    - `mutter_dep.get_variable('girdir')`
- **Dependencies**:
  - Build tools/vars: `gidocgen`, `gi_docgen_common_args`, Meson.
  - Upstream build objects: `libst_gir`, `mutter_dep`, `doc_conf`, `docs_dir` (defined elsewhere).
- **Integration role**: Connects GNOME Shell’s St GIR output to documentation generation and installation; this is the execution entrypoint for St docs in Meson.
- **Risks**:
  - Relative include-paths (`../../../src`) are layout-sensitive and can break if directory structure changes.
  - Doc generation depends on GIR completeness; missing symbols in GIR propagate to incomplete docs.
  - External variables are implicit here; misconfiguration upstream fails this target.
- **Study notes**:
  - Trace where `libst_gir`, `doc_conf`, and `gi_docgen_common_args` are defined to understand full doc build behavior.
  - Validate whether `output: 'st'` is expected as a directory artifact in this project’s Meson conventions.

## `sources/desktop/gnome-shell/docs/reference/st/st.toml.in`

- **Purpose**: `gi-docgen` configuration template for St library documentation metadata and cross-linking.
- **Important symbols/config**:
  - `[library]`:
    - `namespace = "St"`
    - `version = "@MUTTER_API_VERSION@"` (templated substitution)
    - project URLs, license, description
    - `dependencies = ["GObject-2.0", "Gio-2.0", "Clutter-@MUTTER_API_VERSION@"]`
    - `devhelp = true`, `search_index = true`
  - Per-dependency blocks provide display names, descriptions, docs URLs.
  - `[theme] name = "basic"` and index summary toggle.
  - `[source-location] base_url = .../blob/HEAD/` for source links in docs.
  - `[extra] urlmap_file = "urlmap.js"` for external symbol URL resolution.
- **Dependencies**:
  - Meson substitution variable: `MUTTER_API_VERSION`.
  - External docs ecosystems: GTK docs (`GObject`, `Gio`), Mutter `Clutter`.
  - Companion file: `urlmap.js`.
- **Integration role**: Central doc metadata contract consumed by `gi-docgen generate`; ties versioning, dependency linking, and source browsing together.
- **Risks**:
  - Version-coupled dependency key (`Clutter-@MUTTER_API_VERSION@`) can break links if version substitution diverges from actual GIR namespace/version.
  - `base_url` uses `HEAD`, which may make historical docs point to moving source.
  - Hardcoded external URLs can rot if docs hosting changes.
- **Study notes**:
  - Confirm `MUTTER_API_VERSION` value origin and consistency with generated GIR.
  - Check whether reproducible docs would benefit from pinned commit URLs instead of `HEAD`.

## `sources/desktop/gnome-shell/docs/reference/st/urlmap.js`

- **Purpose**: URL mapping table for external namespaces used by generated docs.
- **Important symbols/config**:
  - `baseURLs` array mapping namespace names to doc roots:
    - `GLib`, `GObject`, `Gio`, `Pango`, `GdkPixbuf`
    - `Clutter`, `Cogl`, `Meta`
- **Dependencies**:
  - Referenced by `st.toml.in` via `[extra].urlmap_file`.
  - Consumed by `gi-docgen` output/runtime for cross-project symbol linking.
- **Integration role**: Enables docs to resolve symbols outside St into canonical upstream documentation sites.
- **Risks**:
  - Namespace string mismatches (case/spelling/version expectations) can silently break link resolution.
  - External URL stability is assumed; site restructures will degrade link quality.
- **Study notes**:
  - Compare mapped namespaces with actual transitive API references in St docs to detect missing entries.
  - If adding new deps (e.g., cairo/atk), update this map alongside `st.toml.in` dependencies.

