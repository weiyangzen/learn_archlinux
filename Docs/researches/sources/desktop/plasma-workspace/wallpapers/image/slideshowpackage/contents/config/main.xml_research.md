# Research: sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/contents/config/main.xml

Source group: `group-013203-cb340c15f1f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/slideshowpackage/contents/config/main.xml`

### Purpose
KConfigXT schema for the Plasma image/slideshow wallpaper package. It defines persisted user-facing and KCM-internal settings for static images, slideshows, fill behavior, dynamic light/dark variants, and animation forcing.

### Important symbols / configuration
- `group General`: all wallpaper/slideshow runtime settings are grouped here.
- `Blur` (`bool`, default `false`): blur background fill.
- `Color` (`Color`, default `#000000`): fallback/background color.
- `Image` (`String`, default empty): selected wallpaper image path/name.
- `FillMode` (`int`, default `2`): sizing/cropping/positioning mode enum value.
- `SlidePaths` (`StringList`, default `preferred://wallpaperlocations`): slideshow source locations.
- `SlideInterval` (`int`, default `900`): slide switch interval in seconds.
- `UncheckedSlides` (`StringList`, default empty): excluded slide items.
- `SlideshowMode` (`int`, default `0`): slideshow ordering mode enum value.
- `SlideshowFoldersFirst` (`bool`, default `false`): traversal preference.
- `DynamicMode` (`UInt`, default `0`): dynamic wallpaper policy persistence; tooltip defines modes `0..3` (style-based, sunrise/sunset, light-only, dark-only).
- `DarkLightScheduleState` (`String`, default empty): saved scheduler state.
- `ForceImageAnimation` (`bool`, default `false`): force playback for animated images.

### Dependencies
- KDE KConfigXT schema (`kcfg` namespace, `kcfg.xsd`).
- Consumers in Plasma wallpaper/KCM code that map these entries to UI controls and runtime behavior.
- URI-like path provider for `preferred://wallpaperlocations`.

### Integration role
Acts as the authoritative config contract between wallpaper UI (KCM), persistence backend, and wallpaper rendering logic. Defaults ensure a usable baseline even without explicit user configuration.

### Risks / edge cases
- Multiple `int`/`UInt` fields imply external enum coupling; mismatched enum constants in code can silently alter behavior.
- `Image` and `SlidePaths` accept free-form strings/URIs; invalid or unavailable paths must be handled by consumers.
- `SlideInterval` lacks schema-level bounds; zero/negative validation must occur in code.
- Typo in tooltip text (“preferance”) is harmless functionally but indicates docs quality drift.

### Study notes
- Confirm where `FillMode`, `SlideshowMode`, and `DynamicMode` enums are defined/validated in source.
- Trace how `#day-night`, `#dark`, `#light` URL fragments are parsed and prioritized versus `DynamicMode`.
- Check migration/backward compatibility handling for newly added keys like `ForceImageAnimation` and `DarkLightScheduleState`.

