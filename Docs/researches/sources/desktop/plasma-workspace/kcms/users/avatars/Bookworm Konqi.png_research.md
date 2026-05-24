# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Bookworm Konqi.png

Source group: `group-012601-a6c0ee041d3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/users/avatars/Artist Konqi.png`

- **Purpose**: Raster avatar asset (Konqi “Artist” variant) under Plasma users KCM avatar bundle.
- **Important symbols/configuration**:
  - PNG signature + standard chunks: `IHDR`, `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`.
  - `IHDR`: RGBA (`color type 6`), 8-bit, **599×599**.
  - Embedded text metadata:
    - `author`: Tyson Tan
    - `comment`: source URL points to KDE community file page for mascot graphics
    - `date:create` / `date:modify`: 2019-06-20T15:56:06+00:00
    - `software`: ImageMagick 6.7.7-10 (2017 build string)
- **Dependencies**: Any PNG-capable image loader in Qt/KDE stack; no code-level deps inside file.
- **Integration role**: Candidate selectable default avatar in `kcms/users/avatars`; likely loaded by user-account UI for profile picture selection.
- **Risks**:
  - Binary asset is large/opaque in review diffs.
  - Embedded metadata includes external source URL and tool/version strings (license/provenance should be tracked elsewhere too).
  - Thumbnail metadata dimensions differ from IHDR-scale expectations, so stale embedded thumb fields are possible.
- **Study notes**:
  - Validate where this exact filename is referenced in model/list files.
  - Confirm package/install rules include this file and preserve alpha channel.

## `sources/desktop/plasma-workspace/kcms/users/avatars/Bookworm Konqi.png`

- **Purpose**: Raster avatar asset (Konqi “Bookworm/Support document” variant) for the same users KCM avatar set.
- **Important symbols/configuration**:
  - Standard PNG chunk flow present; large `IDAT` payload.
  - `IHDR`: RGBA, 8-bit, **600×600**.
  - Embedded text metadata:
    - `author`: Tyson Tan
    - `comment`: source URL points to KDE community file page for support-document mascot
    - `date:create` / `date:modify`: 2019-06-20T15:56:06+00:00
    - `software`: ImageMagick 6.7.7-10 (2014 build string)
- **Dependencies**: Standard PNG decoding path in KDE/Qt runtime.
- **Integration role**: Additional predefined avatar option surfaced in user avatar picker.
- **Risks**:
  - Same binary-review and provenance visibility concerns as above.
  - Metadata/tooling timestamps differ from other avatar files; normalization may be needed for reproducible packaging.
- **Study notes**:
  - Compare with neighboring avatar assets for consistent dimensions/naming.
  - If reproducibility matters, strip or normalize non-essential PNG text/thumbnail metadata.

