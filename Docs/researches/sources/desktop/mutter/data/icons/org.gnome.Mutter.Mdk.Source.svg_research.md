# Research: sources/desktop/mutter/data/icons/org.gnome.Mutter.Mdk.Source.svg

Source group: `group-011560-8140e681bb77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/data/icons/meson.build`

- **Purpose**: Installs the icon theme subtree for Mutter during Meson install.
- **Important symbols/config**:
  - `install_subdir('hicolor', install_dir: icondir)`: copies the local `hicolor/` directory into the resolved icon install root.
  - `icondir` is not defined here, so it is an external Meson variable from parent scope/options.
- **Dependencies**:
  - Meson build system install phase.
  - Presence and expected structure of local `hicolor/` directory.
- **Integration role**:
  - Connects source icon assets to system runtime lookup paths (icon theme hierarchy) by placing them under the configured icon directory.
- **Risks**:
  - If `icondir` is misconfigured upstream, icons install to the wrong path and won’t be discoverable.
  - Only `hicolor` is installed from this rule; non-`hicolor` source assets in this folder are not covered by this statement.
- **Study notes**:
  - Verify upstream `icondir` definition and packaging destination.
  - Check whether any generated PNG/SVG artifacts expected in `hicolor/` are produced before install.

## `sources/desktop/mutter/data/icons/org.gnome.Mutter.Mdk.Source.svg`

- **Purpose**: Authoring/source SVG for Mutter icon design work (explicitly labeled as an Adwaita icon template-based source).
- **Important symbols/config**:
  - Canvas/viewbox: `192x152`, with template alignment guides and grids.
  - Layer structure:
    - `layer1` (“App Icon”) includes template/baseplate scaffolding.
    - `layer9` (“icons”) contains actual composed icon variants/elements.
    - `layer3` (“grid”) provides construction guides.
  - Extensive reusable definitions in `<defs>`: gradients (`linearGradient*`), clip paths, Inkscape path effects.
  - Metadata includes creator (“GNOME Design Team”) and CC BY-SA 4.0 license reference.
- **Dependencies**:
  - Strong Inkscape-specific dependency (many `inkscape:*`, `sodipodi:*`, path effects).
  - SVG consumers/renderers for preview/export; likely external export workflow for final distributable icon assets.
- **Integration role**:
  - Serves as editable design source-of-truth; likely upstream of exported icon files that are actually shipped in theme directories.
  - Not directly referenced by `meson.build` here (which installs `hicolor/` only).
- **Risks**:
  - Editing in non-Inkscape tools may drop/flatten path effects, guides, or layer semantics.
  - Source file is large and template-heavy; accidental edits to guide/template layers are easy.
  - Potential drift between this source SVG and shipped icon outputs if export/update workflow is manual.
- **Study notes**:
  - Treat as design-source artifact, not minimal runtime asset.
  - Before modifying visuals, identify which elements in `layer9` map to intended final icon variant(s).
  - Confirm whether CI/release has deterministic export steps from this source to installable icons.

