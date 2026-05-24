# Research: sources/desktop/plasma-workspace/wallpapers/image/imagepackage/contents/config/main.xml

Source group: `group-013172-28f3c3ad32c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/imagepackage/contents/config/main.xml`

**Purpose**
- Declares persistent wallpaper settings for Plasma’s image wallpaper plugin via KDE `kcfg` schema.
- Defines the `General` config group used by runtime/KCM to store rendering, slideshow, and dynamic light/dark behavior.

**Important symbols / configuration**
- `Blur` (`bool`, default `false`): blur background fill behavior.
- `Color` (`Color`, default `#ffffff`): fallback/background color.
- `Image` (`String`, default empty): wallpaper path/name; supports URL fragments `#day-night`, `#dark`, `#light`.
- `PreviewImage` (`String`, default `null`): preview image path.
- `FillMode` (`int`, default `2`): sizing/cropping/position mode (enum value interpreted elsewhere).
- Slideshow controls:
  - `SlideshowFoldersFirst` (`bool`, `false`)
  - `SlidePaths` (`StringList`, `preferred://wallpaperlocations`)
  - `SlideInterval` (`int`, `900` seconds)
  - `UncheckedSlides` (`StringList`, empty)
  - `SlideshowMode` (`int`, `0`)
- Dynamic/light-dark controls:
  - `DynamicMode` (`UInt`, `0`) with documented modes `0..3`.
  - `DarkLightScheduleState` (`String`, empty) persisted schedule state.
- `ForceImageAnimation` (`bool`, `false`): forces animated image playback.

**Dependencies**
- KDE KConfig XT schema namespace: `http://www.kde.org/standards/kcfg/1.0`.
- Uses KConfig-supported types: `bool`, `Color`, `String`, `StringList`, `int`, `UInt`.
- Relies on downstream code/KCM to map integer modes and interpret `Image` URL fragments.

**Integration role**
- Acts as the single schema contract between UI (KCM), wallpaper plugin logic, and persisted settings storage.
- Tooltips embed behavioral rules that should match implementation (especially dynamic mode and fragment precedence).

**Risks**
- Enum-like `int/UInt` fields (`FillMode`, `SlideshowMode`, `DynamicMode`) have implicit contracts; schema alone does not enforce valid ranges.
- `DynamicMode` is labeled as KCM implementation detail; potential drift if UI and runtime fragment resolution diverge.
- `PreviewImage` default literal `null` as string may be ambiguous if consumers expect empty/unset.
- User-facing behavior depends on parsing `Image` fragments correctly; malformed paths/fragments can cause unexpected mode selection.

**Study notes**
- Cross-check where `FillMode`, `SlideshowMode`, and `DynamicMode` are decoded to concrete enums.
- Verify precedence rules between `DynamicMode` persistence and explicit `Image` fragments.
- Inspect migration/compat code for older configs and handling of empty vs `"null"` preview values.

