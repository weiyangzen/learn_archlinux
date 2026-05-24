# Research: sources/desktop/plasma-workspace/kcms/users/avatars/PC Builder Konqi.png

Source group: `group-012608-fa067edc5f21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/users/avatars/PC Builder Konqi.png`

- **Purpose**: Avatar artwork asset (Konqi “PC Builder” variant) used in the users KCM avatar set.
- **Important format/config**:
  - PNG with `IHDR` = **600x600**, **8-bit RGBA** (`color type 6`).
  - Includes color/profile chunks (`gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`) and multiple `tEXt` metadata entries.
  - Metadata shows:
    - `author`: Tyson Tan
    - `comment` source URL: KDE community file for hardware Konqi
    - `date:create` / `date:modify`: **2019-06-20T15:56:05+00:00**
    - `software`: ImageMagick 6.7.7-10 (2017-05-26)
    - `Thumb::*` fields (including `Width=2480`, `height=3508`, `Size=966KB`)
- **Dependencies**: Standard PNG decoding in the desktop stack; no code-level symbols in-file.
- **Integration role**: Static selectable avatar image under `kcms/users/avatars`; likely surfaced by avatar picker logic in this module.
- **Risks**:
  - Metadata-heavy binary may carry stale/irrelevant thumb metadata (600x600 image but thumb fields 2480x3508).
  - Binary asset diffs are opaque in review.
  - Provenance/licensing should remain aligned with KDE source attribution.
- **Study notes**:
  - Validate with `pngcheck -v` / `exiftool` to confirm chunks and strip unnecessary metadata if policy requires.
  - If optimizing package size, assess lossless compression (`oxipng`/`zopfli`) and metadata stripping impact.

## `sources/desktop/plasma-workspace/kcms/users/avatars/Scientist Konqi.png`

- **Purpose**: Avatar artwork asset (Konqi “Scientist” variant) for the same users avatar set.
- **Important format/config**:
  - PNG with `IHDR` = **600x600**, **8-bit RGBA**.
  - Same key PNG metadata structure (`gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `tEXt`, `Thumb::*`).
  - Metadata shows:
    - `author`: Tyson Tan
    - `comment` source URL: KDE community file for science Konqi
    - `date:create` / `date:modify`: **2019-06-20T15:56:05+00:00**
    - `software`: ImageMagick 6.7.7-10 (2016-11-29 build tag in text)
    - `Thumb::Size=942KB`, thumb dimensions also recorded as 2480x3508
- **Dependencies**: Standard PNG runtime support only.
- **Integration role**: Peer avatar asset in the KCM users/avatar catalog; used as a bundled preset image.
- **Risks**:
  - Same metadata consistency concern (embedded thumb/original fields differ from 600x600 display asset).
  - Potential unnecessary payload from preserved textual/thumb metadata.
  - Attribution/source URL should be retained/checked against repo licensing conventions.
- **Study notes**:
  - Treat as non-code binary in review pipelines; consider checksum/provenance tracking.
  - If normalization is desired, apply consistent metadata policy across all avatar PNGs.

