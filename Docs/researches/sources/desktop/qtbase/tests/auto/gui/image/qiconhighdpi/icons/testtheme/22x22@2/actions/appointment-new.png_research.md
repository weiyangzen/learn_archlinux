# Research: sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/22x22@2/actions/appointment-new.png

Source group: `group-016145-e86a97adf606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/22x22@2/actions/appointment-new.png`

- **Purpose**
  - Binary PNG test asset for Qt’s `qiconhighdpi` GUI test data.
  - Path indicates it represents the `actions/appointment-new` themed icon at `22x22@2` scale (effective 2x DPR variant).

- **Important symbols / configuration**
  - **Filename/key**: `appointment-new.png` (theme icon name under `actions` context).
  - **Size convention**: directory `22x22@2` implies high-DPI variant; PNG header (`IHDR`) shows `44x44`, matching `22 * 2`.
  - **Format metadata present**: PNG with standard chunks (`IHDR`, `sRGB`, `gAMA`, `pHYs`, `IDAT`, `IEND`).

- **Dependencies**
  - Consumed by Qt test code that resolves icons from Freedesktop-style theme directory layout.
  - Requires PNG decoding path in Qt image stack (e.g., `QImageReader`/PNG plugin behavior in test runtime).

- **Integration role**
  - Serves as fixture data to verify correct icon lookup/selection for high-DPI scale in theme-based `QIcon` loading.
  - Works together with sibling theme directories/files (not shown here) to test resolution and DPR fallback logic.

- **Risks**
  - Binary fixture is opaque in code review; silent visual changes are hard to detect.
  - Re-encoding/compression or metadata-stripping can alter bytes and potentially affect pixel-exact expectations.
  - Any rename/path change breaks theme lookup semantics in tests.
  - If tests compare rendered output, platform/image plugin differences can introduce fragility.

- **Study notes**
  - Treat this as **golden test data**, not a user-facing asset.
  - When modifying, verify with the corresponding `qiconhighdpi` autotest and check adjacent scale directories (`.../22x22`, `...@2`, etc.) for consistency.
  - If deeper analysis is needed, inspect visually and compare hashes against baseline fixtures before/after edits.

