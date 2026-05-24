# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Messenger Konqi.png

Source group: `group-012605-5a6da9ba0c73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/users/avatars/Mechanic Konqi.png`

- **Purpose**: Raster avatar asset (Konqi variant) for Plasma Workspace user-avatar UI, inferred from path (`kcms/users/avatars`) and filename.
- **Important symbols/configuration (PNG chunks)**:
  - Core chunks present: `IHDR`, `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, large `IDAT`, `IEND`.
  - Embedded text metadata:
    - `author`: `Tyson Tan`
    - `comment`: source URL `https://community.kde.org/File:Mascot_konqi-app-utilities.png`
    - `date:create` / `date:modify`: `2019-06-20T15:56:06+00:00`
    - `software`: `ImageMagick 6.7.7-10 2016-11-29 Q16`
    - Thumbnail tags include `Thumb::Image::Width=3616`, `Thumb::Image::height=3340`, `Thumb::Size=946KB`
- **Dependencies**: Any PNG-capable image loader/render path in KDE/Qt stack; no code-level runtime dependency beyond image decoding.
- **Integration role**: One selectable preset avatar image in the users KCM avatar set.
- **Risks**:
  - Binary asset: hard to diff/review semantically in PRs.
  - Provenance/licensing must stay aligned with upstream KDE community source.
  - Possible metadata inconsistency/confusion (embedded thumbnail dimensions vs displayed `IHDR` bytes in this dump).
- **Study notes**:
  - Confirm where avatar files are enumerated (CMake/qrc/model list) to ensure this filename is actively wired.
  - Consider whether thumbnail/author metadata should be preserved or stripped for reproducibility/package size policy.

---

## `sources/desktop/plasma-workspace/kcms/users/avatars/Messenger Konqi.png`

- **Purpose**: Raster avatar asset (Konqi messenger/mail themed), inferred from filename and same avatar directory.
- **Important symbols/configuration (PNG chunks)**:
  - Core chunks present: `IHDR`, `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, large `IDAT`, `IEND`.
  - Embedded text metadata:
    - `author`: `Tyson Tan`
    - `comment`: source URL `https://community.kde.org/File:Mascot_konqi-commu-mail.png`
    - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
    - `software`: `ImageMagick 6.7.7-10 2017-05-26 Q16`
    - Thumbnail tags include `Thumb::Image::Width=2480`, `Thumb::Image::height=3508`, `Thumb::Size=925KB`
- **Dependencies**: PNG decoding/rendering in the UI path that shows available avatars.
- **Integration role**: Another preset avatar choice in the same KCM avatar collection.
- **Risks**:
  - Binary-only changes reduce auditability.
  - Embedded metadata includes external-source pointers; licensing/provenance should be retained/verified.
  - Thumbnail metadata may not match practical display dimensions; could confuse tooling.
- **Study notes**:
  - Track whether this asset is loaded by direct filename convention or explicit registration.
  - If asset pipeline normalizes images, verify whether ImageMagick-generated metadata is intentional.

