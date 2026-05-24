# Research: sources/virtualization-containers/podman/logo/podman-logo-source.svg

Source group: `group-034659-d3db4dc9be52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/logo/podman-logo-source.svg`

- **Purpose**
  - Canonical vector source for the Podman wordmark + mascot logo composition.
  - Editable master asset (likely created in Inkscape) used for generating raster exports.

- **Important symbols / configuration**
  - Root SVG: `viewBox="0 0 228.25899 61.226642"`, explicit pixel size `862.71112 x 231.40778`.
  - `<defs>` includes reusable markers (`marker5584`, `DiamondS`, `DotL`) and `clipPath81511`.
  - Main content under `layer1` with transformed groups:
    - `text10671` (`aria-label="podman"`) where lettering is converted to `<path>` outlines (not live text).
    - `g10987`/`g10985` contains mascot drawing and decorative strokes.
  - Palette is hard-coded in many shape styles, notably:
    - Purple `#892ca0`
    - Blue `#3c6eb4`
    - Grays `#60605b`, `#808080`, `#cccccc`, `#e7e8e9`, `#a7a9ac`.

- **Dependencies**
  - Any SVG-capable renderer.
  - Inkscape-origin metadata/IDs are present; no runtime code dependencies.
  - Font names (e.g., Montserrat) appear in style metadata, but glyphs are already path data.

- **Integration role**
  - Source-of-truth for branding asset in `sources/virtualization-containers/podman/logo/`.
  - Upstream for PNG/other export formats.

- **Risks**
  - Large amount of absolute path data + nested transforms makes manual edits error-prone.
  - Color/style duplication across many elements can cause inconsistency during tweaks.
  - Optimizers/minifiers may remove IDs/metadata that design workflows might still rely on.

- **Study notes**
  - Prefer editing in Inkscape and re-exporting rather than hand-editing path coordinates.
  - If branding updates are needed, centralize color changes carefully (many repeated inline styles).
  - Validate final geometry after edits because clipping + transforms are heavily used.

---

## FILE: `sources/virtualization-containers/podman/logo/podman-logo.png`

- **Purpose**
  - Rasterized logo artifact for contexts that need PNG instead of SVG (docs, previews, compatibility).

- **Important symbols / configuration**
  - PNG signature and standard chunk structure (`IHDR`, `IDAT`, `IEND`).
  - From header bytes in provided dump:
    - Dimensions: **823 x 229**
    - Bit depth: **8**
    - Color type: **6 (RGBA)**
  - Metadata chunks include:
    - `tEXt Software=www.inkscape.org`
    - `pHYs` indicating pixel density (commonly ~96 DPI in Inkscape exports).

- **Dependencies**
  - Any PNG decoder/viewer; no app/runtime library dependency.
  - Produced by an external graphics pipeline (Inkscape export from vector source).

- **Integration role**
  - Ready-to-use binary deliverable alongside SVG source.
  - Likely consumed where fixed-size raster images are preferable or required.

- **Risks**
  - Binary file: hard to diff/review, easy to accidentally corrupt.
  - Potential drift from SVG source if re-export process is inconsistent.
  - Larger repo footprint versus vector-only usage.

- **Study notes**
  - Treat this as generated output; edit SVG first, then regenerate PNG.
  - Keep export settings stable (size, DPI, color profile) to avoid noisy binary churn.
  - Verify transparency/background behavior in target consumers (RGBA asset).

