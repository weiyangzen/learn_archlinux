# Research: sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/index.theme

Source group: `group-016142-eec3a156e5a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qiconhighdpi/icons/testtheme/index.theme`

### Purpose
Defines a minimal freedesktop-style icon theme used by Qt’s `qiconhighdpi` auto tests to validate icon lookup behavior across normal and high-DPI directories.

### Important Symbols / Configuration
- `[Icon Theme]`
  - `Name=Test`, `Comment=Test Theme`: metadata only.
  - `Directories=16x16/actions,22x22/actions,22x22@2/actions`: declares all icon subdirectories available to lookup.
- `[16x16/actions]`
  - `Size=16`, `Context=Actions`, `Type=Fixed`
- `[22x22/actions]`
  - `Size=22`, `Context=Actions`, `Type=Fixed`
- `[22x22@2/actions]`
  - `Size=22`, `Scale=2`, `Context=Actions`, `Type=Fixed`
  - Key point: `Scale=2` marks this as the high-DPI variant for logical size 22.

### Dependencies
- Relies on icon theme parsing semantics (freedesktop icon theme format as implemented by Qt).
- Depends on corresponding icon assets existing in the listed directories for tests to be meaningful.
- Consumed by Qt test code under `qiconhighdpi` (not shown in this snippet).

### Integration Role
Acts as a deterministic fixture for automated tests, allowing Qt’s icon selection logic to verify:
- fixed-size directory matching,
- scale-aware (`@2`) directory resolution,
- behavior differences between base and high-DPI assets.

### Risks / Fragility
- If `Directories` and section headers drift out of sync, lookup may silently skip assets.
- Incorrect `Scale` values can produce false test results (passing wrong path selection or failing expected HDPI fallback).
- Using only `Type=Fixed` may not cover threshold/scalable theme logic; tests here likely focus narrowly on fixed-size selection.

### Study Notes
- This file is intentionally small and explicit: ideal for validating one high-DPI decision path.
- `22x22@2/actions` + `Size=22` + `Scale=2` is the core pattern to remember for Qt HDPI icon theme tests.


