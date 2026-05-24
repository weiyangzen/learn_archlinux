# Research: sources/desktop/qtbase/src/gui/text/windows/qwindowsdirectwritefontdatabase_p.h

Source group: `group-014409-6a241837458d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsdirectwritefontdatabase.cpp`
- **Purpose:** DirectWrite-backed Windows font database implementation for family population, app-font registration, variable-font axis handling, and fallback list construction.
- **Important symbols/configuration:** `QWindowsDirectWriteFontDatabase`, `DirectWriteScope<T>` (RAII for COM `Release()`), `populateFontDatabase()`, `populateFamily()`, `addApplicationFont()`, `fontEngine(const QFontDef&, void*)`, `supportedWritingSystems()`, `collectAdditionalNames()`.
- **Dependencies:** DirectWrite COM interfaces (`IDWriteFactory6/5/...`, `IDWriteFontFace*`, `IDWriteFontFamily*`), Win32 locale/font APIs (`GetUserDefaultLocaleName`, `EnumFontFamiliesEx`), Qt platform font APIs (`QPlatformFontDatabase::registerFont`).
- **Integration role:** Primary modern Windows path when `directwrite3` is enabled; registers multiple localized/GDI/typographic aliases and bridges to `QWindowsFontEngineDirectWrite`.
- **Risks:** COM lifetime complexity (`AddRef/Release` balance), locale-name duplication collisions, fallback from OS/2 parsing to Unicode-range heuristics can over-report scripts, variable-axis creation can fail silently except warning.
- **Study notes:** Trace registration flow in `populateFontDatabase()` then detail population in `populateFamily()`; compare `addApplicationFont()` behavior to GDI path for feature parity.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsdirectwritefontdatabase_p.h`
- **Purpose:** Private class declaration for the DirectWrite font database specialization.
- **Important symbols/configuration:** `QT_REQUIRE_CONFIG(directwrite3)`, overrides for `populateFontDatabase`, `populateFamily`, `fontEngine`, `fallbacksForFamily`, `addApplicationFont`, `supportsVariableApplicationFonts`, plus static converters from DirectWrite enums.
- **Dependencies:** Inherits `QWindowsFontDatabase`; uses `dwrite_3.h`; stores `QHash<QString, IDWriteFontFamily*>` and bitmap-font set.
- **Integration role:** Declares contract and state used by `.cpp` for DirectWrite-first font enumeration and engine creation.
- **Risks:** Private header with unstable ABI/API; raw COM pointers in containers require strict invalidation discipline.
- **Study notes:** Header is concise map of lifecycle and override surface; use it to orient navigation in the implementation file.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabase.cpp`
- **Purpose:** Core Windows font database (GDI-first with optional DirectWrite selection), including system font enumeration, family/style registration, app-font loading, fallback assembly, and engine creation.
- **Important symbols/configuration:** `useDirectWrite()`, `QWindowsFontEngineData`, `addFontToDatabase()`, `populateFamily()/populateFontDatabase()`, `createEngine()`, `addApplicationFont()`, `removeApplicationFonts()`, `getFamiliesAndSignatures()`, static `m_fontOptions`.
- **Dependencies:** Win32 GDI font APIs (`EnumFontFamiliesEx`, `GetFontData`, `AddFontMemResourceEx`, `CreateFontIndirect`), DirectWrite interop (conditional), registry (`QWinRegistryKey` for EUDC), Qt platform font registration APIs.
- **Integration role:** Central runtime switchboard for Windows text stack; feeds either `QWindowsFontEngine` or `QWindowsFontEngineDirectWrite` and manages private/eudc fonts.
- **Risks:** Marked `Qt-Security score: critical reason: data-parser`; manual parsing of TTF/TTC tables and offsets is sensitive to malformed data; many fallback branches and synthesis paths can diverge behavior across locales and hinting.
- **Study notes:** Review parser helpers (`getTrueTypeFontOffsets`, `getFontTable`) first, then engine-selection logic in `createEngine()` and memory-font lifecycle (`m_uniqueFontData` ref/deref).

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabase_ft.cpp`
- **Purpose:** FreeType-backed Windows font database path, using registry font-file mapping plus GDI enumeration metadata.
- **Important symbols/configuration:** `fontKeys()` cache from registry, `findFontKey()`, `detectColorFont()`, `addFontToDatabase()` (FT variant), `populateFamily()/populateFontDatabase()`, `fallbacksForFamily()`.
- **Dependencies:** FreeType (`FT_New_Face`, `FT_HAS_COLOR`), Windows registry via `QSettings`, Win32 enumeration callbacks, Qt FreeType font DB base (`QFreeTypeFontDatabase`).
- **Integration role:** Alternative backend when using FreeType on Windows; still relies on Win32 enumeration to collect logical names/styles.
- **Risks:** Registry mapping and localized style-name matching can fail for non-English setups; static cached registry snapshot may stale if fonts change at runtime.
- **Study notes:** Compare its `addFontToDatabase()` with non-FT version to see differences in handle type (`FontFile*`) and color-font detection path.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabase_ft_p.h`
- **Purpose:** Private declaration for the FreeType-based Windows font database subclass.
- **Important symbols/configuration:** Overrides for populate/engine/fallback/fontDir/defaultFont; `m_hasPopulatedAliases` guard.
- **Dependencies:** Inherits `QFreeTypeFontDatabase`; includes Win headers for LOGFONT/HDC interactions in implementation.
- **Integration role:** Defines FT backend interface expected by platform integration.
- **Risks:** Minimal on its own; behavior risk sits in implementation and backend-selection conditions elsewhere.
- **Study notes:** Useful as quick checklist of FT-specific override points.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabase_p.h`
- **Purpose:** Private declaration for main Windows font database class and shared font-name/value helper structs/functions.
- **Important symbols/configuration:** `FontOptions` (`DontUseDirectWriteFonts`, `DontUseColorFonts`), `FontHandle` (optional `IDWriteFontFace*`), app-font and unique-font tracking structures, helper declarations (`qt_getCanonicalFontNames`, `qt_getEnglishName`).
- **Dependencies:** Inherits `QWindowsFontDatabaseBase`; conditionally references DirectWrite types; uses mutex/map for unique memory-font handles.
- **Integration role:** Contract for main GDI/DirectWrite hybrid database implementation.
- **Risks:** `FontHandle` dual-mode ownership (GDI name vs DirectWrite face pointer) is subtle and easy to misuse.
- **Study notes:** Read before `.cpp` to understand ownership fields and static/global knobs (`m_fontOptions`).

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabasebase.cpp`
- **Purpose:** Shared Windows font DB base utilities: LOGFONT conversion, system defaults, embedded-font table editing/parsing, DirectWrite custom loader/stream for in-memory fonts.
- **Important symbols/configuration:** `EmbeddedFont` methods (`tableDirectoryEntry`, `familyName`, `changeFamilyName`, `updateFromOS2Table`), DirectWrite loader classes (`DirectWriteFontFileLoader`, `DirectWriteFontFileStream`, `QCustomFontFileLoader`), `createDirectWriteFactory()`, `createDirectWriteFaces()`.
- **Dependencies:** Win32 + DirectWrite COM + Qt thread-local storage (`QThreadStorage`) + endian utilities.
- **Integration role:** Foundational layer used by both GDI and DirectWrite databases for shared parsing and in-memory font-face creation.
- **Risks:** Also marked `Qt-Security score: critical reason: data-parser`; packed-struct parsing and offset arithmetic are attack surfaces; custom COM loader keying by raw data pointer depends on data lifetime assumptions.
- **Study notes:** Key file for understanding embedded font loading pipeline and DirectWrite factory fallback sequence (Factory6→...→Factory).

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontdatabasebase_p.h`
- **Purpose:** Base class declarations for Windows font DB infrastructure and per-thread engine data.
- **Important symbols/configuration:** `QWindowsFontEngineData` (gamma table, ClearType flag, shared HDC, DirectWrite factory/interops), `QWindowsFontDatabaseBase` helper APIs, `EmbeddedFont` nested class, optional `m_fontFileLoader`.
- **Dependencies:** `QPlatformFontDatabase`, Win32 types, optional DirectWrite forward declarations.
- **Integration role:** Defines cross-backend primitives used by `QWindowsFontDatabase`, `QWindowsDirectWriteFontDatabase`, and FT path where applicable.
- **Risks:** Thread-local shared data initialization order and backend-conditional members can cause subtle runtime differences.
- **Study notes:** Start here to map which helpers are static/global vs per-instance/per-thread.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontengine.cpp`
- **Purpose:** GDI-based font engine implementation for glyph mapping, metrics, outlines, rasterization (alpha/ClearType), sfnt access, and cloning.
- **Important symbols/configuration:** `QWindowsFontEngine`, `getCMap()`, `stringToCMap()`, `recalcAdvances()`, `addGlyphToPath()`, `alphaMapForGlyph()`, `alphaRGBMapForGlyph()`, `synthesized()`, `cloneWithSize()`.
- **Dependencies:** Heavy Win32 GDI (`GetGlyphOutline`, `GetTextMetrics`, `ExtTextOut`, `GetFontData`), Qt painter/path/raster internals, optional DirectWrite include for interop types.
- **Integration role:** Legacy/compat engine used when DirectWrite is not chosen or unavailable; provides rendering and metrics consumed by Qt text/layout pipeline.
- **Risks:** Marked `Qt-Security score: critical reason: data-parser`; multiple low-level buffer allocations and WinAPI result handling; transform/outlines path has many failure branches; cached metric buffers are manually managed.
- **Study notes:** Follow lifecycle: constructor initializes metrics/cmap, render paths split into outline vs bitmap, destructor handles unique memory-font reference release via database.

### FILE: `sources/desktop/qtbase/src/gui/text/windows/qwindowsfontengine_p.h`
- **Purpose:** Private declaration of the GDI font engine interface and internal state.
- **Important symbols/configuration:** Override surface for glyph mapping/metrics/raster/outlines, caches (`widthCache`, `designAdvances`), flags (`ttf`, `hasOutline`, `cffTable`, `hasUnreliableOutline`), `uniqueFamilyName` tracking.
- **Dependencies:** Extends `QFontEngine`; uses Win32 font handles and shared `QWindowsFontEngineData`.
- **Integration role:** Defines the concrete engine contract instantiated by `QWindowsFontDatabase::createEngine()` fallback path.
- **Risks:** Raw pointers and bitfields require careful init/cleanup; mutable caches in const methods can hide threading assumptions.
- **Study notes:** Use header to quickly locate hot paths in `.cpp` for shaping (`stringToCMap`) and rendering (`alphaMapForGlyph`, `addOutlineToPath`).

