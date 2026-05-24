# Research: sources/virtualization-containers/libvirt/docs/logos/logo-banner-light-256.png

Source group: `group-029552-00e62dd2f81b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/docs/logos/README.rst`

- **Purpose**
  - Canonical usage/build guide for libvirt logo assets under `docs/logos`.
  - Defines logo variants (`base`, `square`, `square-powered`, `banner-light`, `banner-dark`, sticker forms) and intended contexts.

- **Important symbols/config**
  - Explicitly says **do not use** `logo-base.svg` directly.
  - Declares target bitmap sizes for each variant.
  - Prescribes PNG export workflow: render SVG at width `1024` in GIMP, then downscale with **Cubic** for quality.
  - Notes Inkscape anti-aliasing is considered too soft for final PNG exports.

- **Dependencies**
  - Inkscape (master SVG authoring).
  - Overpass font.
  - GIMP for raster output.
  - StickerConstructorSpec reference for sticker formats.

- **Integration role**
  - Documentation and release-process anchor for brand assets.
  - Helps contributors regenerate consistent PNGs from SVG masters.

- **Risks**
  - Possible drift between declared bitmap sizes and actual committed PNG dimensions/exports.
  - Process is manual; reproducibility depends on humans following exact export steps.

- **Study notes**
  - Treat this file as source-of-truth for semantics and intended usage.
  - Validate current binaries against documented size claims during audits.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-dark-256.png`

- **Purpose**
  - Rasterized dark-text banner logo for small/medium usage.

- **Important symbols/config**
  - PNG binary (`IHDR` indicates RGBA, 8-bit/channel).
  - Encoded dimensions appear to be `256 x 87` from header bytes.

- **Dependencies**
  - Consumed by docs/pages/image tooling; no code-level symbols.

- **Integration role**
  - Prebuilt artifact referenced by logo docs for dark-on-light contexts.

- **Risks**
  - Binary-only asset: hard to diff/review.
  - Header-observed height may not match README-stated height (`256x92`), suggesting possible doc/artifact mismatch.

- **Study notes**
  - Verify dimensions with `file`/image metadata before assuming README dimensions are current.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-dark-800.png`

- **Purpose**
  - Larger rasterized dark-text banner logo for high-resolution placements.

- **Important symbols/config**
  - PNG binary, RGBA 8-bit.
  - Header indicates approx `800 x 271`.

- **Dependencies**
  - Used as static documentation/branding asset.

- **Integration role**
  - High-res companion to the 256px dark banner export.

- **Risks**
  - Binary drift and review opacity.
  - Potential dimension mismatch vs README (`800x286` listed there).

- **Study notes**
  - Cross-check this file with SVG export settings; doc may lag actual generated artifacts.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-dark.svg`

- **Purpose**
  - Master vector source for dark banner logo (text dark, intended for light backgrounds).

- **Important symbols/config**
  - Inkscape-authored SVG with extensive `<defs>`:
    - Filters: `filter5799` (Drop Shadow), `filter5576` (Ridged Border).
    - Masks: `mask3913`, `mask4168`, `mask4481`.
    - Gradients: `linearGradient3821/3985/3301`, `radialGradient3548/3552/4507`.
  - Key groups/objects:
    - `g6251`, nested `g4988`/`g5736` for tin illustration layers.
    - Text elements use **Overpass Bold**; `lib` + `virt` + `VIRTUALIZATION API`.
  - Color direction: dark teal/gray palette plus light “lib” text and dark right-side text.

- **Dependencies**
  - Overpass font availability for faithful rendering.
  - SVG renderer support for masks/filters/gradients (Inkscape fidelity highest).

- **Integration role**
  - Primary editable source used to generate dark PNG outputs.

- **Risks**
  - Complex filter/mask stack can render differently across engines.
  - Font substitution risk if Overpass missing.
  - Hard to maintain manually due many auto-generated IDs and transforms.

- **Study notes**
  - For deterministic outputs, use pinned Inkscape toolchain/font set.
  - Keep SVG as authoritative; PNGs should be derived artifacts.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-light-256.png`

- **Purpose**
  - Rasterized light-text banner logo for dark backgrounds (small/medium size).

- **Important symbols/config**
  - PNG binary, RGBA 8-bit.
  - Header suggests `256 x 87`.

- **Dependencies**
  - Static artifact referenced by docs and downstream consumers.

- **Integration role**
  - Light variant counterpart of dark 256 banner export.

- **Risks**
  - Binary-only review limitations.
  - Possible README size drift (`256x92` documented).

- **Study notes**
  - Validate this against `logo-banner-light.svg` render/export pipeline.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-light-800.png`

- **Purpose**
  - High-resolution rasterized light-text banner logo.

- **Important symbols/config**
  - PNG binary, RGBA 8-bit.
  - Header suggests `800 x 271`.

- **Dependencies**
  - Static branding/documentation asset.

- **Integration role**
  - Large-size light banner used where higher pixel density is needed.

- **Risks**
  - Potential mismatch with README’s `800x286` claim.
  - Non-textual diffing complicates review/traceability.

- **Study notes**
  - Prefer regenerating from SVG in controlled workflow to avoid silent quality drift.

---

## FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-banner-light.svg`

- **Purpose**
  - Master vector source for light banner logo (text light, intended for dark backgrounds).

- **Important symbols/config**
  - Same structural composition as dark variant:
    - Filters/masks/gradients (`filter5799-39`, `filter5576-1`, `mask3913-9`, etc.).
    - Main logo geometry and fish/tin illustration in grouped layers.
  - Text styling differs from dark SVG:
    - `virt` and “VIRTUALIZATION API” filled with light gray (`#e6e6e6`), matching dark-background usage intent.
  - Inkscape metadata and transforms indicate it is a derived sibling of dark banner source.

- **Dependencies**
  - Overpass font.
  - SVG filter/mask-compatible renderer; Inkscape expected for exact fidelity.

- **Integration role**
  - Authoritative editable source for light PNG outputs (`256`, `800` variants).

- **Risks**
  - Same renderer/font reproducibility risks as dark SVG.
  - Parallel maintenance of dark/light SVGs can diverge unintentionally.

- **Study notes**
  - Compare with dark SVG mainly by text fill/style and minor transform metadata.
  - For maintainability, consider documenting a single parameterized source workflow if future edits are frequent.

