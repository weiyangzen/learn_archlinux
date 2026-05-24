# Research: sources/desktop/mutter/doc/reference/clutter/clutter.toml.in

Source group: `group-011567-54a11cda4bf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/doc/reference/clutter/clutter.toml.in`
- **Purpose**: Template config for `gi-docgen` metadata and site behavior for Clutter API docs in Mutter.
- **Important symbols/config**:
  - `[library]`: core doc metadata (`version = "@version@"`, project/repo/docs URLs, license, description).
  - `dependencies = [ "GObject-2.0", "cairo-1.0", "Atk-1.0" ]` plus per-dependency display name/description/docs URL blocks.
  - `[theme]`: `basic` theme with index summary + class hierarchy enabled.
  - `[source-location]`: source links resolved via `@vcs_tag@` into GitLab blob URLs.
  - `[extra]`: `content_images = [ "logo.svg" ]`, `urlmap_file = "urlmap.js"`.
- **Dependencies**: Consumes substituted Meson variables (`@version@`, `@vcs_tag@`) and links to external docs ecosystems.
- **Integration role**: Input to Meson `configure_file`, producing `clutter.toml` consumed by `gi-docgen generate`.
- **Risks**:
  - Broken token substitution (`@version@`, `@vcs_tag@`) yields incorrect doc metadata/source links.
  - Dependency list/docs URLs can drift from actual ABI/API dependencies.
  - Empty `content_files` means no extra narrative pages unless added elsewhere.
- **Study notes**: This file defines the public-facing documentation identity and cross-reference behavior more than build mechanics.

### `sources/desktop/mutter/doc/reference/clutter/logo.svg`
- **Purpose**: Documentation logo asset referenced by `clutter.toml`.
- **Important symbols/config**:
  - 256x256 SVG canvas.
  - `linearGradient` (`#C061CB` → `#ffa348`) background fill.
  - `child-svg` glyph (embedded 16x16 icon) reused via `<use>` at scale `matrix(8,0,0,8,64,64)`.
  - `alpha-to-white` filter (`feColorMatrix`) converts source graphic channels to white-like output.
- **Dependencies**: Pure SVG; no runtime code dependency, but documentation pipeline expects this file at stable path/name.
- **Integration role**: Included as branding in generated docs via `logo_url = "logo.svg"` and `content_images`.
- **Risks**:
  - Tool-specific metadata (`inkscape`, `sodipodi`) is harmless but noisy for diffs.
  - Filter behavior may render differently across SVG renderers.
- **Study notes**: Functional structure is simple: gradient background + transformed reusable icon group.

### `sources/desktop/mutter/doc/reference/clutter/meson.build`
- **Purpose**: Build/install recipe for generating Clutter reference documentation.
- **Important symbols/config**:
  - `configure_file(...)` creates `clutter.toml` from template using `toml_conf`, installs to `docs_dir / 'clutter'`.
  - `custom_target('clutter-doc', ...)` runs `gidocgen generate`.
  - Inputs: generated TOML and `libmutter_clutter_gir[0]`.
  - Extra include paths: built GIR docs for `mtk` and `cogl`.
  - Explicit `depends`: `libmutter_mtk_gir[0]`, `libmutter_cogl_gir[0]`.
  - `build_by_default: true`, `install: true`.
- **Dependencies**: Meson, `gidocgen`, GIR artifacts for Clutter/Mtk/Cogl, and shared arg bundle `gidocgen_common_args`.
- **Integration role**: Connects introspection outputs to final HTML docs and installation layout.
- **Risks**:
  - Relative include paths (`../../../mtk/mtk`, `../../../cogl/cogl`) are fragile to directory refactors.
  - If GIR generation ordering/regressions occur, doc target fails despite explicit `depends`.
- **Study notes**: This is the orchestration point; most doc pipeline failures will surface here first.

### `sources/desktop/mutter/doc/reference/clutter/urlmap.js`
- **Purpose**: Namespace-to-base-URL mapping used by docs for outbound symbol linking.
- **Important symbols/config**:
  - `baseURLs` array entries for `GLib`, `GObject`, `Gio`, `Atk`, plus project-local `Mtk`, `Cogl`.
- **Dependencies**: Referenced by `clutter.toml` (`urlmap_file = "urlmap.js"`); relies on target docs being hosted at listed URLs.
- **Integration role**: Enables cross-project/reference links during or after `gi-docgen` output generation.
- **Risks**:
  - Stale URLs or namespace renames break link resolution quality.
  - Global assignment style (`baseURLs = [...]`) assumes loader/runtime expectation; stricter JS contexts could reject undeclared globals.
- **Study notes**: Keep this synchronized with dependency namespaces and published doc hosting paths.

