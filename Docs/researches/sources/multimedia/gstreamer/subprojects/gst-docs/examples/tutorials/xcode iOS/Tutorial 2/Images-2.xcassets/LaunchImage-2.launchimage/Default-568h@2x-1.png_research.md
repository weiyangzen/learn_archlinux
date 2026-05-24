# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Images-2.xcassets/LaunchImage-2.launchimage/Default-568h@2x-1.png

Source group: `group-023882-c634f183b25f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Images-2.xcassets/LaunchImage-2.launchimage/Contents.json`

- **Purpose**: Asset Catalog manifest for `LaunchImage-2.launchimage`, defining which launch image variant should be used for device class/orientation/scale/OS version.
- **Important symbols/configuration**:
  - Top-level `images[]`: per-slot descriptors using `idiom`, `orientation`, `extent`, `scale`, optional `subtype`, `minimum-system-version`, `filename`.
  - `info.version = 1`, `info.author = "xcode"`: standard Xcode asset metadata.
  - Concrete named files appear for `retina4` iPhone slots: `Default-568h@2x.png` and `Default-568h@2x-1.png`.
- **Dependencies**:
  - Xcode Asset Catalog tooling (`actool`) and iOS launch image selection rules.
  - PNG files in the same `.launchimage` directory matching `filename` fields.
- **Integration role**:
  - Part of the Tutorial 2 iOS sample packaging path; used at app startup before GStreamer/UI code initializes.
  - Provides compatibility mapping across older iPhone/iPad resolutions and iOS version gates.
- **Risks / caveats**:
  - Many slots lack `filename`; those variants may be unfilled and rely on fallback behavior.
  - Uses legacy `LaunchImage` mechanism (historically replaced by Launch Screen storyboard on modern iOS).
  - Large matrix of near-duplicate entries is error-prone during maintenance.
- **Study notes**:
  - `subtype` values (`retina4`, `667h`, `736h`, `1366h`) encode specific hardware classes.
  - `minimum-system-version` split indicates parallel handling for older vs newer iOS launch asset conventions.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Images-2.xcassets/LaunchImage-2.launchimage/Default-568h@2x-1.png`

- **Purpose**: Binary launch image asset referenced by manifest for iPhone `retina4` with `minimum-system-version: "7.0"`.
- **Important symbols/configuration (from embedded metadata)**:
  - PNG `IHDR`: **640x1136**, RGBA (8-bit), portrait-oriented dimensions matching 4-inch iPhone launch screens.
  - Embedded ICC profile and XMP metadata.
  - XMP fields include `CreatorTool: Pixelmator 2.0.5`, `ModifyDate: 2012-07-27T15:07:06`, EXIF pixel dimensions `640x1136`.
- **Dependencies**:
  - Referenced by `Contents.json` via exact filename match.
  - Consumed by iOS runtime/Xcode asset pipeline, not by source code directly.
- **Integration role**:
  - Startup visual shown while app process initializes on matching legacy iPhone targets.
- **Risks / caveats**:
  - Binary file is non-merge-friendly and opaque in code review.
  - Legacy resolution/device targeting only; no modern notch/dynamic-size handling.
  - Appears potentially duplicated with `Default-568h@2x.png` (same visible metadata/content pattern), which may add redundant repo weight.
- **Study notes**:
  - Treat as archival compatibility asset; modernization path is Launch Screen storyboard/vector-safe layout.

## `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 2/Images-2.xcassets/LaunchImage-2.launchimage/Default-568h@2x.png`

- **Purpose**: Binary launch image asset for iPhone `retina4` slot without explicit minimum iOS version in manifest.
- **Important symbols/configuration (from embedded metadata)**:
  - PNG `IHDR`: **640x1136**, RGBA 8-bit.
  - Embedded ICC and XMP metadata mirrors the sibling file, including Pixelmator provenance and 2012 timestamp.
- **Dependencies**:
  - Referenced by `Contents.json` entry `filename: "Default-568h@2x.png"` for `idiom: iphone`, `subtype: retina4`, `scale: 2x`.
- **Integration role**:
  - Provides startup splash image for the corresponding legacy device slot during app launch.
- **Risks / caveats**:
  - Same binary-maintenance concerns as above (diff-unfriendly, easy to drift from manifest mappings).
  - Likely content duplication with `Default-568h@2x-1.png`; duplication risk should be verified with checksum if cleanup is planned.
- **Study notes**:
  - Distinct filename suggests compatibility split by iOS-era asset slot semantics rather than visual difference.

