# Research: sources/desktop/mutter/doc/reference/mtk/mtk.toml.in

Source group: `group-011570-23d7f7adf093`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/doc/reference/mtk/logo.svg`
- **Purpose**: Branded logo asset embedded into generated MTK API docs.
- **Important symbols/config**:
  - `linearGradient#Gradient`: purple→orange vertical background fill.
  - `filter#alpha-to-white` with `feColorMatrix`: turns source icon into a white silhouette (RGB driven from alpha).
  - `g#child-svg`: embeds a 16x16 icon (two path shapes).
  - `<use ... transform="matrix(8,0,0,8,64,64)">`: scales icon to 128x128 and centers it in 256x256 canvas.
- **Dependencies**: Pure SVG features; references internal IDs (`#Gradient`, `#child-svg`, `#alpha-to-white`) and `xlink:href`.
- **Integration role**: Included by docs config (`content_images`, `logo_url`) so gi-docgen can display branding.
- **Risks**:
  - `xlink:href` is legacy in modern SVG (still widely supported, but aging syntax).
  - Filter behavior can vary slightly across renderers.
- **Study notes**: If branding changes, keep IDs stable or update config references in `mtk.toml.in`.

### `sources/desktop/mutter/doc/reference/mtk/meson.build`
- **Purpose**: Build/install pipeline for MTK reference documentation.
- **Important symbols/config**:
  - `configure_file(...)` generates `mtk.toml` from `mtk.toml.in` using `toml_conf`.
  - `custom_target('mtk-doc', ...)` runs `gidocgen generate`.
  - Inputs: generated TOML + `libmutter_mtk_gir[0]` (introspection data).
  - Flags: `build_by_default: true`, `install: true`, install paths under `docs_dir`.
- **Dependencies**:
  - Meson build system.
  - `gidocgen` executable and `gidocgen_common_args`.
  - GIR artifact from MTK library build.
- **Integration role**: Connects introspection output + doc config/content into installable docs site directory.
- **Risks**:
  - Assumes `libmutter_mtk_gir[0]` exists and ordering is correct.
  - Doc generation can fail if TOML placeholders/config are invalid.
- **Study notes**: Verify where `toml_conf`, `docs_dir`, and `gidocgen_common_args` are defined in parent Meson files.

### `sources/desktop/mutter/doc/reference/mtk/mtk.toml.in`
- **Purpose**: gi-docgen template describing MTK docs metadata, theme, links, and extra assets.
- **Important symbols/config**:
  - `[library]`: metadata (`version`, URLs, license, description), `devhelp=true`, `search_index=true`.
  - `dependencies = [ "GObject-2.0" ]` plus dependency metadata block for docs cross-linking.
  - `[theme]`: `name="basic"`, index summary + class hierarchy enabled.
  - `[source-location]`: source links pinned via `@vcs_tag@`.
  - `[extra]`: `content_images = ["logo.svg"]`, `urlmap_file = "urlmap.js"`.
- **Dependencies**:
  - Placeholder substitution by Meson (`@version@`, `@vcs_tag@`).
  - gi-docgen TOML schema.
- **Integration role**: Central doc-generation contract consumed by `gidocgen generate` in `meson.build`.
- **Risks**:
  - Broken source/doc links if URLs or `@vcs_tag@` are wrong.
  - Namespace/package naming mismatch risk (`GObject-2.0` vs `GObject`) if mappings drift.
- **Study notes**: Confirm whether “Private Library” wording is intentional for external published docs.

### `sources/desktop/mutter/doc/reference/mtk/urlmap.js`
- **Purpose**: External namespace-to-doc URL mapping used by generated docs.
- **Important symbols/config**:
  - Global `baseURLs` array with mapping: `['GObject', 'https://docs.gtk.org/gobject/']`.
- **Dependencies**:
  - Referenced by `urlmap_file` in `mtk.toml.in`.
  - Expected by gi-docgen’s URL resolution behavior.
- **Integration role**: Enables outbound links for referenced `GObject` symbols in MTK documentation.
- **Risks**:
  - Link rot or path changes in external GTK docs.
  - Missing mappings if new external namespaces are introduced later.
- **Study notes**: Keep namespace keys aligned with symbols emitted in GIR/docs to preserve cross-doc navigation.

