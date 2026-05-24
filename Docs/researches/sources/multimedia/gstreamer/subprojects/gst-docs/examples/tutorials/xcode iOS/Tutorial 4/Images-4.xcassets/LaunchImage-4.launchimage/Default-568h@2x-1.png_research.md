# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Images-4.xcassets/LaunchImage-4.launchimage/Default-568h@2x-1.png

Source group: `group-023894-51bc77fb329d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Images-4.xcassets/LaunchImage-4.launchimage/Contents.json`
- **Purpose:** Asset catalog manifest for a legacy iOS `LaunchImage` set used by the Xcode Tutorial 4 sample.
- **Important symbols/configuration:**
  - Top-level `images[]` array enumerates launch-image slots by `idiom`, `orientation`, `extent`, `scale`, optional `subtype`, and optional `minimum-system-version`.
  - Covers iPhone/iPad, portrait/landscape, `1x/2x/3x`, and legacy size classes like `retina4`, `667h`, `736h`, `1366h`.
  - Only two entries include explicit files: `Default-568h@2x.png` and `Default-568h@2x-1.png` (both `iphone`, `retina4`, portrait).
  - `info = { "version": 1, "author": "xcode" }`.
- **Dependencies:** Consumed by Xcode asset-catalog tooling (`actool`) and iOS launch-image resolution logic; depends on matching PNG filenames in this folder.
- **Integration role:** Bridges static PNG launch assets into the tutorial app bundle for older launch-image based startup behavior.
- **Risks:**
  - Many declared slots have no `filename`, so device/OS variants may fall back or warn at build/runtime.
  - Mix of iOS 7/8-era launch image schema is legacy and can conflict with modern LaunchScreen storyboard expectations.
  - Duplicate retina4 filename entries increase maintenance ambiguity.
- **Study notes:** Treat as historical compatibility config; modern iOS projects typically replace this with `LaunchScreen.storyboard`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Images-4.xcassets/LaunchImage-4.launchimage/Default-568h@2x-1.png`
- **Purpose:** Concrete launch image bitmap for iPhone retina4 portrait slot.
- **Important symbols/configuration:**
  - PNG, RGBA, non-interlaced, `640x1136` (from IHDR / `file` output).
  - Embedded metadata indicates Pixelmator-originated asset (`CreatorTool: Pixelmator 2.0.5`, XMP date `2012-07-27`).
- **Dependencies:** Referenced by `Contents.json` entry with `subtype: retina4`, `minimum-system-version: 7.0`.
- **Integration role:** Provides the actual splash bitmap used when that launch-image slot is selected.
- **Risks:**
  - Static, legacy-resolution launch image (no adaptive layout).
  - Binary asset diffs are opaque in code review.
- **Study notes:** SHA-256 matches `Default-568h@2x.png`, so this is a byte-identical duplicate (`cff22ecf...3cb1e`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/xcode iOS/Tutorial 4/Images-4.xcassets/LaunchImage-4.launchimage/Default-568h@2x.png`
- **Purpose:** Same retina4 launch bitmap, referenced by a second manifest entry.
- **Important symbols/configuration:**
  - PNG, RGBA, non-interlaced, `640x1136`.
  - Same embedded ICC/XMP metadata pattern as sibling file.
- **Dependencies:** Referenced by `Contents.json` entry with `subtype: retina4` (without `minimum-system-version` field in that specific record).
- **Integration role:** Alternate filename target for another retina4 manifest slot in the same launch-image set.
- **Risks:**
  - Duplicates `Default-568h@2x-1.png` exactly, creating unnecessary asset duplication.
  - Dual-file pattern can cause accidental drift if only one copy is edited later.
- **Study notes:** Verified identical content hash to `Default-568h@2x-1.png`; deduplication is possible if manifest references are normalized.

