# Research: sources/desktop/plasma-workspace/kcms/users/avatars/Katie.png

Source group: `group-012604-593fc472474a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/users/avatars/Katie.png`

**Purpose**
- Static PNG avatar asset used by Plasma’s Users KCM avatar set (likely selectable/default mascot-style profile image).

**Important symbols / configuration (from PNG chunks)**
- `IHDR`: `600x600`, `8-bit`, `RGBA` (`color type 6`).
- Standard chunks present: `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `IEND`.
- Embedded text metadata:
  - `author`: `Tyson Tan`
  - `comment`: source URL points to KDE Community file `Mascot_konqi-app-dev-katie.png`
  - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
  - `software`: `ImageMagick 6.7.7-10 2017-05-26 Q16`
  - `Thumb::*` fields include width/height/mimetype/size/page count.

**Dependencies**
- Consumed by PNG-capable image loaders (Qt/KDE runtime, likely `QImage`/KIcon/avatar picker path).
- No code-level symbols; dependency is purely on resource packaging/path correctness.

**Integration role**
- Lives under `kcms/users/avatars/`, so it functions as a bundled avatar option in user-account UI flows.

**Risks**
- Licensing/provenance must be validated externally (metadata has author/source URL but no explicit SPDX/license text in-file).
- Binary diff noise in VCS; hard to review changes meaningfully.
- Metadata (`Thumb::*`) may be stale/irrelevant for runtime and can create unnecessary churn.

**Study notes**
- If auditing assets repo-wide, track this file by hash and verify license at the referenced KDE Community page.
- Prefer documenting avatar asset source/license in adjacent text/manifest, not only inside PNG metadata.

---

## FILE: `sources/desktop/plasma-workspace/kcms/users/avatars/Konqi.png`

**Purpose**
- Static PNG avatar asset in the same Users KCM avatar bundle, likely the core Konqi mascot option.

**Important symbols / configuration (from PNG chunks)**
- `IHDR`: `600x600`, `8-bit`, `RGBA`.
- Standard chunks present: `gAMA`, `cHRM`, `bKGD`, `pHYs`, `tIME`, `IEND`.
- Embedded text metadata:
  - `author`: `Tyson Tan`
  - `comment`: source URL points to KDE Community file `Mascot_konqi.png`
  - `date:create` / `date:modify`: `2019-06-20T15:56:05+00:00`
  - `software`: `ImageMagick 6.7.7-10 2016-11-29 Q16`
  - `Thumb::*` fields present.

**Dependencies**
- Same as above: runtime PNG decoding and resource lookup by path in Plasma/KCM.

**Integration role**
- Peer avatar asset to `Katie.png`; likely presented in the same avatar chooser set.

**Risks**
- Same legal/provenance risk: author/source included, explicit license not embedded.
- Binary update reviewability is low.
- Potential metadata inconsistency (`Thumb::*`, software build stamp) across related assets.

**Study notes**
- Compare with `Katie.png` for consistency policy (dimensions/chunk policy/source attribution).
- If normalization is desired, consider stripping nonessential metadata during asset pipeline while preserving attribution in repo docs.

