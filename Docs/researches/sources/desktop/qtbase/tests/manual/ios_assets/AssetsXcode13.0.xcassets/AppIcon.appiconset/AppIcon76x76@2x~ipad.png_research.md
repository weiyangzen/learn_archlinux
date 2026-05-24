# Research: sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/AppIcon76x76@2x~ipad.png

Source group: `group-017205-4a17a8d69f1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/AppIcon1024x1024.png`
- **Purpose:** Marketing/App Store icon bitmap for the `ios-marketing` slot.
- **Important symbols/configuration:** PNG, `1024x1024`, 8-bit grayscale, non-interlaced; mapped by `Contents.json` via filename `AppIcon1024x1024.png`.
- **Dependencies:** Consumed by Xcode asset catalog tooling (`.xcassets` / `actool`) when compiling iOS assets.
- **Integration role:** Provides the single required large icon entry in this app icon set.
- **Risks:** Grayscale/placeholder-looking asset may be acceptable for manual tests but unsuitable for production branding; any accidental alpha/transparency would break App Store validation.
- **Study notes:** Verify this file remains exactly `1024x1024` PNG and stays correctly linked in `Contents.json`.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/AppIcon167x167.png`
- **Purpose:** iPad Pro app icon asset for the `83.5x83.5 @2x` slot.
- **Important symbols/configuration:** PNG, `167x167`, 8-bit grayscale, non-interlaced; linked from `Contents.json` entry `size: 83.5x83.5`, `scale: 2x`, `idiom: ipad`.
- **Dependencies:** Xcode asset catalog resolution by idiom/size/scale tuple.
- **Integration role:** Fills one high-value iPad icon slot explicitly.
- **Risks:** If removed or misnamed, iPad icon completeness degrades; visual mismatch risk versus other icon sizes.
- **Study notes:** Filename-to-slot mapping here is non-obvious (`167px` == `83.5pt @2x`), so keep this relationship documented.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/AppIcon60x60@2x.png`
- **Purpose:** iPhone app icon bitmap for `60x60 @2x` devices.
- **Important symbols/configuration:** PNG, `120x120`, 8-bit grayscale, non-interlaced; linked by explicit filename in `Contents.json`.
- **Dependencies:** iPhone idiom icon selection logic in compiled asset catalog.
- **Integration role:** One of the few explicitly assigned iPhone icon slots in this set.
- **Risks:** Other iPhone slots (e.g., `60x60 @3x`) are unassigned in this JSON, so this file alone does not make the set complete.
- **Study notes:** Name encodes logical size/scale; pixel size is derived (`60 * 2 = 120`).

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/AppIcon76x76@2x~ipad.png`
- **Purpose:** iPad home-screen icon for `76x76 @2x`.
- **Important symbols/configuration:** PNG, `152x152`, 8-bit grayscale, non-interlaced; referenced by matching `Contents.json` iPad `76x76`, `2x` entry.
- **Dependencies:** Xcode idiom-specific icon slot matching (`ipad`, scale-based).
- **Integration role:** Provides a core retina iPad icon entry.
- **Risks:** `~ipad` naming is conventional but the true binding is via `Contents.json`; renaming without JSON update breaks linkage.
- **Study notes:** Keep this synchronized with the adjacent iPad icon matrix (`76x76 1x`, `83.5x83.5 2x`, etc.).

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/AppIcon.appiconset/Contents.json`
- **Purpose:** Manifest defining app icon slots (`idiom`, `size`, `scale`) and file assignments for the app icon set.
- **Important symbols/configuration:** `info.author = "xcode"`, `info.version = 1`; 18 image slot records; only 4 have `filename` assigned.
- **Dependencies:** Required by Xcode asset catalog format; controls which physical PNG is used per platform/scale combination.
- **Integration role:** Central binding layer between logical icon requirements and concrete files.
- **Risks:** Many slots are currently unassigned (no `filename`), which can produce warnings or missing-icon issues depending on target/build validation strictness.
- **Study notes:** This appears intentional for a manual test fixture; for production-ready sets, audit/fill all required iPhone/iPad slots or confirm tooling auto-generation behavior for the target Xcode flow.

