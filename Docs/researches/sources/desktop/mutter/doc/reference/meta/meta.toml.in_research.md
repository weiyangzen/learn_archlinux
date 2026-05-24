# Research: sources/desktop/mutter/doc/reference/meta/meta.toml.in

Source group: `group-011569-43617d990836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/doc/reference/meta/logo.svg`
- **Purpose**: SVG logo asset used in generated Meta API docs (`logo_url`/`content_images` reference it).
- **Important symbols/config**:
  - `linearGradient#Gradient`: background gradient from `#C061CB` to `#ffa348`.
  - `filter#alpha-to-white` with `feColorMatrix`: forces source alpha into white output.
  - `g#child-svg`: embeds a 16x16 icon (two dark paths) later reused.
  - Final composition: 256x256 rect + `<use>` of `#child-svg` scaled by `matrix(8,0,0,8,64,64)`.
- **Dependencies**: Pure SVG; no runtime code dependency. Uses standard SVG + `xlink:href`.
- **Integration role**: Visual branding in gidocgen output via `meta.toml` extra content images.
- **Risks**:
  - `xlink:href` is legacy in newer SVG specs (still widely supported).
  - Tool-specific metadata (`inkscape`, `sodipodi`) adds noise but is harmless.
- **Study notes**: Good example of reusable symbol + filter pipeline for icon recoloring in docs assets.

### `sources/desktop/mutter/doc/reference/meta/meson.build`
- **Purpose**: Builds and installs Meta reference docs using `gidocgen`.
- **Important symbols/config**:
  - `configure_file(...)` generates `meta.toml` from `meta.toml.in` using `toml_conf`.
  - `custom_target('meta-doc', ...)` runs `gidocgen generate`.
  - `--add-include-path` entries point to sibling generated docs/types for `mtk`, `clutter`, `cogl`.
  - `depends` ensures GIR inputs for those namespaces are built first.
  - `build_by_default: true`, `install: true`, `install_dir: docs_dir`.
- **Dependencies**:
  - Inputs: generated `meta.toml`, `libmutter_gir[0]`.
  - Build-time tools/vars: `gidocgen`, `gidocgen_common_args`, Meson path vars.
  - Explicit GIR deps: `libmutter_mtk_gir`, `libmutter_clutter_gir`, `libmutter_cogl`.
- **Integration role**: Entry point wiring Meta namespace docs into the project-wide documentation build/install flow.
- **Risks**:
  - Relative include paths (`../../../...`) are fragile if build tree layout changes.
  - Missing/incorrect GIR artifacts will break doc generation.
- **Study notes**: This is the critical orchestration node for Meta docs; track it when changing docs topology or namespace splits.

### `sources/desktop/mutter/doc/reference/meta/meta.toml.in`
- **Purpose**: Template configuration for gidocgen metadata/theme/navigation for Meta docs.
- **Important symbols/config**:
  - `[library]`: version/tag placeholders (`@version@`), project URLs, description, license, docs URL, `logo_url`.
  - `dependencies = [ "GObject-2.0" ]`, `related = [ "Gdk-3.0", "Gtk-3.0" ]` plus descriptive subsections.
  - `devhelp = true`, `search_index = true`.
  - `[theme]`: `basic`, index summary + class hierarchy enabled.
  - `[source-location]`: source links pinned via `@vcs_tag@`.
  - `[extra]`: `content_images = [ "logo.svg" ]`, `urlmap_file = "urlmap.js"`.
- **Dependencies**:
  - Substitution variables supplied by Meson (`@version@`, `@vcs_tag@`).
  - `urlmap.js` and `logo.svg` expected in content dir.
- **Integration role**: Controls published doc metadata, cross-links, source browsing links, and additional assets for generated site/devhelp.
- **Risks**:
  - Wrong `@vcs_tag@` substitution would produce broken source links.
  - URL drift (project/docs endpoints) can stale out externally.
- **Study notes**: Central place for docs identity and cross-project linkage; safest location for branding/navigation edits.

### `sources/desktop/mutter/doc/reference/meta/urlmap.js`
- **Purpose**: Namespace-to-base-URL map for resolving external symbol links in generated documentation.
- **Important symbols/config**:
  - Global `baseURLs` array of `[namespace, docs_base_url]` pairs.
  - Includes `GLib`, `GObject`, `Gio`, and Mutter-adjacent `Mtk`, `Cogl`, `Clutter`.
- **Dependencies**:
  - Consumed by gidocgen through `meta.toml` (`urlmap_file = "urlmap.js"`).
  - Depends on availability/stability of referenced documentation sites.
- **Integration role**: Enables outbound hyperlinks for referenced types/namespaces across GNOME/Mutter docs.
- **Risks**:
  - Missing namespace entries reduce link quality.
  - External URL changes create dead links without build-time failure.
- **Study notes**: Keep this synchronized with actual namespace usage and docs hosting moves; low-code, high-user-impact file.

