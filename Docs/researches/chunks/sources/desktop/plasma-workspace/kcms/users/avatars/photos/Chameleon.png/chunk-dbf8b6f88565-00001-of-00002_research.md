## CHUNK Notes — `sources/desktop/plasma-workspace/kcms/users/avatars/photos/Chameleon.png` (bytes `0-262144`)

### Purpose
- This chunk is binary image asset data for a PNG avatar (`Chameleon.png`), not source code.
- It appears intended for UI/user-profile avatar selection in Plasma Workspace KCM users module.

### Important detectable structure/config
- PNG signature and standard chunking are present.
- `IHDR` indicates:
  - Width: `512`
  - Height: `512`
  - Bit depth: `8`
  - Color type: `2` (RGB, no alpha channel)
- `pHYs` chunk is present (`2834` px/m), typically ~72 DPI metadata.
- `iCCP` chunk exists with label `Photoshop ICC profile` (embedded color profile).
- `cHRM` chunk exists (chromaticity metadata).
- `IDAT` contains compressed pixel stream (large binary payload).

### Dependencies
- Depends on PNG decoding support in the runtime/toolkit (Qt/image plugins).
- Color rendering may depend on ICC/profile-aware image pipeline.

### Integration role
- Acts as static resource consumed by avatar UI; no runtime logic or symbols.
- Likely loaded via resource paths or filesystem scanning in avatar picker flow.

### Risks
- Binary corruption risk (single-byte damage can break decode).
- Embedded ICC/chromaticity can cause appearance differences across platforms/viewers.
- Large binary diffs are hard to review; provenance/license of artwork should be verified separately.

### Study notes
- Validate with `pngcheck`/`file`/`exiftool` for full chunk integrity and metadata.
- If consistency issues appear, test rendering with and without color management.
- Because this is CHUNK `00001/00002`, full-file confirmation should include the second chunk and final `IEND` integrity.
