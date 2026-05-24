# Research: sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanAppLogo1024.png

Source group: `group-021988-1dcea2edecae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/Contents.json`

- **Purpose**: Asset catalog manifest for iOS app icons in `AppIcon.appiconset`; maps required idiom/size/scale slots to concrete PNG files.
- **Important symbols/config**
  - Top-level `images` array with `idiom` (`iphone`, `ipad`, `ios-marketing`), `size`, `scale`, optional `filename`.
  - `info.author = "xcode"`, `info.version = 1` (standard catalog schema marker).
  - Explicit file mappings present for:
    - `40x40@3x` (`VulkanLogo120-1.png`)
    - `60x60@2x` (`VulkanLogo120.png`)
    - `76x76@2x` (`VulkanLogo152.png`)
    - `83.5x83.5@2x` (`VulkanLogo167.png`)
    - `1024x1024@1x` marketing icon (`VulkanAppLogo1024.png`)
- **Dependencies**: Xcode asset catalog toolchain (`actool`) and iOS packaging; filenames must exist in this directory.
- **Integration role**: Defines how vulkaninfo iOS app branding is resolved at build/export time.
- **Risks**
  - Many icon slots have no `filename`; depending on target/deployment rules, this can produce warnings or missing-icon fallbacks.
  - Any filename drift breaks icon resolution silently until build/archive validation.
- **Study notes**: Cross-check required icon matrix against current deployment target; verify each populated slot matches exact pixel dimensions.

---

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanAppLogo1024.png`

- **Purpose**: App Store marketing icon (`ios-marketing`, 1024x1024).
- **Important symbols/config**
  - PNG with `IHDR` width/height `1024x1024`.
  - Embedded ICC profile string appears as `LG HDR 4K`.
  - XMP metadata indicates Adobe Photoshop 22.0 origin (2020-11 timestamps).
- **Dependencies**: Referenced by `Contents.json`; consumed by asset compiler and App Store archive validation.
- **Integration role**: Primary high-resolution brand asset; source for store listing icon.
- **Risks**
  - Non-sRGB/HDR-like ICC profile may cause color variance across Apple pipelines.
  - Large embedded XMP/ICC metadata increases binary size and diff noise.
- **Study notes**: Validate color space/export settings (typically sRGB for icons) and consider metadata-stripped export for cleaner reproducibility.

---

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanLogo120-1.png`

- **Purpose**: 120x120 icon variant mapped to `iphone 40x40@3x`.
- **Important symbols/config**
  - PNG `IHDR` indicates `120x120`, color type `RGBA` (`8/6`).
  - Photoshop/XMP metadata present; ICC profile string also `LG HDR 4K`.
- **Dependencies**: Bound via `Contents.json` filename entry.
- **Integration role**: iPhone notification/settings-sized icon slot (scaled form).
- **Risks**
  - Potential duplication with `VulkanLogo120.png` can create maintenance confusion.
  - ICC/metadata concerns same as other assets.
- **Study notes**: Check byte/hash equality vs `VulkanLogo120.png` and remove redundant copy if truly identical and slot mapping can be simplified.

---

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanLogo120.png`

- **Purpose**: 120x120 icon variant mapped to `iphone 60x60@2x`.
- **Important symbols/config**
  - PNG `IHDR` indicates `120x120`, `RGBA`.
  - Same Photoshop/XMP signature pattern as `VulkanLogo120-1.png`.
- **Dependencies**: Referenced explicitly from `Contents.json`.
- **Integration role**: Main iPhone home-screen icon slot for `60pt @2x`.
- **Risks**
  - If not visually distinct from `VulkanLogo120-1.png`, duplicate artifacts complicate updates.
- **Study notes**: Confirm whether this file is intentionally distinct (visual/pixel diff) or an accidental duplicate.

---

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanLogo152.png`

- **Purpose**: 152x152 iPad icon mapped to `76x76@2x`.
- **Important symbols/config**
  - PNG `IHDR` width/height `152x152`, `RGBA`.
  - Photoshop-origin XMP; ICC profile `LG HDR 4K`.
- **Dependencies**: File mapping from `Contents.json`.
- **Integration role**: iPad home-screen icon asset.
- **Risks**
  - Color-profile inconsistency risk versus Apple-preferred sRGB pipeline.
  - Binary-only asset makes code review difficult without visual tooling.
- **Study notes**: Include automated icon lint (dimensions/colorspace) in CI if iOS packaging is active.

---

## `sources/graphics/vulkan-tools/vulkaninfo/iOS/vulkaninfo/Assets.xcassets/AppIcon.appiconset/VulkanLogo167.png`

- **Purpose**: 167x167 iPad Pro icon mapped to `83.5x83.5@2x`.
- **Important symbols/config**
  - PNG `IHDR` width/height `167x167`, `RGBA`.
  - XMP indicates Photoshop 22.0; creation/modification timestamps differ slightly from other icons.
- **Dependencies**: Referenced by `Contents.json`.
- **Integration role**: iPad Pro-specific app icon slot.
- **Risks**
  - Same profile/metadata concerns; possible visual inconsistency if exported from different source session.
- **Study notes**: Compare palette/edge treatment against 152/120/1024 assets to ensure a single canonical brand source was downscaled consistently.

