## CHUNK: `sources/desktop/qtbase/src/corelib/text/qlocale_data_p.h` (bytes `524288-786432`)

### Purpose
This chunk is a large generated locale-data segment used by Qt’s internal locale layer. It stores multilingual strings and code mappings as compile-time tables, not logic.

### Important Symbols / Configuration Seen
- `byte_unit_data` (`char16_t[]`): localized byte/unit labels (`kB`, `MB`, `KiB`, etc.) and language-specific variants.
- `am_data`, `pm_data` (`char16_t[]`): localized AM/PM markers across many scripts/languages.
- `currency_symbol_data` (`char16_t[]`): currency symbols/abbreviations.
- `currency_display_name_data` (`char16_t[]`): long-form localized currency names.
- `currency_format_data` (`char16_t[]`): formatting templates (ordering, spacing, bidi markers, negative forms).
- `endonyms_data` (`char16_t[]`): localized language/country self-names.
- `language_name_list` (`char[]`): NUL-separated English language names.
- `language_name_index` (`quint16[]`): offsets into `language_name_list`.
- `languageCodeList` (`std::array<LanguageCodeEntry, 349>`): per-language 2-letter/3-letter code mappings.
- Start of `script_name_list` is visible at chunk end (truncated).

### Dependencies
- Qt integer/types (`quint16`) and likely Qt locale enums/types defined elsewhere in the same file or nearby.
- `std::array`.
- UTF-16 data (`char16_t`) plus plain `char` pools.
- Implicit dependency on strict index/table alignment across arrays.

### Integration Role
This data is the lookup backbone for locale APIs (formatting units/currencies, AM/PM text, language names/codes, endonyms). Runtime locale code likely indexes these tables by enum/ID and parses delimiter-separated sequences (`;`-separated UTF-16 payloads).

### Risks
- High coupling between offsets, enum ordering, and table size; any mismatch can cause wrong-localization lookups.
- Generated-data edits are brittle if done manually.
- UTF-16 + bidi/control characters make debugging and diff review error-prone.
- Large static tables increase binary/data footprint and cache pressure.
- Truncation-sensitive: this chunk starts/ends mid-structure, so correctness depends on neighboring segments.

### Study Notes
- Treat this as generated artifact; trace generation pipeline before changing content.
- Verify consumers of `language_name_index` and `LanguageCodeEntry` for bounds/consistency checks.
- If auditing regressions, focus on delimiter parsing, index math, and enum-to-row mapping first.
