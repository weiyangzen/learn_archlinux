# Research: sources/gaming/wine/dlls/oleaut32/variant.c

Source group: `group-019302-90090826eac8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleaut32/variant.c`

- **Purpose**: Core Wine `oleaut32` implementation for COM `VARIANT` behavior: type coercion, copy/clear lifecycle, date/time conversions, localized numeric parsing, and VB/VBA-style arithmetic/logical operators.
- **Important symbols/configuration**:
  - Core coercion path: `VARIANT_Coerce`, `VARIANT_CoerceArray`, `VariantChangeTypeEx`, `VariantCopyInd`.
  - Lifetime/memory safety: `VariantInit`, `VariantClear`, `VARIANT_ClearInd`, `VariantCopy`, `VARIANT_CopyIRecordInfo`.
  - Dispatch default-value resolution: `VARIANT_FetchDispatchValue` (`DISPID_VALUE` via `IDispatch_Invoke`).
  - Date conversion internals: Julian helpers (`VARIANT_JulianFromDate`, `VARIANT_DMYFromJulian`, etc.), DOS/SystemTime bridges, `VarDateFromUdateEx` / `VarUdateFromDate`.
  - Numeric text pipeline: `VARIANT_GetLocalisedNumberChars`, `VarParseNumFromStr`, `VarNumFromParseNum`.
  - Operator surface: `VarAdd`, `VarSub`, `VarMul`, `VarDiv`, `VarIdiv`, `VarMod`, `VarPow`, `VarAnd/Or/Xor/Imp/Eqv`, `VarAbs/Fix/Int/Neg/Not/Round`, `VarCmp`, `VarCat`.
- **Dependencies**:
  - COM/OLE: `IDispatch`, `IUnknown`, `IRecordInfo`, `BSTR`, `SAFEARRAY`, `VARIANT`.
  - Conversion helpers across oleaut (`VarI4From*`, `VarBstrFrom*`, `VarCy*`, `VarDec*`, etc.).
  - NLS/locale APIs (`GetLocaleInfoW`) and locale flags (`LOCALE_NOUSEROVERRIDE`, `VARIANT_*` mappings).
  - CRT math/string (`pow`, `floor`, `ceil`, `memcpy`, `memset`).
- **Integration role**:
  - Acts as the compatibility layer matching Windows/OLE Automation semantics used by scripting engines, COM automation clients, and app code expecting VB-like coercion and tri-valued logic (`NULL`/`EMPTY` behavior).
  - Central “behavior contract” for type rules and HRESULT outcomes (`DISP_E_*`), so many higher-level components depend on exact edge-case behavior.
- **Risks / fragile areas**:
  - Very large, branch-heavy compatibility code with many special cases; regressions are easy when touching coercion/operator tables.
  - Intentional Windows quirks are encoded inline (including historically inconsistent behavior), reducing readability.
  - Some explicit gaps (`FIXME`): e.g., partial overflow handling for `R8`, limited locale/date flag coverage, no non-Arabic numeral parsing.
  - Complex ownership rules for byref/object/record/safearray paths can leak or over-release if modified incorrectly.
  - Mixed null/empty/boolean/string truthiness logic across operators is subtle and non-uniform by design.
- **Study notes**:
  - Start with call flow: `VariantChangeTypeEx` → `VariantCopyInd` → `VARIANT_Coerce`/`VARIANT_CoerceArray`.
  - Then map behavior clusters: lifecycle (`Clear/Copy`), parsing (`VarParseNumFromStr` + `VarNumFromParseNum`), operators.
  - For safe changes, build targeted tests around HRESULT + output `VARTYPE` + value (not value-only).

## `sources/gaming/wine/dlls/oleaut32/variant.h`

- **Purpose**: Internal support header for variant implementation, defining type/flag helpers, numeric bounds, and local helper declarations used by `variant.c`.
- **Important symbols/configuration**:
  - Type helpers: `V_TYPE(v)`, `VT_EXTRA_TYPE`, `V_EXTRA_TYPE(v)`.
  - Internal `VTBIT_*` masks for fast type-set checks in operator/comparison code.
  - Numeric/date limits: `I1/I2/I4/I8/UI*` min/max, `DATE_MIN/MAX`, `R4/R8` bounds.
  - Decimal/sign constants: `DECIMAL_POS`, `DEC_MAX_SCALE`.
  - Internal conversion flags: `VAR_BOOLONOFF`, `VAR_BOOLYESNO`, `VAR_NEGATIVE`.
  - Prototypes: `get_type_size`, `VARIANT_ClearInd`, `get_date_format`.
- **Dependencies**:
  - Pulls in `windef.h`, `winerror.h`, `objbase.h`, `oleauto.h`, and `math.h`.
- **Integration role**:
  - Serves as the common macro/constants contract for `variant.c` logic; many switch/table decisions rely on these exact defines.
- **Risks / notes**:
  - `VTBIT_BOOL` is defined as `(1 << VT_BSTR)`, same as `VTBIT_BSTR`; this looks suspicious and should be treated carefully when auditing bitmask logic.
  - Bitmask scheme assumes `VARTYPE` values are suitable for `1 << vt` usage in the covered range; extending types needs care.
- **Study notes**:
  - Read this header first before analyzing `variant.c`; most coercion/comparison control flow depends on these macros and bounds.

