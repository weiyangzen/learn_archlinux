# Research: sources/base-system/networkmanager/contrib/art/logo/nm_logotype.svg

Source group: `group-003887-1ec3d639d877`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/contrib/art/logo/nm_logo.svg`

- **Purpose**: Standalone square NetworkManager logo mark (icon-only), likely for branding assets in `contrib/art`.
- **Important symbols/configuration**:
  - Root SVG: `width="50mm"`, `height="50mm"`, `viewBox="0 0 49.999999 49.999999"`.
  - Main drawing under `g#logo` with transform scale matrix `0.01396314`.
  - Two key paths:
    - `path#path1482` (`inkscape:label="cable"`) in blue `#32557d`.
    - `path#path1498` (`inkscape:label="connector"`) in white.
  - Inkscape metadata present (`inkscape:version="0.92.4"`, `sodipodi:*`, named view settings).
- **Dependencies**:
  - No external images, CSS, scripts, or fonts required for rendering.
  - Depends only on SVG-capable renderers/tooling.
- **Integration role**:
  - Non-code contribution asset; suitable for docs, packaging, website, app branding, or generated raster icons.
- **Risks**:
  - Heavy editor metadata can add noise in diffs.
  - Manual path editing is hard due to dense absolute path data.
  - Uses fixed fills (blue/white), so theme adaptation requires edits.
  - Reused IDs (`path1482`, `path1498`) can collide if multiple SVGs are inlined into one HTML DOM.
- **Study notes**:
  - Geometry appears to be authored in a larger coordinate space then scaled down via group transform.
  - Logical labels (`cable`, `connector`) improve maintainability for designer edits.

---

### FILE: `sources/base-system/networkmanager/contrib/art/logo/nm_logotype.svg`

- **Purpose**: Full horizontal NetworkManager logotype combining icon + wordmark text (“Network” / “Manager”) as vector outlines.
- **Important symbols/configuration**:
  - Root SVG: `width="160mm"`, `height="50mm"`, `viewBox="0 0 160.00002 50"`.
  - Left icon block in `g#g898` (same visual motif as `nm_logo.svg` with blue/white paths `path1482`/`path1498`).
  - Wordmark block in `g#g1512`, transformed by `matrix(0.52342598,...)`.
  - Text is converted to path outlines (groups with `aria-label="Network"` and `aria-label="Manager"`), not live `<text>` nodes.
  - Metadata indicates Montserrat bold in style attributes, but glyphs are path geometry now.
- **Dependencies**:
  - No runtime dependency on font files because lettering is path-based.
  - No external assets/scripts; only SVG rendering support needed.
- **Integration role**:
  - Branding asset for contexts needing full product name lockup, complementary to icon-only logo.
- **Risks**:
  - Larger, path-heavy file may be less convenient for small-size rendering compared with icon-only asset.
  - Style edits to lettering require vector editing (cannot simply change text string/font).
  - Inkscape metadata and dense path data reduce readability and create verbose diffs.
  - ID reuse (`path1482`, `path1498`) has the same potential inline-DOM collision concern.
- **Study notes**:
  - Since text is outlined, output is visually stable across systems.
  - There is a visible design split: icon in brand blue/white, wordmark in black (`fill:#000000`), useful for print/light backgrounds.

