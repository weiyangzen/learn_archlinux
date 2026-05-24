## CHUNK Notes — `sources/desktop/plasma-workspace/kcms/users/avatars/photos/Sunflower.png` (partial binary view)

### Purpose
Static avatar image asset used by Plasma’s Users KCM avatar/photo set (inferred from path and filename).

### Important symbols / configuration (from visible PNG chunks)
- `IHDR`: appears to declare **512x512** image size (`0x0200 x 0x0200`), **8-bit**, **color type 2** (RGB, no alpha).
- `pHYs`: `2834 x 2834` pixels/meter (~72 DPI).
- `iCCP`: embedded **“Photoshop ICC profile”** chunk is present.
- `cHRM`: chromaticity chunk present.
- `IDAT`: large compressed pixel data block starts in this chunk view.

### Dependencies
- Runtime dependency is PNG decoding support in Qt/KDE image loading paths.
- Color management behavior may depend on whether ICC profiles are honored by the rendering path.

### Integration role
- One predefined selectable avatar in:
  - `plasma-workspace/kcms/users/avatars/photos/`
- Likely loaded by avatar picker UI and displayed at various scaled sizes.

### Risks
- Embedded ICC profile can increase asset size and decode overhead.
- RGB (no alpha) may limit blending flexibility vs transparent assets.
- If ICC handling differs across environments, color appearance could vary.

### Study notes
- This is a **partial chunk**; visual correctness and full chunk list are not verifiable here.
- Follow-up checks:
  - `pngcheck -v` / `identify -verbose` for full metadata and integrity.
  - Compare file size and profile usage with peer avatar assets.
  - Consider optimization (`oxipng`/`pngcrush`) if size matters, while preserving intended color profile.
