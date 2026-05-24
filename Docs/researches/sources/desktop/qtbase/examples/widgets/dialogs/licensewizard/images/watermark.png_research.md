# Research: sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/images/watermark.png

Source group: `group-013603-d9684e7b4082`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/images/logo.png`

- **Purpose**
  - Small wizard branding image for `QWizard::LogoPixmap` in [`licensewizard.cpp:40`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/licensewizard.cpp:40).

- **Important symbols/configuration**
  - PNG, `64x64`, indexed color (`8-bit colormap`).
  - Chunk layout: `IHDR(13) -> PLTE(690) -> IDAT(1051) -> IEND`.
  - No observed ancillary chunks (`tRNS`, `gAMA`, `sRGB`, `iCCP`, text chunks absent from chunk table).

- **Dependencies**
  - Loaded from Qt resource path `:/images/logo.png`.
  - Must be listed in [`licensewizard.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/licensewizard.qrc) and resource build config in [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/CMakeLists.txt).
  - Runtime depends on Qt image loading support for PNG via `QPixmap`.

- **Integration role**
  - Global wizard logo (not page-specific), set once in `LicenseWizard` constructor.

- **Risks**
  - Palette PNG without transparency chunk may render as a hard-edged opaque block depending on style/background.
  - Fixed small raster size can look soft on high-DPI scaling.
  - If resource registration changes, runtime will silently fail to load and show empty pixmap.

- **Study notes**
  - Verify visual quality at 1x/2x/3x scale.
  - If modernizing example visuals, consider higher-resolution or vector asset while keeping `:/images/logo.png` mapping stable.

---

## FILE: `sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/images/watermark.png`

- **Purpose**
  - Tall side watermark for wizard pages using `QWizard::WatermarkPixmap` in [`licensewizard.cpp:105`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/licensewizard.cpp:105) and [`licensewizard.cpp:259`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/licensewizard.cpp:259).

- **Important symbols/configuration**
  - PNG, `165x348`, indexed color (`8-bit colormap`).
  - Chunk layout: `IHDR(13) -> PLTE(705) -> IDAT(34224) -> IEND`.
  - No observed ancillary chunks in chunk table (`tRNS`, color profile/gamma/text chunks not present).

- **Dependencies**
  - Loaded from `:/images/watermark.png`.
  - Resource inclusion through [`licensewizard.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/licensewizard.qrc) and CMake resource list in [`CMakeLists.txt`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/dialogs/licensewizard/CMakeLists.txt).

- **Integration role**
  - Page-level decorative/context image; applied on Intro and Conclusion pages to visually frame the workflow.

- **Risks**
  - Large fixed-aspect raster may crop or scale awkwardly under different wizard styles/platform metrics.
  - No embedded color profile/gamma metadata can produce slight cross-platform color variance.
  - Palette-based asset may show banding in gradients.

- **Study notes**
  - Check rendering across `ModernStyle` and platform defaults (macOS differs because style override is disabled there).
  - If replacing, preserve proportions expected by `QWizard::WatermarkPixmap` layout to avoid text overlap or wasted side space.

