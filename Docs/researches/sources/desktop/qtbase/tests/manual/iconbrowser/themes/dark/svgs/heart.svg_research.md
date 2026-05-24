# Research: sources/desktop/qtbase/tests/manual/iconbrowser/themes/dark/svgs/heart.svg

Source group: `group-017199-a26e730d0715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/iconbrowser/themes/dark/svgs/heart.svg`

**Purpose**
- Provides a heart icon asset for the Qt `iconbrowser` manual test dark theme.
- Appears to be a static sample SVG used to verify icon rendering/styling behavior rather than application logic.

**Important symbols/configuration**
- Root `<svg>`:
  - `viewBox="100 200 550 500"` defines drawing coordinate window.
  - `width`/`height` in points (`pt`) from old Inkscape export.
- Two visible shape paths in layer `id="layer1"`:
  - `id="path7"`: main red heart fill (`fill:#e60000`) with black stroke (`stroke:#000000`, `stroke-width:18.700001`).
  - `id="path220"`: light gray highlight overlay (`fill-opacity:0.64556962`, no stroke).
- Metadata block includes RDF/Creative Commons/public-domain style licensing info and author attribution (Jon Phillips), plus legacy Inkscape/Sodipodi editor metadata.

**Dependencies**
- Depends on SVG support in the rendering stack (Qt SVG/icon handling in test environment).
- No code-level dependencies in this file; pure declarative vector asset.

**Integration role**
- Likely loaded by test/theme asset discovery under `themes/dark/svgs/`.
- Contributes a themed icon sample for manual inspection of scaling, stroke rendering, and alpha blending.

**Risks**
- Legacy SVG editor metadata is verbose and mostly non-functional; increases file noise.
- Mixed sizing signals (`viewBox` plus `pt` dimensions) can cause inconsistent scaling expectations across renderers.
- Thick absolute stroke width may look disproportionate at very small icon sizes.
- Old namespace/metadata conventions may trigger stricter lints, though typically harmless at runtime.

**Study notes**
- Core visual output is entirely in the two `<path>` `d` commands; metadata can be ignored for rendering behavior analysis.
- If rendering differences are observed, inspect stroke scaling and alpha compositing of `path220` first.
- For normalization work, preserve `viewBox` and path geometry, then consider trimming non-essential metadata.

