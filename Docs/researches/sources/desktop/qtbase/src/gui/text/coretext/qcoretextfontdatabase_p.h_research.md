# Research: sources/desktop/qtbase/src/gui/text/coretext/qcoretextfontdatabase_p.h

Source group: `group-014406-54a8f29d5181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/coretext/qcoretextfontdatabase.mm`

- **Purpose**
  - CoreText-backed `QPlatformFontDatabase` implementation for macOS/iOS: font discovery, registration, theme font resolution, fallback selection, and app-font loading.
- **Important symbols/config**
  - `QCoreTextFontDatabase::populateFontDatabase()`: enumerates families, hardcoded script fallback map (Catalina+), theme fonts, deferred descriptor population.
  - `populateFamilyAliases()`: one-time expensive localized/non-localized alias reverse mapping (macOS only).
  - `populateFromDescriptor()`: extracts traits + registers fonts into Qt DB.
  - `fallbacksForFamily(...)`: combines CoreText cascade, style-hint fallback, script-specific extras, hardcoded Noto fallback injection, final script-aware sorting.
  - `addApplicationFont(...)`: builds descriptors from data/URL, tags descriptors with custom attributes (`QtFontDataAttribute`, instance index), registers each face.
  - Build/runtime toggles: `Q_OS_MACOS`, `QT_PLATFORM_UIKIT`, `QT_NO_FREETYPE`, `QT_NO_HARDCODED_FALLBACK_FONTS`, FreeType version gate.
- **Dependencies**
  - Apple frameworks: CoreText/CoreGraphics/AppKit/UIKit.
  - Qt internals: `QPlatformFontDatabase`, `QFontDatabasePrivate`, `QWindowSystemInterface`, `QPlatformTheme`, `QCoreTextFontEngine`, optional `QFontEngineFT`.
- **Integration role**
  - Primary platform bridge from OS font metadata/descriptors to Qt’s internal font registry and runtime font engine creation.
  - Handles lifecycle hooks (`invalidate`, macOS font-change notification) to keep Qt font state coherent with system changes.
- **Risks**
  - Marked security-critical (`data-parser`): untrusted font data path via app fonts and SFNT table reads.
  - Large fallback/alias logic can regress performance or produce ordering mismatches for scripts/emoji.
  - Memory/lifetime hazards around descriptor-retained raw pointers (`QByteArray*`) and manual `releaseHandle`.
- **Study notes**
  - Trace flow: `populateThemeFonts` (deferred descriptors) -> `populateFontDatabase` -> `populateFromDescriptor`.
  - Validate fallback behavior for empty family, missing family, emoji script, and hardcoded Noto paths.
  - Compare CoreText vs FreeType engine branch behavior for color/variable fonts.

---

## `sources/desktop/qtbase/src/gui/text/coretext/qcoretextfontdatabase_p.h`

- **Purpose**
  - Private declaration of CoreText font DB class and templated engine factory split.
- **Important symbols/config**
  - `QCoreTextFontDatabase` overrides: population, aliases, fallback resolution, app-font loading, scalability/support flags.
  - `shouldForceColorFont(...)` is virtual and engine-specific.
  - State caches: `m_themeFonts`, `m_systemFontDescriptors`, `m_hardcodedFallbackFonts`, `m_privateFamilies`, `m_hasPopulatedAliases`.
  - `QCoreTextFontDatabaseEngineFactory<T>`: plugs concrete engine type into shared DB behavior.
- **Dependencies**
  - Qt QPA interfaces (`QPlatformFontDatabase`, `QPlatformTheme`) + CoreFoundation/CoreText forward-declared types.
- **Integration role**
  - Defines contract between platform font DB and concrete engine backends (`QCoreTextFontEngine`, optional `QFontEngineFT`).
- **Risks**
  - Private API warning: internal-only and version-unstable.
  - Raw `QFont*` cache ownership and handle lifecycle correctness are critical.
- **Study notes**
  - Read alongside `.mm` for actual policy/behavior; header gives architecture and extension points.

---

## `sources/desktop/qtbase/src/gui/text/coretext/qfontengine_coretext.mm`

- **Purpose**
  - CoreText-backed `QFontEngine` implementation: glyph mapping, metrics, rasterization/path conversion, smoothing and synthesis behavior, variation-axis exposure.
- **Important symbols/config**
  - `ct_getSfntTable(...)`: low-level SFNT table extraction used by DB/engine logic.
  - `qtWeightFromCFWeight(...)`: maps Apple normalized weight to Qt weight enum.
  - `init()`: sets face identity, style/weight synthesis flags, glyph format (A8/A32/ARGB), OS/2-derived metrics, variable axes list.
  - Rendering pipeline: `draw(...)`, `imageForGlyph(...)`, `alphaMapForGlyph(...)`, `alphaRGBMapForGlyph(...)`, `bitmapForGlyph(...)`.
  - Font smoothing detection cache: `fontSmoothing()` probes runtime behavior (Disabled/Subpixel/Grayscale).
  - Synthesis controls via env vars: `QT_NO_SYNTHESIZED_BOLD`, `QT_NO_SYNTHESIZED_ITALIC`.
- **Dependencies**
  - CoreText/CoreGraphics, AppKit/UIKit, Qt painting/text internals, optional settings/theme state for smoothing/color-scheme behavior.
- **Integration role**
  - Runtime text engine used by Qt text layout/painting once DB selects a font; provides metrics + glyph images and paths.
- **Risks**
  - Also marked security-critical (`data-parser`) due to font table parsing and raw font ingestion.
  - Complex smoothing/color-path logic (especially Mojave grayscale workaround) can cause visual regressions.
  - Known CoreText leak caveat in raw-font creation path (`CTFontCreateWithGraphicsFont` retain behavior).
- **Study notes**
  - Verify synthetic bold/italic and stretch transforms in both `draw()` and glyph-cache path for consistency.
  - Audit color glyph handling separately (`Format_ARGB`, CTM vs text matrix code paths).

---

## `sources/desktop/qtbase/src/gui/text/coretext/qfontengine_coretext_p.h`

- **Purpose**
  - Private interface for `QCoreTextFontEngine`, exposing full Qt font-engine override surface plus CoreText-specific helpers.
- **Important symbols/config**
  - Declares core overrides: cmap, advances, metrics, glyph images, transforms, kerning, properties, variable axes.
  - Declares smoothing API (`FontSmoothing`, `fontSmoothingGamma`) and static helpers (`ct_getSfntTable`, `qtWeightFromCFWeight`, `create`).
  - Maintains CoreText handles (`ctfont`, `cgFont`) and synthesis/metrics caches.
- **Dependencies**
  - `qfontengine_p.h`, `qcore_mac_p.h`, Apple text/graphics headers.
- **Integration role**
  - Defines the engine contract consumed by Qt text stack and instantiated by the CoreText font DB factory.
- **Risks**
  - Private/internal header: binary and source instability by design.
  - Handle ownership and cached mutable state (`kerningPairsLoaded`) require thread/lifecycle discipline.
- **Study notes**
  - Pair with `.mm` to map each override to CoreText APIs and understand where fallback to base `QFontEngine` occurs.

