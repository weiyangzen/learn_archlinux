## CHUNK Research Notes — `sources/desktop/plasma-workspace/kcms/users/avatars/photos/Fish.png` (bytes 0–262144)

### Purpose
Binary PNG asset for a user avatar option (`Fish`) in Plasma’s Users KCM photo set.

### Important symbols/configuration seen in this chunk
- PNG signature present.
- `IHDR` shows:
  - Width: `512`
  - Height: `512`
  - Bit depth: `8`
  - Color type: `6` (RGBA)
- `pHYs` present (`2835 x 2835` pixels/meter, typical ~72 DPI metadata).
- Embedded color metadata:
  - `iCCP` chunk with **“Photoshop ICC profile”**
  - `cHRM` chunk present
- Large `IDAT` compressed image stream begins and continues through this chunk.

### Dependencies
- Consumed by PNG-capable image loaders (e.g., Qt image plugins/libpng path in desktop stack).
- Relies on color-management-aware rendering if ICC/cHRM metadata is honored.

### Integration role
- Static UI/content asset, likely displayed in avatar picker for KDE Plasma user settings.
- No runtime logic; selected/loaded by higher-level KCM resource discovery.

### Risks
- Binary corruption risk during edits/merges (especially with text-based tooling).
- Color/profile inconsistencies across platforms if ICC handling differs.
- Asset bloat/perf risk if unnecessarily large for UI thumbnails.

### Study notes
- This is a **partial file view**; tail chunks (e.g., `IEND`) are not guaranteed visible here.
- For full verification: run `pngcheck -v` and inspect dimensions/profile with `identify -verbose` or equivalent.
- If optimizing, keep visual parity while checking alpha edges and metadata retention.
