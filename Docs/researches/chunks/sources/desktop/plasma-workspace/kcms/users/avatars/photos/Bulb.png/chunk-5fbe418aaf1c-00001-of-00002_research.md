### CHUNK Research Notes — `sources/desktop/plasma-workspace/kcms/users/avatars/photos/Bulb.png` (chunk `00001/00002`)

- **Purpose**
  - Binary PNG image asset, likely one of the built-in avatar/photo choices for Plasma Users KCM (`avatars/photos`).

- **Important symbols/configuration observed in this chunk**
  - PNG signature present (`\x89PNG\r\n\x1a\n`), so format is standard PNG.
  - `IHDR` indicates **512x512** pixels (`0x0200 x 0x0200`), **8-bit**, **color type 2 (RGB)**.
  - `pHYs` shows X/Y density `0x0B12` (2834 px/m), roughly **72 DPI**.
  - `iCCP` chunk present with profile name **“Photoshop ICC profile”** (embedded color profile, compressed).
  - `cHRM` chunk present (chromaticity metadata).
  - `IDAT` chunk begins in this view; pixel payload is compressed and not human-readable.

- **Dependencies / runtime behavior**
  - Depends on PNG decoding in the UI/image stack (Qt/KImage/etc.).
  - Optional dependency on color-management behavior for honoring embedded ICC profile.

- **Integration role**
  - Packaged visual resource, not executable logic.
  - Consumed by avatar-selection UI; likely loaded by file path/resource enumeration in the Users KCM.

- **Risks / maintenance concerns**
  - Large embedded ICC metadata can increase asset size and decode overhead.
  - Color appearance may differ across environments if ICC/chromaticity handling is inconsistent.
  - Binary assets are hard to diff-review; accidental recompression/metadata changes can be noisy.

- **Study notes / next checks**
  - Use `pngcheck -v` or `exiftool` to list full chunk table and confirm metadata boundaries.
  - Compare optimized variants (`oxipng/pngcrush`) if size reduction is desired without visible quality change.
  - Validate whether ICC/chromaticity metadata is actually needed for this UI context before stripping.
