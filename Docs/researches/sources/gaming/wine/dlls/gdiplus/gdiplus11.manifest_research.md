# Research: sources/gaming/wine/dlls/gdiplus/gdiplus11.manifest

Source group: `group-018850-cd9f8b3bdf13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdiplus/Makefile.in`
- **Purpose**: Build definition for Wine’s `gdiplus.dll` module and import library.
- **Important symbols/configuration**:
  - `MODULE = gdiplus.dll`, `IMPORTLIB = gdiplus`.
  - `IMPORTS = uuid shlwapi ole32 oleaut32 user32 gdi32`; `DELAYIMPORTS = mlang windowscodecs`.
  - `VER_PRODUCTVERSION = 6,1,7601,17514` (Windows-compatible versioning target).
  - `SOURCES` enumerates core implementation files (brushes, fonts, graphics, image, matrix, paths, etc.).
- **Dependencies**: Core Win32/GDI/OLE + delayed text/image codec dependencies.
- **Integration role**: Central build wiring; controls link-time/runtime DLL behavior and which translation units become exported implementation.
- **Risks**: Delay-load failures for `mlang/windowscodecs` can surface at runtime in code paths that need them.
- **Study notes**: Good entry point for module surface and file-level decomposition.

---

### `sources/gaming/wine/dlls/gdiplus/brush.c`
- **Purpose**: Implements GDI+ brush creation, cloning, property getters/setters, transforms, and deletion for solid/hatch/line/path-gradient/texture brushes.
- **Important symbols/configuration**:
  - `GdipCloneBrush`, `GdipDeleteBrush`.
  - Static `HatchBrushes[][9]` pattern table + `get_hatch_data`.
  - Constructors: `GdipCreateHatchBrush`, `GdipCreateLineBrush*`, `GdipCreatePathGradient*`, `GdipCreateTexture*`, `GdipCreateSolidFill`.
  - Blend APIs: `GdipSet/GetLineBlend`, `...PresetBlend`, `...SigmaBlend`, and path-gradient analogues.
  - Transform APIs for texture/line/path-gradient brushes.
- **Dependencies**:
  - Heavy use of `gdiplus_private.h` structs (`GpLineGradient`, `GpPathGradient`, `GpTexture`).
  - Calls into path/image/matrix/image-attributes APIs (`GdipClonePath`, `GdipCloneBitmapArea`, matrix ops, etc.).
- **Integration role**: Core stateful brush backend consumed by rendering and pen code paths.
- **Risks**:
  - Several behavioral quirks/stubs: e.g., `GdipRotateLineTransform` returns `NotImplemented`, path-gradient path get/set stubs.
  - Some status returns intentionally match native oddities (`OutOfMemory` for geometric invalid input in places).
  - Complex allocation/free paths; correctness depends on strict pairing with `GdipDeleteBrush`.
- **Study notes**: Track brush type dispatch (`brush->bt`) first; then follow type-specific memory ownership and transform semantics.

---

### `sources/gaming/wine/dlls/gdiplus/customlinecap.c`
- **Purpose**: Implements custom line cap and adjustable arrow cap object lifecycle and property APIs.
- **Important symbols/configuration**:
  - `GdipCreateCustomLineCap`, `GdipCloneCustomLineCap`, `GdipDeleteCustomLineCap`.
  - `GdipCreateAdjustableArrowCap` and getters/setters.
  - Internal helpers: `init_custom_linecap`, `arrowcap_update_path`.
- **Dependencies**:
  - Uses `GpCustomLineCap` / `GpAdjustableArrowCap` definitions from `gdiplus_private.h`.
  - Uses path data layout (`GpPathData`) but does not render directly.
- **Integration role**: Supplies cap geometry/state used by pen rendering logic in other units.
- **Risks**:
  - `LineJoin` comment notes partial semantics (“ignored now”).
  - Cap geometry precision limitation is explicitly documented (`NotImplemented` scenario for extreme geometry placement).
- **Study notes**: `arrowcap_update_path` is the key behavior function; all adjustable cap setters funnel through it.

---

### `sources/gaming/wine/dlls/gdiplus/font.c`
- **Purpose**: Font and font-family subsystem: creation from families/DC/logfont, metric extraction, installed/private font collections, generic family fallback logic.
- **Important symbols/configuration**:
  - Font object APIs: `GdipCreateFont*`, `GdipDeleteFont`, `GdipGetLogFont*`, `GdipGetFontHeight*`.
  - Family APIs: `GdipCreateFontFamilyFromName`, `GdipCloneFontFamily`, metric queries (`GdipGetEmHeight`, `GdipGetLineSpacing`, etc.).
  - Collection APIs: `GdipNewInstalledFontCollection`, `GdipNewPrivateFontCollection`, `GdipPrivateAddFontFile`, `GdipPrivateAddMemoryFont`.
  - TrueType parsing helpers (`load_ttf_name_id`, name-table structs, mac language table).
  - Global installed cache: `installedFontCollection` protected by `font_cs`.
- **Dependencies**:
  - Strong Win32 GDI dependency (`EnumFontFamilies*`, `GetOutlineTextMetricsW`, `GetFontData`, `AddFontMemResourceEx`).
  - Uses conversion helpers from module (`units_to_pixels`, `pixels_to_units`, matrix/property transforms).
- **Integration role**: Provides text metrics and font object materialization for string layout/drawing paths across gdiplus.
- **Risks**:
  - Some style/language handling is partial (`FIXME` for multilingual family names; style ignored in some metrics).
  - Shared installed font cache lifecycle tied to DLL process lifetime.
  - Parsing binary font tables is bounds-checked but still a high-complexity correctness/security-sensitive area.
- **Study notes**: Follow three layers separately: font object APIs, family metrics APIs, collection loading/caching pipeline.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus.c`
- **Purpose**: Core module glue: DLL startup/shutdown, GDI+ startup API, shared math/unit/path/color helper utilities.
- **Important symbols/configuration**:
  - `DllMain`, `GdiplusStartup`, `GdiplusShutdown_wrapper`, notification hook stubs.
  - Unit conversion constants (`mm_per_inch`, `point_per_inch`) and converters (`units_to_pixels`, `pixels_to_units`, `units_scale`).
  - Geometry helpers: `arc2polybezier`, `gdiplus_atan2`, spline control-point helpers.
  - Color/pixel helpers: `ARGB2COLORREF`, `ARGB2BMP`, `convert_32bppARGB_to_32bppPARGB`.
  - Region cleanup helper `delete_element`; debug formatters.
- **Dependencies**:
  - Shared by many source files via `gdiplus_private.h`.
  - Calls init/free functions for generic string format and installed font caches.
- **Integration role**: Foundational utility layer + process lifecycle hooks for whole `gdiplus.dll`.
- **Risks**:
  - Startup token is placeholder (`0xdeadbeef`), object tracking not implemented in shutdown wrapper.
  - Alpha/color conversion helpers may not match all native edge semantics (explicit FIXME on alpha handling in COLORREF conversion).
- **Study notes**: Treat this as the module’s “runtime substrate”; many subtle rendering/math behaviors originate here.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus.manifest`
- **Purpose**: Side-by-side assembly manifest for `Microsoft.Windows.GdiPlus` version `1.0.6000.16386`.
- **Important symbols/configuration**:
  - `assemblyIdentity` with `publicKeyToken="6595b64144ccf1df"`.
  - Declares `gdiplus.dll` as contained file.
- **Dependencies**: Windows SxS manifest consumption.
- **Integration role**: Compatibility identity/resource for loader and app manifests.
- **Risks**: Version mismatch with requested policy could affect app compatibility expectations.
- **Study notes**: Compare with `gdiplus11.manifest` to see dual identity strategy.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus.rc`
- **Purpose**: Resource script embedding manifests into `gdiplus.dll`.
- **Important symbols/configuration**:
  - `WINE_MANIFEST 24 gdiplus.manifest`
  - `WINE_MANIFEST11 24 gdiplus11.manifest`
- **Dependencies**: Build-time resource toolchain + manifest files.
- **Integration role**: Binds both manifest variants into DLL resources for compatibility across consumers.
- **Risks**: Incorrect resource IDs/manifest pairing would break activation context behavior.
- **Study notes**: Minimal file but critical for runtime identity packaging.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus.spec`
- **Purpose**: Export table contract for `gdiplus.dll` (ordinal + signature + implementation mapping/stub status).
- **Important symbols/configuration**:
  - Hundreds of `stdcall` exports covering brushes, fonts, graphics, image, region, matrix, metafile, effects.
  - Explicit `stub` entries document unimplemented APIs.
  - `GdiplusShutdown` mapped to `GdiplusShutdown_wrapper`.
- **Dependencies**: Must match implementation across C files and expected ABI from Windows apps.
- **Integration role**: Primary ABI surface for Wine loader and app calls.
- **Risks**:
  - Any signature/ordinal mismatch is high-impact ABI break.
  - Stubbed functions may cause runtime feature gaps in applications.
- **Study notes**: Use this as authoritative completeness map; cross-check stubs against app requirements.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus11.manifest`
- **Purpose**: Alternate assembly identity for GDI+ version `1.1.7601.23038`.
- **Important symbols/configuration**:
  - Same assembly name/token as v1.0 manifest, different version.
- **Dependencies**: SxS manifest resolution rules.
- **Integration role**: Improves compatibility with applications expecting newer GDI+ assembly identity.
- **Risks**: Divergent version expectations vs implemented behavior can still produce app-specific issues.
- **Study notes**: Works with `gdiplus.rc` dual embedding.

---

### `sources/gaming/wine/dlls/gdiplus/gdiplus_private.h`
- **Purpose**: Internal shared header defining core structs, constants, helpers, and cross-file function prototypes for the gdiplus implementation.
- **Important symbols/configuration**:
  - Core object layouts: `GpGraphics`, `GpBrush` variants, `GpPath`, `GpPen`, `GpFont`, `GpImage`, `GpBitmap`, `GpMetafile`, `GpRegion`, `GpImageAttributes`, etc.
  - Utility constants/macros: `MAX_ARC_PTS`, `TENSION_CONST`, `PIXELFORMATBPP`, conversion helpers.
  - Inline helpers: `gdip_round`, `deg2rad`, `color_over`, lock helpers.
  - Declares many subsystem entry points (metafile ops, transforms, encoding, formatting, regions, hatch data).
- **Dependencies**:
  - Includes Win32 headers, COM/WIC interfaces, and public `gdiplus.h`.
- **Integration role**: Internal ABI for all compilation units; struct layout consistency is critical.
- **Risks**:
  - Manual memory ownership across many structs is error-prone.
  - Any struct layout drift can break assumptions across files.
  - Internal/public behavior divergence risk because many semantics are implemented via private fields.
- **Study notes**: Best single file to understand data model and ownership boundaries before reading per-feature `.c` files.

