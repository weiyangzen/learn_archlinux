# Research: sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/misc/button@2x.9.png

Source group: `group-016141-8eb7958c4807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/misc/button.9.png`

- **Purpose**: Base-resolution test asset for Qt high-DPI icon loading in `qiconhighdpi` tests.
- **Important symbols/configuration (from PNG chunks)**:
  - `IHDR`: `42x42`, RGBA (`color type 6`), 8-bit depth.
  - `pHYs`: `3780x3780` pixels/meter (roughly 96 DPI metadata).
  - Filename pattern: `button.9.png` (compound suffix, likely intentional for parser behavior).
- **Dependencies**:
  - Consumed by Qt test code under `tests/auto/gui/image/qiconhighdpi`.
  - Relies on Qt image/icon loading path resolution and high-DPI asset matching rules.
- **Integration role**:
  - Works as the 1x counterpart for `button@2x.9.png`.
  - Likely validates scale-variant discovery when filenames include extra `.9` before `.png`.
- **Risks**:
  - Renaming or “cleanup” of `.9` naming can break lookup expectations.
  - Re-encoding that alters pixel dimensions can invalidate pairing logic.
  - Binary assets are hard to review in diffs; accidental corruption is easy to miss.
- **Study notes**:
  - Confirm in test source how scale suffix parsing is implemented for names like `*.9.png`.
  - If behavior changes, regenerate/update both 1x/2x assets together to preserve ratios.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/misc/button@2x.9.png`

- **Purpose**: High-resolution (`@2x`) variant paired with `button.9.png` for high-DPI selection tests.
- **Important symbols/configuration (from PNG chunks)**:
  - `IHDR`: `82x82`, RGBA, 8-bit depth.
  - `pHYs`: same `3780x3780` pixels/meter metadata.
  - Naming: `button@2x.9.png` (tests `@2x` handling with compound extension).
- **Dependencies**:
  - Test runner logic that maps base name to scale-specific assets.
  - Qt icon/image loading internals for device-pixel-ratio selection.
- **Integration role**:
  - 2x partner of the base file; dimensions suggest a scaled relationship with border/marker overhead (inferred from `.9` style naming).
  - Used to verify that high-DPI asset is preferred when DPR requires it.
- **Risks**:
  - If size relationship to base image drifts, tests may fail or become misleading.
  - Asset optimization pipelines may strip/modify edge pixels critical to `.9` semantics.
- **Study notes**:
  - Check expected DPR mapping in the corresponding test cases (`qiconhighdpi`) to ensure this file is actually selected at DPR=2.
  - Validate both files together when touching encoding/compression settings.

