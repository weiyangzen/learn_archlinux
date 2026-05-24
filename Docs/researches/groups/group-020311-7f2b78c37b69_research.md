## `sources/gaming/wine/nls/c_1255.nls` (Windows-1255 / Hebrew)

- **Purpose**: Binary NLS table for code page 1255, used for multibyte↔Unicode conversion and locale character behavior for Hebrew text.
- **Important symbols/configuration**:  
  - No source-level symbols (binary asset).  
  - Filename encodes the effective config: `1255`.  
  - Visible ASCII passthrough region (`0x20-0x7E`) and many non-ASCII lookup regions.  
  - Repeated fallback-like `?` output suggests unmapped/placeholder display in this textual dump, not necessarily literal table values.
- **Dependencies**: Loaded by Wine’s NLS/locale conversion path (e.g., APIs like `MultiByteToWideChar`/`WideCharToMultiByte` and related runtime locale routines).
- **Integration role**: Provides deterministic legacy encoding behavior needed by Windows apps expecting CP1255 semantics (round-trip conversion, casing/classification support as defined by the table format).
- **Risks**:  
  - Table corruption causes mojibake or lossy conversion.  
  - Asymmetric forward/reverse mappings can break round-trips and filename/text comparisons.  
  - Hebrew punctuation/diacritics and mixed-direction text are common edge cases.
- **Study notes**: Validate with known CP1255 test vectors (Hebrew letters, niqqud, punctuation, Euro sign where applicable) and round-trip checks across Wine conversion APIs.

## `sources/gaming/wine/nls/c_1256.nls` (Windows-1256 / Arabic)

- **Purpose**: Binary NLS table for code page 1256, covering Arabic-script legacy encoding conversion behavior.
- **Important symbols/configuration**:  
  - Binary-only; key identifier is filename `c_1256.nls`.  
  - Contains ASCII region plus dense extended-byte mappings likely for Arabic letters and related script extensions.  
  - Dump shows many non-printable/unknown-rendered bytes, expected for binary mapping tables.
- **Dependencies**: Same Wine NLS loader and conversion stack; consumed by Windows compatibility APIs that request CP1256.
- **Integration role**: Ensures Arabic/Persian-oriented legacy text in Windows applications converts compatibly with native Windows behavior.
- **Risks**:  
  - Lossy or incorrect mappings for Arabic letters, digits variants, or script extensions can break UI/data fidelity.  
  - Directionality-sensitive text pipelines may expose subtle regressions even if byte mapping is mostly correct.  
  - Non-round-trip mappings can affect persistence, search, and protocol parsing.
- **Study notes**: Prioritize test cases with Arabic letters, punctuation, Arabic-Indic digits, and mixed Latin/Arabic strings; verify both conversion directions and fallback behavior.

## `sources/gaming/wine/nls/c_1257.nls` (Windows-1257 / Baltic)

- **Purpose**: Binary NLS table for code page 1257 (Baltic Latin), supporting legacy Baltic character conversion.
- **Important symbols/configuration**:  
  - No textual symbols; configuration is implied by file identity `1257`.  
  - ASCII block is visible; extended ranges likely encode Baltic diacritics and case relationships.  
  - Patterned byte regions suggest lookup/case tables typical of NLS assets.
- **Dependencies**: Wine locale/charset conversion internals and Windows API compatibility layers that operate with CP1257.
- **Integration role**: Preserves expected behavior for Baltic-language applications/data using legacy single-byte code pages.
- **Risks**:  
  - Wrong uppercase/lowercase or accent mappings impact sorting, comparisons, and display correctness.  
  - Data interchange issues if reverse map differs from forward map.  
  - Silent fallback substitutions can hide corruption until later processing.
- **Study notes**: Build regression vectors for Lithuanian/Latvian/Estonian extended letters, casing transforms, and byte-for-byte round-trip conversion checks.
