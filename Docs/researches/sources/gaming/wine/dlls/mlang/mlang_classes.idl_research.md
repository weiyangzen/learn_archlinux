# Research: sources/gaming/wine/dlls/mlang/mlang_classes.idl

Source group: `group-019027-47c4dd4c8c73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mlang/Makefile.in`
- **Purpose:** Build recipe for Wine’s `mlang.dll` (Microsoft MultiLanguage emulation layer).
- **Important config:**
  - `MODULE = mlang.dll`, `IMPORTLIB = mlang`.
  - Static imports: `uuid`, `ole32`, `gdi32`, `advapi32`.
  - Delay-load import: `oleaut32`.
  - Sources compiled: `mlang.c`, `mlang.rc`, `mlang_classes.idl`.
- **Integration role:** Defines this DLL as both COM-style runtime (`DllGetClassObject`, etc.) and charset conversion API export provider.
- **Risk notes:** Delay-import on `oleaut32` means BSTR/automation paths may fail later at runtime if not resolvable, not at load time.

## FILE: `sources/gaming/wine/dlls/mlang/mlang.c`
- **Purpose:** Core implementation of MLANG APIs and COM objects (IMultiLanguage/IMultiLanguage3, font-linking interfaces, codepage/script/RFC1766 enumerators, conversion helpers).
- **Important symbols/configuration:**
  - Data model: `MIME_CP_INFO`, `mlang_data[]` with per-language codepage families, charset names, font defaults, script IDs.
  - Public conversion exports: `ConvertINetString`, `ConvertINetMultiByteToUnicode`, `ConvertINetUnicodeToMultiByte`, `IsConvertINetStringAvailable`.
  - COM activation: `DllGetClassObject` via `object_creation[]` (`CLSID_CMultiLanguage`, `CLSID_CMLangConvertCharset`).
  - Lifetime/global state: `dll_count` (for `DllCanUnloadNow`), `font_link_global` singleton via `InitOnceExecuteOnce`.
  - Font mapping cache: `font_cache` guarded by `font_cache_critical`.
- **Dependencies:**
  - Win32 NLS and charset APIs: `MultiByteToWideChar`, `WideCharToMultiByte`, `IsValidCodePage`, `TranslateCharsetInfo`, locale APIs.
  - GDI font discovery/mapping: `EnumFontFamiliesExW`, `GetTextCharsetInfo`, `GetFontUnicodeRanges`.
  - COM/OLE stream support: `IClassFactory`, `IStream`, `SysAllocString`.
- **Integration role:**
  - Bridges exported C APIs and COM interfaces onto shared conversion/codepage tables.
  - Supplies language/script/font metadata used by callers selecting renderable fonts and conversion routes.
  - Provides registry-independent runtime behavior, while still compatible with registry-based MIME metadata.
- **Risks / gaps:**
  - Multiple `E_NOTIMPL`/stub paths (`DetectInputCodepage`, `DetectCodepageInIStream`, `ConvertStringReset`, `IMLangConvertCharset_DoConversion`, `IEnum*::Clone`, etc.).
  - Several methods ignore documented parameters (`dwFlag`, fallback strings, `LangId` in some enum creation).
  - `CMLangString` class is not creatable here (not in `object_creation[]`) despite being declared in IDL.
  - Possible data drift risk between hardcoded `mlang_data[]` and registry (`mlang.rgs`) charset/codepage maps.
  - Some allocation paths assume success before use in conversion helpers; low-memory behavior may be fragile.
- **Study notes:**
  - Japanese path is special-cased with manual JIS/SJIS/EUC handling (`DetectJapaneseCode`, `ConvertJIS2SJIS`, `ConvertSJIS2JIS`).
  - Convertibility logic is family-based (`GetFamilyCodePage`): direct success for same family or any Unicode endpoint.
  - `IMLangFontLink*` and `IMultiLanguage*` mostly delegate to `IMultiLanguage3` implementation, simplifying behavior tracing.

## FILE: `sources/gaming/wine/dlls/mlang/mlang.rc`
- **Purpose:** Resource script wiring DLL registration data into the binary.
- **Important config:** `2 WINE_REGISTRY mlang.rgs` embeds registry script resource.
- **Integration role:** Used by `DllRegisterServer`/`DllUnregisterServer` flow to materialize MIME database keys.
- **Risk notes:** Any mismatch between runtime hardcoded tables and this resource can create observable differences across API vs registry consumers.

## FILE: `sources/gaming/wine/dlls/mlang/mlang.rgs`
- **Purpose:** Registry schema for `HKCR\MIME\Database\Charset` and `...Codepage` mappings, including aliases.
- **Important symbols/configuration:**
  - Canonical charset entries map `Codepage` and `InternetEncoding`.
  - Extensive alias normalization via `AliasForCharset` (case/style variants and legacy names).
  - Codepage nodes define `BodyCharset`, `Family`, and in some cases script-specific fonts.
- **Dependencies:** Consumed by COM registration pipeline and by software that queries MIME database from registry.
- **Integration role:** External metadata contract complementary to in-code tables in `mlang.c`.
- **Risks:**
  - High maintenance surface; easy for alias/codepage-family inconsistencies to emerge.
  - Contains values not visibly mirrored in `mlang_data[]` (or different family assignments), which can cause divergent behavior.
- **Study notes:** Treat this as compatibility data for legacy MIME name resolution; verify parity with `mlang_data[]` when debugging charset lookup differences.

## FILE: `sources/gaming/wine/dlls/mlang/mlang.spec`
- **Purpose:** Export table/ABI contract for `mlang.dll`.
- **Important symbols/configuration:**
  - Ordinal exports 110–123 cover inet-string conversion and RFC1766 helpers.
  - `ConvertINetReset` is declared as `stub`.
  - Private COM exports: `DllCanUnloadNow`, `DllGetClassObject`, registration entrypoints.
  - Extra export: `GetGlobalFontLinkObject`.
- **Integration role:** Defines how external binaries resolve mlang functions by name/ordinal in Wine.
- **Risk notes:** Stubbed export preserves linkage compatibility but not functional parity for callers expecting full behavior.

## FILE: `sources/gaming/wine/dlls/mlang/mlang_classes.idl`
- **Purpose:** COM coclass registration/type metadata for MLANG classes.
- **Important symbols/configuration:**
  - `CMultiLanguage` CLSID `275c23e2-...`.
  - `CMLangString` CLSID `c04d65cf-...`.
  - `CMLangConvertCharset` CLSID `d66d6f99-...`.
  - All marked `threading(both)`.
- **Dependencies:** IDL-generated registration/type artifacts; consumed by Wine build registration tooling (`#pragma makedep register`).
- **Integration role:** Declares class identities expected by COM clients.
- **Risks:**
  - Interface declarations here are uniform (`interface IMultiLanguage`) and do not reflect specialized runtime behavior for convert-charset object.
  - `CMLangString` is declared but not implemented in `mlang.c` class factory table, so activation may fail at runtime.
- **Study notes:** When tracing COM activation issues, compare this IDL against `object_creation[]` in `mlang.c` first.

