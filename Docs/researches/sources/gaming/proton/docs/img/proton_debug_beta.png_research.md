# Research: sources/gaming/proton/docs/img/proton_debug_beta.png

Source group: `group-017920-ff31fc4450ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/docs/img/proton_debug_beta.png`

- **Purpose**: Binary PNG asset for Proton docs; filename suggests it illustrates a “debug beta” workflow/state.
- **Important symbols/configuration**:
  - PNG chunks present: `IHDR`, `iCCP`, `iTXt` (XMP), `pHYs`, `tIME`, `IDAT`, `IEND`.
  - `IHDR`: `842x601`, `8-bit`, `RGB` (`color type 2`, no alpha channel).
  - XMP/EXIF metadata indicates edit/export via **GIMP 2.10.38 (Linux)**.
  - Metadata timestamps around **2024-08-26 17:48:31 +03:00**.
  - `pHYs` indicates ~72 DPI (`2835 x 2835` pixels/meter).
- **Dependencies**:
  - Any Markdown/ReST docs that reference this path.
  - Standard PNG rendering support in browsers/docs site pipeline.
- **Integration role**:
  - Static documentation screenshot; likely used to visually confirm UI steps in Proton setup/debug instructions.
- **Risks**:
  - UI screenshots can become stale as Steam/Proton UI changes.
  - No alpha may reduce compositing flexibility.
  - Binary asset changes are hard to diff in review.
- **Study notes**:
  - Verify where referenced via `rg "proton_debug_beta.png"`.
  - Use `exiftool` / `pngcheck -v` for metadata and chunk validation.
  - Confirm adjacent doc text still matches current UI behavior.

## `sources/gaming/proton/docs/img/proton_properties.png`

- **Purpose**: Binary PNG asset for Proton docs; filename suggests it shows a “Proton properties” screen.
- **Important symbols/configuration**:
  - PNG chunks present: `IHDR`, `iCCP`, `iTXt` (XMP), `pHYs`, `tIME`, `IDAT`, `IEND`.
  - `IHDR`: `928x502`, `8-bit`, `RGB` (`color type 2`, no alpha channel).
  - XMP/EXIF metadata indicates edit/export via **GIMP 2.10.38 (Linux)**.
  - Metadata timestamps around **2024-08-26 17:47:55 +03:00**.
  - `pHYs` indicates ~72 DPI.
- **Dependencies**:
  - Docs source files that embed this image.
  - PNG-capable docs renderer/browser.
- **Integration role**:
  - Static screenshot supporting Proton configuration/property documentation.
- **Risks**:
  - Drift risk: screenshot may no longer match current Steam UI/options.
  - Binary size/reviewability tradeoff for repo history.
  - Potential accessibility gap if alt text in docs is weak/missing.
- **Study notes**:
  - Locate all references with `rg "proton_properties.png"`.
  - Cross-check doc instructions against what this image is meant to show.
  - Keep screenshot pair (`proton_properties` + `proton_debug_beta`) synchronized when UI updates.

