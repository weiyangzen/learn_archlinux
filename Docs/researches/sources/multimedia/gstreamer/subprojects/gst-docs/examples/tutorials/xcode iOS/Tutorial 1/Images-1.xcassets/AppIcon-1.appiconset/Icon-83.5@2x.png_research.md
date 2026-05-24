# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 1/Images-1.xcassets/AppIcon-1.appiconset/Icon-83.5@2x.png

Source group: `group-023875-6002160b9b30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Contents.json` (AppIcon asset manifest)

- **Purpose**: Declares the `AppIcon-1.appiconset` slots Xcode should compile into the iOS app icon set.
- **Important symbols/config**:
  - Top-level keys: `images[]`, `info`.
  - `info.author: "xcode"`, `info.version: 1` (standard asset-catalog schema).
  - `images[]` maps icon slots by `idiom` (`iphone`, `ipad`, `ios-marketing`), `size`, and `scale`; some entries also bind explicit `filename`.
- **Dependencies**: Consumed by Xcode/`actool` during asset catalog compilation; paired with PNG files in the same folder.
- **Integration role**: Connects tutorial iOS project icon requirements to concrete image files.
- **Risks**:
  - Many slots lack `filename`; if corresponding images are not assigned elsewhere, those targets may be missing at build/archive time.
  - Includes legacy sizes (e.g., `57x57`, `72x72`) from older iOS conventions; modern pipelines may treat some as optional/deprecated.
  - `ios-marketing` `1024x1024` has no filename in this snippet, which is often required for App Store submission.
- **Study notes**: Good example of mixed legacy+modern icon slots in an educational project rather than a minimal current production set.

---

## `Icon-60@2x.png`

- **Purpose**: iPhone app icon bitmap for `60x60 @2x` slot (actual 120x120 px).
- **Important symbols/config**: PNG `IHDR` indicates RGBA (`color type 6`), 8-bit depth; metadata shows Inkscape as generator.
- **Dependencies**: Referenced by `Contents.json` (`filename: Icon-60@2x.png`).
- **Integration role**: Supplies one concrete icon variant for iPhone high-density displays.
- **Risks**: No visual QA possible from binary dump; cannot verify padding/safe-zone/branding correctness.
- **Study notes**: Timestamp/software chunks suggest asset batch-export workflow (Inkscape, 2016-10-24).

---

## `Icon-72.png`

- **Purpose**: iPad legacy icon for `72x72 @1x`.
- **Important symbols/config**: `IHDR` width/height `0x48` => 72x72 px, RGBA PNG.
- **Dependencies**: Bound in manifest via `filename: Icon-72.png`.
- **Integration role**: Covers older iPad icon slot in catalog.
- **Risks**: Legacy slot may be unnecessary for newer targets but harmless in tutorial context.
- **Study notes**: Same Inkscape/date metadata pattern as other icon assets.

---

## `Icon-72@2x.png`

- **Purpose**: iPad legacy retina icon for `72x72 @2x` (144x144 px).
- **Important symbols/config**: `IHDR` indicates 144x144 RGBA PNG.
- **Dependencies**: Referenced by `Contents.json` (`filename: Icon-72@2x.png`).
- **Integration role**: Retina counterpart to `Icon-72.png`.
- **Risks**: Potential redundancy with newer iPad icon sizes (`76`, `83.5`) for modern devices.
- **Study notes**: Contains Inkscape metadata; appears produced in same export set.

---

## `Icon-76.png`

- **Purpose**: iPad icon for `76x76 @1x`.
- **Important symbols/config**: `IHDR` `0x4C` => 76x76 px, RGBA.
- **Dependencies**: Explicitly named in `Contents.json`.
- **Integration role**: Provides standard iPad non-retina icon slot.
- **Risks**: Visual consistency across neighboring sizes cannot be confirmed from binary text.
- **Study notes**: Part of same historically generated asset family.

---

## `Icon-76@2x.png`

- **Purpose**: iPad retina icon for `76x76 @2x` (152x152 px).
- **Important symbols/config**: `IHDR` indicates 152x152 RGBA PNG.
- **Dependencies**: Mapped in manifest as `Icon-76@2x.png`.
- **Integration role**: High-density iPad icon coverage.
- **Risks**: If source artwork was manually resized instead of vector-exported, sharpness could vary (not verifiable here).
- **Study notes**: Same generator/timestamp signature as other files.

---

## `Icon-83.5@2x.png`

- **Purpose**: iPad Pro icon slot `83.5x83.5 @2x` (expected 167x167 px).
- **Important symbols/config**: PNG contains standard metadata and Inkscape software tag; intended to match modern iPad Pro requirement.
- **Dependencies**: Referenced by manifest entry `filename: Icon-83.5@2x.png`.
- **Integration role**: Fills iPad Pro-specific icon target.
- **Risks**: Exact pixel dimension should be validated in tooling (`sips`/`identify`) since binary excerpt is noisy.
- **Study notes**: Presence of this size indicates awareness of later iPad icon requirements beyond legacy slots.

---

## `Icon.png`

- **Purpose**: Legacy iPhone icon for `57x57 @1x`.
- **Important symbols/config**: `IHDR` `0x39` => 57x57 px, RGBA PNG.
- **Dependencies**: Bound in manifest as `filename: Icon.png`.
- **Integration role**: Historical compatibility slot used in older iOS icon sets/tutorial material.
- **Risks**: Usually not required for modern deployment targets; retained mainly for backward/tutorial completeness.
- **Study notes**: Same 2016 Inkscape export metadata.

---

## `Icon@2x.png`

- **Purpose**: Legacy retina iPhone icon for `57x57 @2x` (114x114 px).
- **Important symbols/config**: `IHDR` `0x72` => 114x114 px, RGBA PNG.
- **Dependencies**: Referenced in manifest (`filename: Icon@2x.png`).
- **Integration role**: Retina pair to `Icon.png` in legacy icon matrix.
- **Risks**: As with other binaries, no direct validation of icon design fidelity from provided dump.
- **Study notes**: Consistent metadata across the icon set supports that these were generated together from a shared source artwork.

