### `sources/gaming/wine/dlls/kernelbase/locale.c` (chunk `9ab7725bf3cb-00002-of-00002`)

**Purpose (in this chunk)**  
Implements locale-aware formatting paths for number/currency/date/time APIs in Wine’s `kernelbase`, including:
- Internal format engines: `get_currency_format`, `get_date_format`, `get_time_format`, `get_pattern_len`.
- Public Win32 entry points: `GetNumberFormatW/Ex`, `GetCurrencyFormatW/Ex`, `GetDateFormatA/W/Ex`, `GetTimeFormatA/W/Ex`.

**Important symbols / flags / behavior**
- `get_currency_format(...)`
  - Pulls defaults from locale (`LOCALE_SCURRENCY`, `LOCALE_SMONGROUPING`, `LOCALE_SMONDECIMALSEP`, etc.) unless `CURRENCYFMTW* format` is provided.
  - Validates flag usage: custom `format` disallows locale flags; returns `ERROR_INVALID_FLAGS` otherwise.
  - Handles negative and positive layout via `neg_order` / `pos_order` switch tables (many Win32-compatible patterns).
  - Uses `format_number(...)` result and string assembly (`prepend_str`, `wcscat`).
- `get_pattern_len(...)`
  - Token scanner for date/time format patterns.
  - Handles quoted literals (`'...'`, doubled quote escaping) and repeated token runs.
- `get_date_format(...)`
  - Chooses default format from flags: short/long/year-month/month-day.
  - Rejects incompatible flag combinations.
  - Normalizes `SYSTEMTIME` date via `SystemTimeToFileTime` + `FileTimeToSystemTime`.
  - Supports `y`, `M`, `d`, `g` tokens; includes genitive month-name logic (`LOCALE_RETURN_GENITIVE_NAMES`).
  - Notes unsupported feature: `DATE_USE_ALT_CALENDAR` only logs `FIXME`.
- `get_time_format(...)`
  - Default pattern from `LOCALE_STIMEFORMAT` when custom format absent.
  - Token handling: `H`, `h`, `m`, `s`, `t`, quoted literals.
  - Applies `TIME_FORCE24HOURFORMAT`, `TIME_NOMINUTESORSECONDS`, `TIME_NOSECONDS`, `TIME_NOTIMEMARKER`.
  - Uses `skip`/`last` logic to remove separators when minutes/seconds/marker are suppressed.
- Public API wrappers
  - Validate parameters (`len`, `buffer`, locale).
  - Resolve locale from LCID/name (`NlsValidateLocale`, `get_locale_by_name`).
  - A-variants convert through codepage (`get_lcid_codepage`, `MultiByteToWideChar`, `WideCharToMultiByte`).
  - Ex variants mostly forward to same internal engines.

**Dependencies (visible in chunk)**
- Locale/NLS internals: `NLS_LOCALE_DATA`, `get_locale_info`, `locale_return_string`, `grouping_to_string`, `format_number`.
- Win32/system APIs: `SystemTimeToFileTime`, `FileTimeToSystemTime`, `GetLocalTime`, charset conversion APIs.
- Error/reporting and CRT/wide-string functions: `SetLastError`, `swprintf`, `wcslen`, `lstrcpynW`, `wcscat`.

**Integration role**
This section is the compatibility layer mapping Win32 formatting contracts onto Wine locale data. Public exports are thin wrappers; core behavior resides in shared internal helpers, centralizing formatting semantics and error behavior.

**Risks / edge cases**
- Fixed internal buffers (`output[256]`, small separator/symbol arrays) plus repeated `wcscat`/prepend logic: likely safe by convention but sensitive to unexpectedly long locale strings/patterns.
- `DATE_USE_ALT_CALENDAR` not implemented (behavior gap vs Windows).
- Pattern parser is minimal and token-specific; unsupported/complex patterns may diverge subtly.
- A/W conversion depends on locale codepage and can introduce round-trip loss for unsupported characters.

**Study notes**
- Verify Win32 parity with tests for:
  - All `neg_order` / `pos_order` currency patterns.
  - Date genitive month behavior (`MMMM` with/without day token).
  - Time suppression flags and separator trimming.
  - `len==0` size-query behavior and `ERROR_INSUFFICIENT_BUFFER`.
  - Ex API constraints (`calendar` rejection in `GetDateFormatEx`).
