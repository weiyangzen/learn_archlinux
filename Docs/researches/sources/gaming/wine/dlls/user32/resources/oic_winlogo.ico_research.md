# Research: sources/gaming/wine/dlls/user32/resources/oic_winlogo.ico

Source group: `group-019552-98d782f7c2d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user32/resources/oic_winlogo.ico`

- **Purpose**
  - Final multi-resolution Windows icon container for the `oic_winlogo` asset (used as a packaged runtime resource format).

- **Important symbols/configuration**
  - ICO header: `type=1`, `count=10` images.
  - Contains these frames (directory entries):
    - `48x48` at `8bpp`, `4bpp`, `32bpp`
    - `32x32` at `8bpp`, `4bpp`, `32bpp`
    - `16x16` at `8bpp`, `4bpp`, `32bpp`
    - `256x256` at `32bpp` (stored as PNG payload, starts with `89 50 4E 47`)
  - Mixed encoding:
    - Most frames are classic BMP/DIB-in-ICO blocks.
    - One frame (`256x256`) is PNG-compressed inside ICO.
  - Embedded PNG text metadata includes `date:create` / `date:modify` (`2018-04-20`).

- **Dependencies**
  - Consumers must support standard ICO parsing, including mixed DIB + PNG icon entries.
  - Alpha behavior depends on loader handling of 32bpp ICO frames and PNG alpha correctly.

- **Integration role**
  - Binary artifact likely consumed directly by resource loading paths and/or build packaging for `user32` resources.
  - Provides fallback compatibility across color depths and icon sizes.

- **Risks**
  - Binary asset is hard to diff/review semantically.
  - Regeneration can cause accidental metadata/byte-level churn.
  - Older/limited icon decoders may skip PNG-in-ICO entry and fall back to lower-resolution frames.
  - Multiple depth variants increase chance of visual mismatch between sizes.

- **Study notes**
  - Useful validation checks: enumerate ICO entries, verify each frame decodes, and compare per-size visual consistency.
  - If editing source art, confirm all depth/size variants are regenerated coherently (not only one frame).

---

## `sources/gaming/wine/dlls/user32/resources/oic_winlogo.svg`

- **Purpose**
  - Authoring/source asset for the same icon family, with explicit per-size composition and embedded preview/export rasters.

- **Important symbols/configuration**
  - Canvas: `width="632"`, `height="272"`.
  - Editor metadata: Inkscape `0.92.3`.
  - Large `<defs>` block with many reusable gradients/filters (notably Gaussian blur filters `filter3391`, `filter3391-9`).
  - Naming scheme indicates size/depth targets:
    - Embedded raster `<image>` nodes: `icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:32-4`, `icon:16-8`, `icon:16-4`.
    - Placeholder rects: `icon:48-32`, `icon:32-32`, `icon:16-32`, `icon:256-32`.
  - Vector groups for rendered icon geometry:
    - `g3985` (48-style geometry), `g3967` (32-style), `g3353` (16-style), `g1174` (scaled large variant, transform matrix `5.33...`).

- **Dependencies**
  - SVG renderer support for:
    - gradients/radial gradients,
    - filters (Gaussian blur),
    - `xlink:href` references,
    - data-URI embedded PNGs.
  - Inkscape-specific metadata is present for editing workflows.

- **Integration role**
  - Serves as maintainable source-of-truth artwork from which ICO-size/depth assets can be derived.
  - Co-locates vector definitions and embedded raster variants for legacy depth targets.

- **Risks**
  - File is complex and highly duplicated (many gradient aliases and repeated geometry), making manual edits error-prone.
  - Embedded base64 PNGs and vector groups can drift out of sync.
  - Uses legacy `xlink:href`; strict SVG2-only tooling may warn.
  - Filter/gradient rendering can vary slightly across toolchains.

- **Study notes**
  - For future maintenance, treat ID naming (`icon:<size>-<depth>`) as the extraction contract.
  - Prefer scripted export/verification of all target sizes/depths after edits to avoid silent regressions.

