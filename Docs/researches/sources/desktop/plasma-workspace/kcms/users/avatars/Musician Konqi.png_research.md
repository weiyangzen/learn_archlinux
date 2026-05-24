# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Musician Konqi.png

Source group: `group-012606-fce23cd9621e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/users/avatars/Musician Konqi.png`

**Purpose**
- Raster avatar asset for Plasma’s Users KCM avatar set.
- Filename and embedded comment indicate this is a “Musician Konqi” mascot variant intended for user profile selection.

**Important Symbols / Configuration (from PNG metadata/chunks)**
- PNG `IHDR`: `600 x 600`, `8-bit`, color type `6` (RGBA).
- Embedded text chunks include:
- `author`: `Tyson Tan`
- `comment`: source reference to KDE Community mascot file (`Mascot_konqi-app-multimedia.png`)
- `date:create` and `date:modify`: `2019-06-21T08:46:47+00:00`
- `software`: `ImageMagick 6.7.7-10`
- Standard PNG chunks present (`gAMA`, `cHRM`, `pHYs`, `tIME`, `IDAT`, `IEND`), plus thumbnail-related text keys.

**Dependencies**
- Consumed by desktop UI code that loads avatar image files (Qt/KDE image handling stack).
- No code-level API in this file; dependency is purely asset-loading by the avatar picker.

**Integration Role**
- Lives under `kcms/users/avatars`, so it participates as a selectable built-in avatar in the user management module.
- Naming and placement are the integration mechanism (file discovery by avatar directory scanning).

**Risks**
- Binary asset: difficult to diff/review in normal code review workflows.
- Path contains a space (`Musician Konqi.png`), which can break scripts if not correctly quoted.
- Provenance is hinted via metadata comment, but license is not embedded in-file; compliance depends on repository-level licensing/docs.

**Study Notes**
- If auditing or regenerating assets, preserve alpha channel and dimensions (`600x600`) to avoid UI scaling regressions.
- Keep metadata/provenance traceability (author/source) when re-exporting.
- For automated checks, treat this as non-source binary and validate via hash/size/dimensions rather than text diff.

