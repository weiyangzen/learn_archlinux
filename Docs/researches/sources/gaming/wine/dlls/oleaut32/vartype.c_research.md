# Research: sources/gaming/wine/dlls/oleaut32/vartype.c

Source group: `group-019303-930483969db3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleaut32/vartype.c`

### Purpose
Implements Wine’s low-level `oleaut32` VARIANT coercion layer: conversions between scalar COM/OLE types (`I1/UI1/I2/UI2/I4/UI4/I8/UI8/R4/R8/CY/DECIMAL/BOOL/BSTR/DATE/DISPATCH`) plus arithmetic/compare helpers for `CY`, `DECIMAL`, and `BSTR`, with behavior tuned to match native Windows edge cases.

### Important symbols and configuration
- `CY_MULTIPLIER` (`10000`) and related constants define fixed-point currency precision.
- `VARIANT_DutchRound` macro centralizes banker-style rounding (“round half to even”) used in many float-to-int conversions.
- Conversion helper macros generate many `_VarXFromY` functions:
  - `SIMPLE`, `NEGTST`, `POSTST`, `BOTHTST` (cast + overflow/negative guards).
- Dispatch/string helpers:
  - `VARIANT_NumberFromBstr` uses `VarParseNumFromStr` + `VarNumFromParseNum`.
  - `VARIANT_FromDisp` fetches `DISPID_VALUE` and re-coerces via `VariantChangeTypeEx`.
- Locale/resource helpers:
  - `VARIANT_GetLocalisedText`, `VarBoolFromStr`, `VarBstrFromBool`.
- Decimal internal engine:
  - `VARIANT_DI` (96-bit integer + scale + sign), with big-int style helpers for add/sub/mul/div/normalize/format.
- Arch-specific path:
  - `VarCyFromR8` has x87 inline-asm branch for x86/x86_64 (non-`arm64ec`) to emulate Win32 FP behavior exactly; fallback path may differ slightly on boundary values.

### Dependencies
- Windows/Wine APIs and headers: `variant.h`, `winbase.h`, `winuser.h`, `winnt.h`, `locale.h`, `resource.h`.
- COM/OLE functions: `VariantInit`, `VariantClear`, `VariantChangeTypeEx`, `IDispatch_Invoke`, `VarParseNumFromStr`, `VarNumFromParseNum`.
- NLS/formatting: `GetLocaleInfoW`, `GetNumberFormatW`, `GetCurrencyFormatW`, `GetTimeFormatW`, `CompareStringW`.
- Date conversion: `VariantTimeToSystemTime`, `SystemTimeToVariantTime`.
- Runtime/math: `pow`, `floor`, `ceil`, `fmod`, locale-specific `_create_locale`/`_swprintf_l`.
- External `hProxyDll` for localized resource-string lookup.

### Integration role
This is a core coercion backend used by higher-level Automation APIs (`VariantChangeTypeEx` pathways and exposed `Var*From*` entrypoints). It defines observable cross-type semantics, locale parsing/formatting behavior, rounding, overflow signaling, and compatibility quirks that many Windows apps depend on.

### Risks and edge cases
- Intentional native-compat quirks:
  - `VarI8FromCy` mimics a Win32 negative-rounding bug.
  - `VarUI8FromDec` intentionally differs from native by rejecting signed scale-0 absolute-value behavior.
- Precision/portability sensitivity:
  - Mixed integer/FP implementations (`CY` math via `double` in add/mul/sub paths).
  - x87-specific branch vs generic rounding can diverge on edges.
- Complex `DECIMAL` math:
  - Multiple lossy scale-adjust paths with warnings; underflow/overflow behaviors are nuanced.
- Locale/date parsing complexity:
  - `VarDateFromStr` supports many token permutations; ambiguous dates depend on locale `iDate` and fallback heuristics (2-digit year cutoff hardcoded comment notes).
- Large file with many generated wrappers increases maintenance/test burden and risk of inconsistent edge behavior across seemingly similar conversions.

### Study notes
- Start from shared primitives: `VARIANT_DutchRound`, `VARIANT_NumberFromBstr`, `VARIANT_FromDisp`.
- Then review by domain:
  - Integer/float conversion families (`VarI*`, `VarUI*`, `VarR*`).
  - `CY` conversion/arithmetic and rounding semantics.
  - `DECIMAL` internal algorithms (`VARIANT_DI_*`) for true complexity.
  - `BSTR` formatting/localization and `DATE` parse/format pipelines.
- For validation, focus tests on:
  - Half-way rounding (`±0.5`), min/max boundaries, negative-zero formatting, locale-specific boolean/date strings, and cross-arch `VarCyFromR8` parity.

