# Research: sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/16x16/actions/appointment-new.png

Source group: `group-016143-109623963db2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/16x16/actions/appointment-new.png`

- **Purpose**: Test-theme raster icon asset for Qt `qiconhighdpi` GUI tests, specifically the `appointment-new` action at the `16x16` size bucket.
- **Important symbols/configuration**: PNG file with `IHDR` indicating **16×16**, **8-bit RGBA** (`color type 6`). Contains standard PNG chunks (`IHDR`, `bKGD`, `pHYs`, `tIME`, `IDAT`, `IEND`).
- **Dependencies**: Consumed by Qt test infrastructure via icon-theme lookup conventions (`testtheme/16x16/actions/...`). No code symbols inside the file itself; dependency is on filesystem naming/layout expected by tests.
- **Integration role**: Provides the low-resolution theme variant used when tests validate icon loading/selection behavior (including size-specific resolution paths in high-DPI/icon-theme logic).
- **Risks**:  
  - Renaming/moving breaks theme lookup in tests.  
  - Re-encoding/compression/color-profile changes can cause pixel-baseline mismatches in image-comparison tests.  
  - Missing corresponding sizes could affect fallback-path assertions.
- **Study notes**:  
  - Treat as binary fixture, not source code.  
  - When auditing failures, check this file together with sibling size directories and matching icon names to confirm theme completeness and fallback behavior.

