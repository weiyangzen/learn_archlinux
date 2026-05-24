# Research: sources/gaming/wine/dlls/oleaut32/varformat.c

Source group: `group-019301-707c44756c5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleaut32/varformat.c`

- **Purpose**
  - Implements OLEAUT32 variant formatting in Wine: tokenization (`VarTokenizeFormatString`), token execution (`VarFormatFromTokens`), and convenience APIs (`VarFormat*`, month/weekday name helpers).
  - Emulates VB/Windows formatting semantics for number/date/string formats, including named formats and user-defined token syntax.

- **Important symbols / configuration**
  - `LCID_US`: forces US-style internal numeric conversion/parsing (`.`, sign, `,`) for predictable token logic.
  - Format headers:
    - `FMT_SHORT_HEADER`, `FMT_HEADER` (section offsets for positive/negative/zero/null).
    - `FMT_STRING_HEADER`, `FMT_NUMBER_HEADER`, `FMT_DATE_HEADER`.
  - Token/flag system:
    - Generic tokens (`FMT_GEN_*`), date tokens (`FMT_DATE_*`), number tokens (`FMT_NUM_*`), string tokens (`FMT_STR_*`).
    - Flags like `FMT_FLAG_PERCENT`, `FMT_FLAG_EXPONENT`, `FMT_FLAG_THOUSANDS`, `FMT_FLAG_BOOL`, `FMT_FLAG_GT/LT/RTL`.
  - Named-format tables:
    - Pre-tokenized byte blobs (`fmtCurrency`, `fmtShortDate`, etc.).
    - Lookup via `VARIANT_GetNamedFormat()` + `bsearch()` over sorted `VARIANT_NamedFormats`.
  - Core formatters:
    - `VARIANT_FormatNumber`, `VARIANT_FormatDate`, `VARIANT_FormatString`.

- **Dependencies**
  - Wine/COM variant stack: `VariantChangeTypeEx`, `VarParseNumFromStr`, `VarBstrFromBool`, `VarBstrFromDate`, `VarUdateFromDate`, `VarCyFromStr`, `VarDateFromR8`.
  - Win32 NLS APIs: `GetLocaleInfoW`, `GetNumberFormatW`, `GetCurrencyFormatW`.
  - BSTR memory APIs: `SysAllocString`, `SysAllocStringLen`, `SysFreeString`.
  - Internal helper `get_date_format()` (not defined here) for locale-driven date pattern expansion.

- **Integration role**
  - Acts as Wine’s compatibility layer for VB-style/OLE Automation formatting behavior used by COM clients and scripting/runtime code expecting Windows `oleaut32` behavior.
  - `VarFormat()` is the high-level path: tokenize format string, then format variant using locale defaults.
  - Specialized APIs (`VarFormatNumber`, `VarFormatCurrency`, `VarFormatPercent`, `VarFormatDateTime`) bypass/augment token route using NLS where practical.

- **Risks / correctness gaps**
  - Multiple `FIXME`s indicate known behavior mismatches:
    - `%%` divide-by-1000 not implemented.
    - `Medium Date` treated as `Long Date`.
    - Week-of-year ignores `nFirstDay`/`nFirstWeek`.
    - Hijri handling mostly ignored in date output.
    - `!` (RTL string copy) tokenized but not meaningfully applied.
  - Suspicious parsing bug:
    - `'c'` date token path advances pointer by `ARRAY_SIZE(szAMSlashPM)` (5) instead of 1, potentially skipping input.
  - Possible percent-format bug:
    - `VarFormatPercent` checks `(*pbstrOut)[dwLen] == ')'` (NUL position), so bracket detection likely fails.
  - Fixed-size local buffers (`WCHAR buff[256]`) in formatters risk truncation/overflow-adjacent behavior for long outputs.
  - Token stream uses byte-sized offsets/size (`<=255`), limiting complex format strings and increasing edge-case fragility.

- **Study notes**
  - Best places to validate behavior: `VarTokenizeFormatString` state machine (`FMT_STATE_*`) and token consumers in `VARIANT_Format*`.
  - Add/inspect tests for:
    - `'c'` in mixed date formats.
    - `VarFormatPercent` negative parenthesized outputs.
    - `%%`, week numbering, medium date, Hijri flags.
    - Long format strings near 255-byte token buffer limits.


