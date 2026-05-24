# Research: sources/desktop/qtbase/src/gui/doc/images/paintsystem-fancygradient.png

Source group: `group-014289-00ea806035ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/images/paintsystem-fancygradient.png`
- **Purpose:** Raster doc image for Qt paint system, likely demonstrating a “fancy gradient” example.
- **Important symbols/config:** PNG (`IHDR` present), truecolor (`bit depth 8`, `color type 2`), dimensions appear to be ~`215x295`.
- **Dependencies:** Consumed by Qt documentation tooling/pages that reference this filename.
- **Integration role:** Static visual asset used in rendered docs/tutorials.
- **Risks:** Binary-only; hard to review in diffs; visual regressions are not obvious from text.
- **Study notes:** Verify call sites with `rg "paintsystem-fancygradient.png"` in doc sources.

### `sources/desktop/qtbase/src/gui/doc/images/paintsystem-gradients.png`
- **Purpose:** Paint system documentation image for gradient behavior/examples.
- **Important symbols/config:** PNG truecolor (`8-bit`, `color type 2`), dimensions ~`293x125`.
- **Dependencies:** Referenced by doc markup and rendered by qdoc/doc site pipeline.
- **Integration role:** Illustrates gradient concepts in docs.
- **Risks:** Binary asset drift; no semantic metadata beyond filename.
- **Study notes:** Cross-check neighboring qdoc text to ensure image and explanation still match.

### `sources/desktop/qtbase/src/gui/doc/images/paintsystem-movie.png`
- **Purpose:** Paint system image likely tied to “movie”/animated painting explanation.
- **Important symbols/config:** PNG with palette mode (`color type 3` visible), dimensions not reliably recoverable from this dump.
- **Dependencies:** Documentation includes it by path.
- **Integration role:** Example figure in GUI painting docs.
- **Risks:** Palette PNG can be sensitive to export/conversion changes; binary review difficulty.
- **Study notes:** Open rendered docs to confirm intended visual (especially if palette artifacts appear).

### `sources/desktop/qtbase/src/gui/doc/images/paintsystem-painterpath.png`
- **Purpose:** Paint system illustration likely for `QPainterPath` usage.
- **Important symbols/config:** PNG truecolor (`8-bit`, `color type 2`), small square-ish asset (exact size unclear from dump).
- **Dependencies:** Documentation references by filename.
- **Integration role:** Supports path/stroke/fill narrative in paint system docs.
- **Risks:** Non-diffable binary; potential stale export.
- **Study notes:** Verify if a vector source exists elsewhere to improve maintainability.

### `sources/desktop/qtbase/src/gui/doc/images/paintsystem-svg.png`
- **Purpose:** Paint system figure related to SVG rendering/interoperability.
- **Important symbols/config:** PNG RGBA (`color type 6`), dimensions ~`291x275`.
- **Dependencies:** Used by docs; may correspond to SVG topic page.
- **Integration role:** Visual demonstration in paint-system/SVG sections.
- **Risks:** Naming can be confused with true `.svg` sources; keep source/derived assets clear.
- **Study notes:** Confirm if this PNG is an export from an editable vector source.

### `sources/desktop/qtbase/src/gui/doc/images/plaintext-layout.webp`
- **Purpose:** Documentation image for plaintext layout behavior.
- **Important symbols/config:** WebP (`RIFF/WEBPVP8L`), lossless VP8L bitstream.
- **Dependencies:** Browser/doc renderer must support WebP.
- **Integration role:** Static doc illustration.
- **Risks:** Some older/offline tooling may handle PNG better than WebP; check compatibility with doc generation target.
- **Study notes:** Validate fallback strategy if docs are consumed in constrained environments.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-cmyk.png`
- **Purpose:** QColor documentation image for CMYK model.
- **Important symbols/config:** PNG truecolor (`8-bit`, `color type 2`), likely around `289x149`.
- **Dependencies:** QColor docs and any examples explaining CMYK mapping.
- **Integration role:** Visual reference for color-space explanation.
- **Risks:** Color-managed rendering differences across viewers can alter perceived output.
- **Study notes:** Confirm doc text notes that appearance may vary with display/profile.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-hsv.png`
- **Purpose:** QColor HSV model illustration.
- **Important symbols/config:** PNG truecolor (`8-bit`, `color type 2`), likely around `313x149`.
- **Dependencies:** QColor docs.
- **Integration role:** Supports HSV channel explanations.
- **Risks:** Potential inconsistency with related hue/saturation/value assets if regenerated separately.
- **Study notes:** Keep HSV/H/S/V images synchronized in style and scale.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-hue.png`
- **Purpose:** QColor hue scale/ramp illustration.
- **Important symbols/config:** PNG truecolor; large horizontal asset (height appears `313`, width unclear in dump due encoding noise).
- **Dependencies:** QColor documentation.
- **Integration role:** Shows hue progression for channel semantics.
- **Risks:** Channel-label mismatch risk if docs evolve but image does not.
- **Study notes:** Compare with saturation/value companion assets for axis consistency.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-rgb.png`
- **Purpose:** QColor RGB model illustration.
- **Important symbols/config:** PNG truecolor (`8-bit`, `color type 2`), likely around `289x149`.
- **Dependencies:** QColor docs.
- **Integration role:** Baseline color model graphic used in docs/tutorial narrative.
- **Risks:** Binary drift; unclear provenance of source artwork.
- **Study notes:** Track whether these are authored originals or exported derivatives.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-saturation.png`
- **Purpose:** Raster saturation-scale image for QColor docs.
- **Important symbols/config:** PNG (`IHDR` shows wide, short geometry; appears ~`379x80`), likely generated from vector counterpart.
- **Dependencies:** QColor documentation.
- **Integration role:** Display of saturation axis/range.
- **Risks:** PNG and SVG variants can diverge if only one is updated.
- **Study notes:** Prefer updating SVG first, then regenerate PNG consistently.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-saturation.svg`
- **Purpose:** Editable vector source for saturation ramp graphic.
- **Important symbols/config:**  
  - `linearGradient3346`: `#808080` → `#0000ff`  
  - `linearGradient3352`: references above via `xlink:href`, userSpace units, translated  
  - `rect3336`: main gradient bar  
  - Text labels: `"0"` and `"255"`
- **Dependencies:** SVG renderer; XML namespaces include `svg`, `xlink`, RDF metadata.
- **Integration role:** Source-of-truth style asset (likely rasterized for PNG in some workflows).
- **Risks:** Inkscape-style autogenerated IDs and transforms are brittle for manual edits.
- **Study notes:** Normalize IDs/coordinates if long-term manual maintenance is expected.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-value.png`
- **Purpose:** Raster value/lightness-scale image for QColor docs.
- **Important symbols/config:** PNG (wide, short gradient strip), likely black→white ramp counterpart to SVG.
- **Dependencies:** QColor docs.
- **Integration role:** Shows value channel scale.
- **Risks:** Possible mismatch with `qcolor-value.svg` if edited independently.
- **Study notes:** Keep PNG generation pipeline documented to avoid stale derivatives.

### `sources/desktop/qtbase/src/gui/doc/images/qcolor-value.svg`
- **Purpose:** Editable vector source for value ramp graphic.
- **Important symbols/config:**  
  - `linearGradient3346`: `#000000` → `#ffffff`  
  - `linearGradient3352`: linked gradient with transform  
  - `rect3336`: rendered bar  
  - Text labels: `"0"` and `"255"`
- **Dependencies:** Standard SVG + `xlink`; namespace-rich XML.
- **Integration role:** Canonical vector form for value scale in docs.
- **Risks:** Coordinate transforms and absolute-position text can be fragile if viewBox/layout changes.
- **Study notes:** If modernizing, remove legacy `xlink` usage and simplify transform stack where possible.

