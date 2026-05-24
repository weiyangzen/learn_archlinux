## FILE: `sources/gaming/wine/nls/c_875.nls`

### Purpose
Binary NLS codepage table for **CP875** (EBCDIC Greek), used by Wine’s runtime locale/codepage conversion paths (`MultiByteToWideChar`, `WideCharToMultiByte`, `IsDBCSLeadByteEx` through `CPTABLEINFO` initialization).

### Important symbols / configuration (decoded from file format)
- Header format matches `dlls/ntdll/locale_private.h` (`NLS codepage file format`).
- Parsed header values:
  - `CodePage = 875`
  - `MaximumCharacterSize = 1` (SBCS)
  - `DefaultChar = 0x006F`
  - `UniDefaultChar = 0x003F`
  - `TransDefaultChar = 0x003F`
  - `TransUniDefaultChar = 0x006F`
  - `LeadByte[12] = all 0x00`
- Table layout indicators:
  - `cp2uni` table present (256 entries).
  - `glyph table size = 0`.
  - `DBCS ranges = 0`.
  - `uni2cp` table kind word is `0` (byte-form uni2cp table per format comment).

### Dependencies
- Parsed by `RtlInitCodePageTable`/`init_codepage_table` logic (see `dlls/ntdll/locale_private.h`).
- Loaded via NLS section APIs (`NtGetNlsSectionPtr(..., NLS_SECTION_CODEPAGE=11, codepage, ...)`) in `dlls/kernelbase/locale.c`.
- Shipped/installed through:
  - `nls/Makefile.in` source list.
  - `loader/wine.inf.in` file deployment list.
  - `dlls/kernelbase/kernelbase.rgs` codepage→filename registration (`875 -> c_875.nls`).

### Integration role
- Supplies OEM/legacy codepage conversions for apps that request CP875 directly or indirectly through locale/config APIs.
- Because it is SBCS with no lead-byte ranges, it follows the simple single-byte conversion path.

### Risks
- Binary data is opaque and easy to corrupt accidentally; even one word offset error can break table parsing.
- `DefaultChar/Trans*` fallback choices affect lossy conversion behavior and app-visible output.
- Low-coverage codepage in modern workloads; regressions may go unnoticed without targeted tests.

### Study notes
- Offset/field consistency is strong evidence this file is valid Wine NLS format, not arbitrary data.
- Presence of EBCDIC-like byte reorder patterns in `cp2uni` region matches expected non-ASCII mapping behavior for CP875.


## FILE: `sources/gaming/wine/nls/c_932.nls`

### Purpose
Binary NLS codepage table for **CP932 (Shift-JIS / Windows-31J)**, used by Wine for Japanese multibyte conversions and DBCS lead-byte handling.

### Important symbols / configuration (decoded from file format)
- Header matches `dlls/ntdll/locale_private.h` codepage NLS layout.
- Parsed header values:
  - `CodePage = 932`
  - `MaximumCharacterSize = 2` (DBCS)
  - `DefaultChar = 0x003F`
  - `UniDefaultChar = 0x30FB` (Katakana middle dot)
  - `TransDefaultChar = 0x003F`
  - `TransUniDefaultChar = 0x8145`
  - `LeadByte ranges = 0x81–0x9F, 0xE0–0xFC`
- Table layout indicators:
  - `glyph table size = 0`.
  - `DBCS ranges = 2`.
  - DBCS offset table has non-zero lead-byte pages (e.g., `0x81=>0x100`, `0x82=>0x200`, ...).
  - `uni2cp` table kind word is `4` (word-form uni2cp table per format comment), appropriate for dense DBCS mapping.

### Dependencies
- Same loader/parser chain as above (`NtGetNlsSectionPtr` + `RtlInitCodePageTable`).
- Explicitly mapped from charset aliases in Unix environment bridge (`SHIFTJIS`/`SJIS` -> codepage 932 in `dlls/ntdll/unix/env.c`).
- Registered and deployed in same build/install manifests:
  - `nls/Makefile.in`
  - `loader/wine.inf.in`
  - `kernelbase.rgs` (`932 -> c_932.nls`)

### Integration role
- Core DBCS table for Japanese text interoperability:
  - Win32 ANSI APIs under Japanese ACP/thread codepage.
  - Console/UI message paths with DBCS logic.
  - Conversion-sensitive tests (many kernel32/user32 tests branch on DBCS codepages).

### Risks
- Highest regression impact among listed tables: CP932 is widely exercised by Japanese apps/games.
- Lead-byte ranges and DBCS offset pages must stay consistent; mismatch causes broken character boundaries and mojibake.
- Fallback semantics (`0x30FB`, `0x8145`) influence replacement behavior and can subtly change round-trip outcomes.

### Study notes
- File size is much larger than CP875, consistent with DBCS + wide reverse mapping payload.
- Structured patterns (`0x81..` lead pages, large contiguous mapping blocks) strongly indicate complete CP932 mapping rather than sparse custom data.
