# Research: sources/desktop/mutter/doc/reference/cogl/cogl.toml.in

Source group: `group-011568-720bab27992d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/doc/reference/cogl/cogl.toml.in`

- Purpose: Template for `gi-docgen` library metadata/config, later materialized into `cogl.toml` during Meson configure.
- Important symbols/configuration:
  - `[library]`: version (`@version@`), project/repo/docs URLs, branding (`logo.svg`), license (`GPL-2.0-or-later`), description, and docs features (`devhelp = true`, `search_index = true`).
  - `dependencies = [ "GObject-2.0", "Graphene-1.0", "cairo-1.0" ]` plus per-dependency display metadata and external docs URLs.
  - `[theme]`: `basic`, with index summary and class hierarchy enabled.
  - `[source-location]`: source links point to GitLab blob URL using `@vcs_tag@`.
  - `[extra]`: content/image assets and `urlmap.js` binding.
- Dependencies:
  - Build-time token substitution requires Meson config data (`@version@`, `@vcs_tag@`).
  - Runtime/docs generation dependency on `gi-docgen` consuming this TOML.
- Integration role: Central docs contract for the Cogl reference site; controls generated site metadata, cross-links, branding, and source-code deep links.
- Risks:
  - Stale/missing substitution tokens break version/source links.
  - Dependency doc URLs can rot and degrade cross-doc navigation.
  - Empty `content_files` means no supplemental narrative docs unless added elsewhere.
- Study notes:
  - Compare against other Mutter doc configs (e.g., MTK) for consistency in URL, theme, and dependency mapping.
  - Verify source-location tagging strategy (`@vcs_tag@`) matches release/tag workflow.

## `sources/desktop/mutter/doc/reference/cogl/logo.svg`

- Purpose: SVG logo asset used by docs (`logo_url = "logo.svg"` in TOML).
- Important symbols/configuration:
  - `linearGradient` id `Gradient` from `#C061CB` to `#ffa348`.
  - `filter` id `alpha-to-white` using `feColorMatrix` to force white output from source alpha.
  - Reusable `g` id `child-svg` containing embedded 16x16 icon paths.
  - Final composition: 256x256 gradient rect + `<use>` of child icon scaled by `matrix(8,0,0,8,64,64)`.
- Dependencies:
  - Referenced by docs generation/static asset copy path.
  - SVG authored with Inkscape metadata (`sodipodi`, `inkscape` namespaces), but those are not required at render time.
- Integration role: Provides recognizable branding in generated Cogl documentation pages.
- Risks:
  - Embedded nested `<svg>` inside `<defs>` may render inconsistently in stricter SVG pipelines/tools.
  - Filter behavior may vary slightly across renderers, affecting icon contrast.
- Study notes:
  - If portability issues appear, flatten to pure paths in top-level coordinate space and remove editor-specific metadata.

## `sources/desktop/mutter/doc/reference/cogl/meson.build`

- Purpose: Meson rules to generate and install Cogl API documentation.
- Important symbols/configuration:
  - `configure_file(...)` creates installable `cogl.toml` from template and `toml_conf`.
  - `custom_target('cogl-doc', ...)` runs `gidocgen generate`.
  - Inputs: generated TOML (`@INPUT0@`) and GIR (`libmutter_cogl_gir[0]` as `@INPUT1@`).
  - Adds include path to MTK docs artifacts: `--add-include-path=.../../../../mtk/mtk`.
  - Outputs docs dir `cogl`, marked `build_by_default: true`, and installed under `docs_dir`.
- Dependencies:
  - `gidocgen`, GIR output from earlier introspection pipeline, `gidocgen_common_args`, `toml_conf`, and directory vars (`docs_dir`).
- Integration role: Build-system bridge from introspection metadata to publishable API docs; ties Cogl docs into overall Mutter doc install layout.
- Risks:
  - Relative include path to MTK is brittle if directory layout changes.
  - Missing/invalid GIR halts doc generation.
  - Build-by-default can increase build time or fail otherwise successful non-doc builds.
- Study notes:
  - Track where `libmutter_cogl_gir` and `gidocgen_common_args` are defined to understand full doc pipeline and cross-namespace linking.

## `sources/desktop/mutter/doc/reference/cogl/urlmap.js`

- Purpose: Namespace-to-base-URL mapping for external/internal symbol hyperlink resolution in generated docs.
- Important symbols/configuration:
  - Global `baseURLs` array mapping: `GLib`, `GObject`, `Gio`, `GdkPixbuf`, `Mtk`.
- Dependencies:
  - Consumed by doc tooling configured via `urlmap_file = "urlmap.js"` in TOML.
  - Relies on stability of upstream docs domains (`docs.gtk.org`, `mutter.gnome.org`).
- Integration role: Enables cross-reference links from Cogl docs to related GNOME and Mutter toolkit API docs.
- Risks:
  - No mapping for additional namespaces means unresolved or non-clickable references.
  - URL drift/outages break user navigation without compile-time failure.
- Study notes:
  - Periodically validate all mapped URLs and align namespace coverage with actual GIR dependencies/imports.

