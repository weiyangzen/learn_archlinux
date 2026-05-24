# Research: sources/gaming/wine/nls/l_intl.nls

Source group: `group-020329-c2efbfd1c7a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/nls/c_950.nls`

- **Purpose**: Binary NLS codepage table for Windows codepage `950` (by naming convention), used for multibyte↔Unicode conversion, including DBCS behavior.
- **Important symbols/configuration**:
  - File is opaque binary (`196,642` bytes) with a codepage-table style header (`0d 00 b6 03 02 00 ...`) and early ASCII passthrough mappings (`0x20..0x7e -> U+0020..U+007E`).
  - Contains `?` fallback/default-character patterns and large non-ASCII mapping regions, consistent with DBCS codepage data.
  - Loaded via NLS section id `11` in [`kernelbase/locale.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/kernelbase/locale.c:2269) and parsed by [`RtlInitCodePageTable`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ntdll/locale.c:323).
- **Dependencies**:
  - Installed/shipped through [`loader/wine.inf.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/loader/wine.inf.in:1306).
  - Consumed by NTDLL/KERNELBASE conversion paths (`MultiByteToWideChar`, `WideCharToMultiByte`, `Rtl*CP*` APIs) using `CPTABLEINFO` layout.
- **Integration role**: Runtime codepage backend when ACP/OEM/thread codepage resolves to 950; feeds `DBCSOffsets`, `MultiByteTable`, and reverse tables used by conversion and case-insensitive operations.
- **Risks**:
  - Corruption or wrong table pairing can silently mis-convert text, break lead-byte handling, or cause fallback `'?'` data loss.
  - DBCS edge cases (trail-byte validation, reverse mapping collisions) can produce subtle app/runtime bugs.
- **Study notes**:
  - Best reverse-engineering path is from `RtlInitCodePageTable` consumers (not raw bytes first): follow how `CPTABLEINFO` fields are used in [`ntdll/locale.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ntdll/locale.c:386).
  - Compare against another `c_*.nls` (e.g., SBCS page) to isolate DBCS-only structures.

## FILE: `sources/gaming/wine/nls/l_intl.nls`

- **Purpose**: Binary linguistic case-mapping table used for Unicode upper/lower casing and related locale-aware transforms.
- **Important symbols/configuration**:
  - Compact binary (`5,564` bytes), header starts `01 00 99 05 ...`; appears to be table/offset driven.
  - Format is explicitly referenced in Wine as “casemap table, in `l_intl.nls` format” in [`kernelbase/locale.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/kernelbase/locale.c:416).
  - NTDLL expects split upper/lower tables from this blob (`UpperCaseTable = casetable + 2`, `LowerCaseTable = casetable + casetable[1] + 2`) in [`ntdll/locale.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ntdll/locale.c:339).
- **Dependencies**:
  - Installed via [`loader/wine.inf.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/loader/wine.inf.in:1307).
  - Loaded from NLS section id `10` during locale init in [`ntdll/locale.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/ntdll/locale.c:166).
- **Integration role**: Core casemap source for `RtlCompareUnicodeStrings`, `RtlUpperChar`, `RtlDowncaseUnicodeChar`, hashing, and many case-insensitive paths in NTDLL/KERNELBASE.
- **Risks**:
  - Bad casemap data causes widespread case-insensitive compare/hash inconsistencies across system APIs.
  - Locale/security side effects: incorrect folding can alter normalization/equality behavior in file/path/resource matching flows.
- **Study notes**:
  - Treat this as a structural table format, not a codepage map; analysis should focus on `casemap()` consumers and table indexing semantics.
  - Validate behavior by differential tests around non-ASCII case pairs (Greek/Cyrillic/compatibility mappings) through `Rtl*` and `LCMapString*` paths.

