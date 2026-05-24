# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Journalist Konqi.png

Source group: `group-012603-6e81d5cdce2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/users/avatars/Hacker Konqi.png`

- **Purpose**
  - Static PNG avatar asset for the Users KCM avatar set; themed Konqi variant (“Hacker”).
  - Intended for UI selection/display, not executable logic.

- **Important symbols/configuration (from PNG chunks/metadata)**
  - PNG with `IHDR`, `IDAT`, `IEND`; color mode appears RGBA (`bit depth 8`, `color type 6`).
  - Ancillary chunks present: `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`.
  - Embedded text metadata:
    - `author`: Tyson Tan
    - `comment`: source URL points to KDE community file `Mascot_konqi-app-dev.png`
    - `software`: ImageMagick 6.7.7-10
    - `date:create` / `date:modify`: `2019-06-20T15:56:06+00:00`
    - `Thumb::*` fields include width/height and thumbnail size tags.

- **Dependencies**
  - Runtime dependency is only PNG decoding/rendering in KDE/Qt image stack.
  - No code symbols, no dynamic linkage from this file itself.

- **Integration role**
  - Bundled resource under `kcms/users/avatars`; consumed by avatar picker and profile image display paths.

- **Risks**
  - Binary asset: poor diffability/reviewability.
  - Embedded metadata can add non-functional churn and reproducibility noise.
  - License terms are not embedded as explicit legal text in this blob; compliance depends on external packaging/docs.

- **Study notes**
  - Verify actual pixel dimensions via tooling (`file`, `identify`) since text dump includes lossy characters.
  - Trace exact references in QML/resource lists to confirm current usage path.
  - Check whether metadata stripping is acceptable for package size/reproducible builds.

---

## FILE: `sources/desktop/plasma-workspace/kcms/users/avatars/Journalist Konqi.png`

- **Purpose**
  - Static PNG avatar asset for Users KCM; themed Konqi variant (“Journalist”).

- **Important symbols/configuration (from PNG chunks/metadata)**
  - PNG structure includes `IHDR`/`IDAT`/`IEND`; appears RGBA 8-bit.
  - `IHDR` indicates square dimensions (`0x257 x 0x257`, i.e. 599x599 in the header view).
  - Ancillary chunks: `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`.
  - Embedded text metadata:
    - `author`: Tyson Tan
    - `comment`: KDE community source `Mascot_konqi-commu-journalist.png`
    - `software`: ImageMagick 6.7.7-10
    - `date:create` / `date:modify`: `2019-06-20T15:56:06+00:00`
    - `Thumb::*` fields with alternate width/height/size tags.

- **Dependencies**
  - Same as above: image decoding/rendering only; no executable behavior.

- **Integration role**
  - Packaged avatar option in the same KCM avatar catalog; selected and rendered in account UI flows.

- **Risks**
  - Same binary-review and metadata-churn concerns as other avatar assets.
  - Possible inconsistency between `IHDR` dimensions and embedded `Thumb::*` metadata can confuse tooling if metadata is treated as authoritative.

- **Study notes**
  - Confirm whether upstream/source dimensions were transformed during packaging.
  - Validate load-time scaling/cropping behavior in avatar UI for this specific asset.
  - Keep license/provenance mapped in adjacent manifest/license files, not only in PNG text chunks.

