# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/22x22/actions/appointment-new.png

Source group: `group-016130-940cfb1aed8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/22x22/actions/appointment-new.png`

- **Purpose**
  - Binary PNG asset used by Qt `QIcon`/icon-theme tests.
  - Path indicates it is the `actions/appointment-new` icon at `22x22` within a test theme hierarchy, likely validating themed icon discovery/size selection.

- **Important symbols/configuration (from PNG structure)**
  - PNG signature present.
  - `IHDR`: width `22`, height `22`, bit depth `8`, color type `6` (RGBA).
  - Ancillary chunks visible: `bKGD`, `pHYs`, `tIME`; image data in `IDAT`, terminated by `IEND`.
  - File naming and directory placement are the key “configuration” for icon lookup behavior.

- **Dependencies**
  - No code-level dependencies in the file itself.
  - Consumed by Qt test code that loads icons from the `testtheme` directory using theme-name + size + context + icon-name conventions.

- **Integration role**
  - Part of test fixture data for desktop icon theme resolution.
  - Works with sibling theme assets (other sizes/contexts) to exercise fallback and exact-match selection rules.

- **Risks**
  - Renaming/moving this file can break tests that rely on exact freedesktop-style paths.
  - Re-encoding may change metadata or alpha/compression characteristics and affect pixel-comparison tests.
  - Binary diffs are hard to review; accidental corruption is possible.

- **Study notes**
  - If behavior is unclear, inspect corresponding `qicon` auto tests to see whether checks are path-based, size-based, or pixel-based.
  - Use `file`/`pngcheck`/ImageMagick to verify dimensions and integrity when updating fixtures.
  - Prefer deterministic export settings for reproducible test assets.

