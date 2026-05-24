# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Bug Catcher Konqi.png

Source group: `group-012602-101a99c57925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/users/avatars/Boss Konqi.png`

- **Purpose**: Static PNG avatar asset for Plasma Users KCM avatar picker (Konqi “support-business” variant per embedded source comment URL).
- **Important symbols/config**
  - PNG chunks present: `IHDR`, `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `tEXt`, `IDAT`, `IEND`.
  - `IHDR`: `600x600`, `8-bit`, color type `6` (RGBA).
  - Embedded metadata:
    - Source comment: `https://community.kde.org/File:Mascot_konqi-support-business.png`
    - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
    - `software`: `ImageMagick 6.7.7-10 (2017-05-26)`.
- **Dependencies**: Runtime PNG decode via Qt/KImageFormats/libpng stack; selected by avatar UI logic in Users KCM.
- **Integration role**: One selectable built-in avatar image; filename with space is part of resource path conventions.
- **Risks**
  - Binary-only diffs are opaque and large in Git.
  - Filename spaces can break fragile scripts if paths are not quoted.
  - Metadata/provenance must remain consistent with project licensing expectations.
- **Study notes**: Validate with `pngcheck -v` / `exiftool`; if optimizing, ensure visual identity unchanged and alpha preserved.

---

## `sources/desktop/plasma-workspace/kcms/users/avatars/Bug Catcher Konqi.png`

- **Purpose**: Static PNG avatar asset (Konqi “support-bughunt” variant from embedded source comment URL).
- **Important symbols/config**
  - Standard PNG structure/chunks similar to above.
  - `IHDR`: `599x599`, `8-bit`, RGBA (`color type 6`).
  - Embedded metadata:
    - Source comment: `https://community.kde.org/File:Mascot_konqi-support-bughunt.png`
    - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
    - `software`: `ImageMagick 6.7.7-10 (2014-03-06)`.
- **Dependencies**: Same image decode/render pipeline in Plasma/KCM avatar selector.
- **Integration role**: Additional themed avatar option in default avatar set.
- **Risks**
  - Slightly non-round dimension (`599`) vs many assets at `600`; can matter for strict layout assumptions.
  - Thumbnail metadata width/height fields differ from `IHDR`; treat `IHDR` as authoritative.
- **Study notes**: Check UI scaling/cropping behavior for odd dimensions; verify no accidental metadata-driven logic exists.

---

## `sources/desktop/plasma-workspace/kcms/users/avatars/Card Shark Konqi.png`

- **Purpose**: Static PNG avatar asset (Konqi “app-game” variant per embedded source comment URL).
- **Important symbols/config**
  - PNG with same chunk family (`IHDR`…`IEND`).
  - `IHDR`: `600x600`, `8-bit`, RGBA.
  - Embedded metadata:
    - Source comment: `https://community.kde.org/File:Mascot_konqi-app-game.png`
    - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
    - `software`: `ImageMagick 6.7.7-10 (2016-11-29)`.
- **Dependencies**: Qt/KDE image loading path for avatar resources.
- **Integration role**: Built-in avatar variant in Users KCM asset bundle.
- **Risks**
  - Binary asset updates can regress quality/transparency silently.
  - Inconsistent naming conventions (spaces/case) may complicate packaging or scripted processing.
- **Study notes**: Keep naming/path exact; if compressing/normalizing metadata, re-test avatar discovery and rendering in KCM.

