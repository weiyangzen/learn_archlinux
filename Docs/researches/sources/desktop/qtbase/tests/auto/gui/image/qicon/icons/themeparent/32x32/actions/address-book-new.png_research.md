# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/32x32/actions/address-book-new.png

Source group: `group-016135-a4e28b45ec77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/32x32/actions/address-book-new.png`

- **Purpose**: Theme asset for Qt `QIcon::fromTheme("address-book-new")` resolution in the `qicon` auto tests, specifically at 32x32 in the parent theme.
- **Important symbols/configuration**:
  - Icon name comes from filename: `address-book-new`.
  - Theme slot comes from path + `index.theme` section: `32x32/actions` (`Size=32`, `Context=Actions`, `Type=Fixed`).
  - Binary metadata: PNG, RGBA, non-interlaced, 32x32, 1897 bytes.
  - Fingerprint: `sha256 d670df4b2f48ab777575030875806288549678d6b0e91576d14d11c73f6fb9c9`.
- **Dependencies**:
  - Declared in test resources (`tests/auto/gui/image/qicon/CMakeLists.txt`).
  - Used with `icons/themeparent/index.theme` and inheritance via `icons/testtheme/index.theme` (`Inherits=themeparent`).
  - Coexists with same icon name at 16x16/22x22 and scalable SVG variants.
- **Integration role**:
  - Supports parent-theme fallback checks in `tst_qicon.cpp` (`fromTheme()` path that verifies `address-book-new` availability and non-null icon).
  - Contributes to available-size set and size selection behavior under theme lookup.
- **Risks**:
  - Filename/path mismatch would silently break lookup semantics.
  - Inconsistent raster/SVG variants across sizes could cause flaky size expectations or cache differences.
  - Binary-only diffs are hard to review; accidental pixel regressions are easy to miss.
- **Study notes**:
  - Treat as test fixture, not product UI asset.
  - If changed, validate with `tst_qicon::fromTheme()` and inspect `availableSizes()` behavior at 32px requests.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/32x32/actions/appointment-new.png`

- **Purpose**: Parent-theme 32x32 fixture for `QIcon::fromTheme("appointment-new")` behavior in Qt icon-theme tests.
- **Important symbols/configuration**:
  - Icon key from filename: `appointment-new`.
  - Registered through `32x32/actions` directory metadata in `themeparent/index.theme`.
  - Binary metadata: PNG, RGBA, non-interlaced, 32x32, 2399 bytes.
  - Fingerprint: `sha256 32a41e0a7ee0ebb513e647ea2e809d7bf15922119a0e9ccf440107ae70c29d25`.
- **Dependencies**:
  - Included in `tst_qicon` resource bundle (`CMakeLists.txt`).
  - Paired with 16x16/22x22 PNG and scalable SVG for multi-size resolution.
  - Interacts with child theme (`testtheme`) and secondary search path assets (`second_icons`) during lookup tests.
- **Integration role**:
  - Central to `fromTheme()` assertions that `appointment-new` is found and exposes expected sizes (16/22/32).
  - Used in fallback-to-less-specific-name check (`appointment-new-specific` resolves to `appointment-new`).
  - Helps verify pixmap size capping/scaling behavior for requests like 22, 32, 48, 16, 8.
- **Risks**:
  - Any removal/rename breaks multiple assertions (existence, sizes, cache-key comparisons).
  - Divergence from other size variants may alter scaling code paths and expected outputs.
  - Prebuilt `icon-theme.cache` may become stale relative to updated assets in some cache-based scenarios.
- **Study notes**:
  - This file is part of a matrix (name x size x format); analyze changes together with sibling sizes and SVG.
  - For debugging theme-resolution failures, inspect theme search paths, inheritance, and resource packaging before suspecting loader code.

