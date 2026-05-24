# Research: sources/gaming/wine/dlls/uxtheme/scrollbar.c

Source group: `group-019567-76bc158dd713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/uxtheme/Makefile.in`
- **Purpose:** Build recipe for `uxtheme.dll` in Wine.
- **Important symbols/config:** `MODULE=uxtheme.dll`, `IMPORTLIB=uxtheme`, `IMPORTS=user32 gdi32 advapi32`, `DELAYIMPORTS=msimg32`, `_UXTHEME_` define, and the source list that composes the DLL.
- **Dependencies:** Strong GDI/User theming surface; delayed `msimg32` matches optional alpha/transparent blits.
- **Integration role:** Declares compilation/link boundary and which translation units provide exported UXTheme behavior.
- **Risks/study notes:** If adding new APIs, update `SOURCES` and import sets consistently; delayed import implies runtime path differences for blend APIs.

## `sources/gaming/wine/dlls/uxtheme/buffer.c`
- **Purpose:** Implements buffered painting APIs (`BeginBufferedPaint`, `EndBufferedPaint`, accessors).
- **Important symbols/config:** `struct paintbuffer` tracks target/memory DC, bitmap, rect, and optional DIB bits; supports `BPBF_COMPATIBLEBITMAP`, `BPBF_DIB`, `BPBF_TOPDOWNDIB`, `BPBF_TOPDOWNMONODIB`.
- **Dependencies:** GDI (`CreateCompatibleDC`, `CreateDIBSection`, `BitBlt`) and UXTheme buffer API contracts.
- **Integration role:** Supplies flicker-reduction primitives used by themed controls/windows.
- **Risks:** Multiple APIs are stubs (`BufferedPaintClear`, alpha APIs, animation APIs). `malloc` and some DC creation paths are not fully guarded before dereference. Handle model is raw pointer cast (`HPAINTBUFFER`), so misuse can crash.

## `sources/gaming/wine/dlls/uxtheme/dialog.c`
- **Purpose:** Dialog-specific themed background handling via custom defdlg proc wrapper.
- **Important symbols/config:** `atDialogThemeEnabled` property flag usage, per-window cached brush key `wine_dialog_brush`, `UXTHEME_DefDlgProc`.
- **Dependencies:** UXTheme core APIs (`IsThemeActive`, `OpenThemeData`, `DrawThemeBackground`) + window props + dialog message flow.
- **Integration role:** Bridges dialog erase/ctlcolor behavior with tab-body themed textures when enabled.
- **Risks:** Pattern-brush tiling artifacts at high DPI are acknowledged; brush lifecycle must stay paired (`destroy_dialog_brush`) to avoid GDI leaks.

## `sources/gaming/wine/dlls/uxtheme/draw.c`
- **Purpose:** Main themed rendering engine (backgrounds, glyphs, edges, icons, text, sizes, regions).
- **Important symbols/config:**  
  `DrawThemeBackground(Ex)`, `UXTHEME_LoadImage/SelectImage`, `get_transparency`, `UXTHEME_DrawImageBackground`, edge tables (`LT*`, `RB*`), `DrawThemeEdge`, `DrawThemeTextEx`, `GetThemePartSize`, `GetThemeBackgroundRegion`.
- **Dependencies:** Heavy GDI/User32 + `msstyles` property resolution + `msimg32` blending functions.
- **Integration role:** Core implementation that turns msstyles properties into pixels and geometry.
- **Risks:** Several incomplete paths (`GetThemeBitmap`, `GetThemeStream`, partial gradient support, unimplemented font glyph). Complex clipping/viewport/9-slice logic is sensitive to off-by-one and negative-size cases.

## `sources/gaming/wine/dlls/uxtheme/main.c`
- **Purpose:** DLL entrypoint and lifecycle hooks.
- **Important symbols/config:** `DllMain` calls `UXTHEME_InitSystem` on attach and `UXTHEME_UninitSystem` on process detach.
- **Dependencies:** Internal system init/uninit functions from `uxthemedll.h`.
- **Integration role:** Central bootstrapping/teardown for theme subsystem state.
- **Risks/study notes:** Minimal logic by design; detach skips cleanup on process termination (`reserved` non-NULL), matching common DLL semantics.

## `sources/gaming/wine/dlls/uxtheme/metric.c`
- **Purpose:** Implements system/theme metric accessors (`GetThemeSys*`, transition durations).
- **Important symbols/config:** Uses `MSSTYLES_FindMetric` first, then system fallbacks (`SystemParametersInfoW`, `GetSysColor`, `GetSystemMetrics`).
- **Dependencies:** msstyles parsed metrics + Win32 SPI/system metrics.
- **Integration role:** Exposes themed global values to callers while preserving compatibility fallback behavior.
- **Risks:** Unknown IDs often map to `STG_E_INVALIDPARAMETER`; behavior depends on correct metric parsing from theme ini.

## `sources/gaming/wine/dlls/uxtheme/msstyles.c`
- **Purpose:** Loads, parses, and serves `.msstyles` theme data (classes, parts/states, properties, metrics, bitmap cache).
- **Important symbols/config:**  
  `THEME_FILE/THEME_CLASS/THEME_PARTSTATE/THEME_PROPERTY`, `tfActiveTheme`, `MSSTYLES_OpenThemeFile`, `MSSTYLES_ParseThemeIni`, `MSSTYLES_OpenThemeClass`, `MSSTYLES_FindProperty`, `MSSTYLES_LoadBitmap`.
- **Dependencies:** Resource loading (`LoadLibraryExW` as datafile), INI parser (`UXINI_*`), style maps (`MSSTYLES_Lookup*`), GDI.
- **Integration role:** Data backbone for nearly all higher-level drawing/property APIs.
- **Risks:**  
  - Parsing/tokenization correctness is critical; malformed theme data can propagate subtle rendering errors.  
  - `MSSTYLES_GetNextLong` appears to skip `'-'` in the pre-scan loop, making negative parsing suspicious.  
  - Override-chain assignment in `MSSTYLES_ParseThemeIni` looks fragile (app-class override wiring merits audit).  
  - Bitmap cache lifetime and reference counting are central leak/use-after-free risk zones.

## `sources/gaming/wine/dlls/uxtheme/msstyles.h`
- **Purpose:** Internal data model + function contracts for msstyles subsystem.
- **Important symbols/config:** Struct definitions for theme graph (`THEME_FILE`, `THEME_CLASS`, `THEME_PARTSTATE`, `THEME_PROPERTY`, `THEME_IMAGE`) and parsing/query APIs.
- **Dependencies:** Shared by property/draw/metric code and INI helper layer.
- **Integration role:** Defines ABI between parsing/storage and consumers.
- **Risks/study notes:** Raw pointer-linked lists and manual refcounting require strict ownership discipline across close/open calls.

## `sources/gaming/wine/dlls/uxtheme/property.c`
- **Purpose:** Implements `GetTheme*` property retrieval APIs for typed values.
- **Important symbols/config:** Per-type wrappers (`GetThemeColor`, `GetThemeFont`, `GetThemeMargins`, etc.) + generic `GetThemeMetric` + `GetThemePropertyOrigin`.
- **Dependencies:** `MSSTYLES_FindProperty` and typed decoders in `msstyles.c`.
- **Integration role:** Public API facade from HTHEME + part/state/property IDs into typed outputs.
- **Risks:** Correct primitive matching is strict; callers may see `E_PROP_ID_UNSUPPORTED` frequently for missing/typed-mismatch properties.

## `sources/gaming/wine/dlls/uxtheme/rsrc.rc`
- **Purpose:** Declares module resources.
- **Important symbols/config:** Embeds manifest resource `1 RT_MANIFEST uxtheme.manifest`.
- **Dependencies:** Build resource pipeline.
- **Integration role:** Activates side-by-side/manifest behavior for the DLL.
- **Risks/study notes:** Manifest mismatch can alter activation context and API behavior subtly.

## `sources/gaming/wine/dlls/uxtheme/scrollbar.c`
- **Purpose:** Themed drawing and window-proc integration for scrollbars.
- **Important symbols/config:** `UXTHEME_ScrollBarDraw`, `UXTHEME_ScrollbarWndProc`; state mapping for arrows/tracks/thumb/gripper; `OpenThemeDataForDpi`.
- **Dependencies:** User scrollbar internals (`user_api.pScrollBar*`), `vssym32` part/state IDs, theme APIs.
- **Integration role:** Replaces/falls back from native scrollbar paint path depending on theme availability.
- **Risks:** Stateful hit-test/tracking logic is intricate; wrong state transitions can cause visual desync. Must correctly close/reopen theme handles on lifecycle/theme-change messages.

## `sources/gaming/wine/dlls/uxtheme/stylemap.c`
- **Purpose:** Static lookup tables for property names, enum strings, and class/part/state name mappings.
- **Important symbols/config:** `mapProperty`, `mapEnum`, many `class*` tables, `mapClass`; key functions `MSSTYLES_LookupProperty`, `MSSTYLES_LookupEnum`, `MSSTYLES_LookupPartState`.
- **Dependencies:** Used by msstyles parser/property resolution.
- **Integration role:** Canonical translation layer from textual theme INI tokens to numeric `vssym32` IDs.
- **Risks:** `MSSTYLES_LookupProperty` uses `bsearch`, so `mapProperty` must remain sorted; any unsorted insertion silently breaks lookups. Large static tables are high-maintenance and easy to drift from platform behavior.

