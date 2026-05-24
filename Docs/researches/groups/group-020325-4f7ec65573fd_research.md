### `sources/gaming/wine/nls/c_866.nls`
- **Purpose**: Binary Wine NLS codepage table for codepage **866** (header word `ptr[1]=866`), used for byte<->Unicode conversion data.
- **Important symbols/configuration (on-disk structure)**:
  - `hdr_size=13` words (`ptr[0]`), matching Wine parser expectations in `init_nls_info`.
  - `unidef=63 ('?')` and `trans_unidef=63` (`ptr[4]`, `ptr[6]`): fallback/undefined mapping markers.
  - `cp2uni` table exists (256 entries after header path used by Wine tools).
  - Glyph table flag is non-zero (`256` at expected post-`cp2uni` location), then no DBCS offset table (`0` at expected DBCS flag location), so this behaves as **single-byte codepage** data.
- **Dependencies**:
  - Parsed by Wine NLS readers in [`tools/wrc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wrc/utils.c:234) and [`tools/wmc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wmc/utils.c:339) via `get_nls_info()` + `init_nls_info()`.
  - Included in build/package source list via [`nls/Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/nls/Makefile.in:62).
- **Integration role**: Supplies conversion tables when non-Windows Wine tooling resolves `c_%03u.nls` for requested codepages.
- **Risks**:
  - Corrupt header/offsets can silently mis-map characters or trigger invalid-codepage behavior.
  - Editing as text is unsafe; this is strict binary layout consumed by pointer arithmetic.
- **Study notes**:
  - Standard CP number suggests OEM Cyrillic usage; verify behavior through `wrc/wmc` string conversion tests if needed.

### `sources/gaming/wine/nls/c_869.nls`
- **Purpose**: Binary Wine NLS codepage table for codepage **869** (`ptr[1]=869`).
- **Important symbols/configuration**:
  - Same structural profile as `c_866.nls`: `hdr_size=13`, `unidef/trans_unidef=63`.
  - `cp2uni` present, glyph table flag present (`256`), DBCS offsets absent (`0`) -> **single-byte** mapping table.
- **Dependencies**:
  - Loaded through the same `get_nls_info()`/`init_nls_info()` paths in [`tools/wrc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wrc/utils.c:250) and [`tools/wmc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wmc/utils.c:374).
  - Declared in [`nls/Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/nls/Makefile.in:63).
- **Integration role**: Enables codepage-869 decoding/validation for Wine toolchain conversions on non-Windows hosts.
- **Risks**:
  - Wrong table bytes can produce invalid resource/compiler output for legacy-encoded inputs.
  - Shared binary format means parser assumptions (`ptr += hdr_size`, fixed 256 tables) are coupling points.
- **Study notes**:
  - CP number commonly maps to Greek OEM family; confirm only if locale-specific behavior matters.

### `sources/gaming/wine/nls/c_874.nls`
- **Purpose**: Binary Wine NLS codepage table for codepage **874** (`ptr[1]=874`).
- **Important symbols/configuration**:
  - Same header/format pattern: `hdr_size=13`, fallback markers at `63`, 256-entry mapping path.
  - Glyph table present, DBCS section absent -> **single-byte** codepage file.
- **Dependencies**:
  - Consumed by the same NLS utility loaders in [`tools/wrc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wrc/utils.c:240) and [`tools/wmc/utils.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/tools/wmc/utils.c:345).
  - Packaged via [`nls/Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/nls/Makefile.in:64).
- **Integration role**: Provides codepage-874 conversion data for Wine’s codepage-aware tooling.
- **Risks**:
  - Binary tampering can break character round-tripping and trigger “invalid character for codepage” paths in converters.
  - Hard to diff/review manually; requires tooling-aware validation.
- **Study notes**:
  - CP number generally corresponds to Thai encodings; validate with targeted conversion fixtures when investigating Southeast-Asian text issues.

**Cross-file context note**: In this repo slice, explicit runtime open logic was directly observed for `l_intl.nls` in [`server/unicode.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/server/unicode.c:345); `c_*.nls` loading was clearly observed in Wine tool-side loaders (`wrc`/`wmc`) rather than in that server path.
