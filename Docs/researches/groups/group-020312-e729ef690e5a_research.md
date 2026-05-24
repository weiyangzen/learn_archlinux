## FILE: `sources/gaming/wine/nls/c_1258.nls`

### Purpose
Binary NLS codepage table for Windows code page **1258** (Vietnamese). It is data consumed by Wine’s Unicode/codepage conversion layer, not hand-maintained source code.

### Important symbols/configuration
- Filename convention `c_<cp>.nls` maps this file to CP1258.
- Header bytes begin with `0d 00 ea 04 ...` (little-endian structured table format), consistent with Wine/Windows NLS blobs.
- `nls/Makefile.in` explicitly ships this file in the NLS set.

### Dependencies
- Depends on Wine NLS loading and conversion infrastructure (server and NTDLL/NLS routines), not directly executable by itself.
- Related functional mappings:
  - `gdi32/text.c` maps `VIETNAMESE_CHARSET -> 1258`.
  - `msxml3` includes `windows-1258` encoding handlers.

### Integration role
- Part of the runtime codepage database used when APIs (e.g., `MultiByteToWideChar`/charset translation paths) need Vietnamese ACP/explicit CP1258 behavior.
- Fits into the same packaging path as other NLS assets under `.../wine/nls`.

### Risks
- Binary blob; opaque to normal review/diff.
- Corruption or mismatch can cause subtle mojibake/conversion bugs rather than obvious compile/runtime crashes.
- High regression risk if edited manually without generator/validation.

### Study notes
- Treat as generated/vendor data.
- Validate via behavior tests (round-trip conversion, glyph/charset tests) rather than textual inspection.
- If provenance is needed, compare against upstream Wine/Windows NLS generation sources, not ad-hoc edits.

---

## FILE: `sources/gaming/wine/nls/c_1361.nls`

### Purpose
Binary NLS codepage table for Windows code page **1361** (**Johab**, Korean). Provides multibyte encoding conversion data.

### Important symbols/configuration
- Filename `c_1361.nls` denotes CP1361.
- Header starts `0d 00 51 05 02 00 ...`; file is much larger than `c_1258.nls`, matching richer multibyte mapping content.
- Included in `nls/Makefile.in` alongside other DBCS codepages (`932/936/949/950`).

### Dependencies
- Used by Wine’s NLS conversion stack and APIs that depend on active/input codepage behavior.
- Strong code references:
  - `gdi32/text.c`: `JOHAB_CHARSET -> 1361`; DBCS handling switch includes 1361.
  - `msvcrt/mbcs.c`: explicit CP1361 trail-byte ranges `{0x31-0x7e, 0x81-0xfe}` for legality checks.
  - `msvcrt` tests exercise `_setmbcp(1361)` behavior.

### Integration role
- Provides core data for Johab byte classification and byte<->Unicode mapping in Windows-compatible text APIs.
- Critical for Korean legacy-app compatibility when CP1361 is requested (distinct from CP949 behavior).

### Risks
- Wrong table content can break DBCS parsing boundaries (lead/trail byte logic), causing string-walk, width, and conversion errors.
- Because CP1361 is less commonly used than UTF-8/CP949, regressions may evade casual testing.
- Manual edits are high risk due to binary layout/offset structure.

### Study notes
- Keep this file immutable unless regenerated from authoritative tooling.
- Prioritize targeted tests: `_setmbcp(1361)`, DBCS legality checks, and Unicode conversion round-trips.
- When debugging, correlate symptoms with CP-specific paths (`gdi32` DBCS branch and `msvcrt` cp-extra tables).
