## CHUNK Notes: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk `d4ab68122edb-00004-of-00004`)

### Purpose
This tail chunk is the export table segment for MSVCP70 compatibility, focused on symbols from roughly `seek*` through wide-char conversion APIs (`wctype`, `wctrans`). It maps mangled C++ stdlib names to Wine-side implementation entrypoints, per architecture and calling convention.

### Important symbols / configuration patterns
- Export directives encode ABI surface:
  - `@ cdecl`, `@ thiscall`, `-arch=arm/i386/win64`, `-ret64`, `-norelay`
  - `@ stub` (declared but unimplemented)
  - `@ extern` (exported data symbol)
- Heavy template-family coverage across char types:
  - `D` (char), `G` (short/wchar-like in old ABI), `_W` (wchar_t)
- Major functional clusters:
  - Stream positioning and buffering: `seekg/seekp/seekoff/seekpos/tellg/tellp`, `setbuf`, `setg/setp`, `sync`, `underflow/uflow`, `xsgetn/xsputn`
  - Stringstream/string APIs: `str(...)` getters/setters across `istringstream/ostringstream/stringbuf/stringstream`, `size`, `substr`, `swap`
  - I/O state/manipulators: `setf/unsetf/setstate`, `setprecision`, `setw`, `ws`, `sync_with_stdio`, `xalloc`, `width`
  - Locale/ctype/numpunct/collate: `tolower/toupper/widen`, `thousands_sep`, `truename`, `transform`
  - Math traits and numeric limits: `_Ctraits::{sin,sqrt,tan}`, `numeric_limits::signaling_NaN`
  - C runtime/wide-char conversion exports: `_Mbrtowc`, `_Wcrtomb`, `_Getwctype`, `mbrtowc`, `mbsrtowcs`, `wcsrtombs`, `wctype`, `wctrans`, etc.
- Notable aliases:
  - `_LDscale -> _Dscale`, `_LDtest -> _Dtest`, `_Stold -> _Stod`

### Dependencies and integration role
- Depends on corresponding implementation bodies elsewhere in Wine’s `msvcp70` sources; `.spec` is the ABI contract layer.
- Integrates with Windows binaries expecting MSVCP70-mangled names and exact calling conventions, including arch-specific ABI differences.
- Exports both function and data symbols (`wcerr/wcin/wcout`, numeric constants like `_Inf`, `_Nan`, etc.) to mirror runtime layout.

### Risks / compatibility concerns
- Many `@ stub` entries (notably complex trig/hyperbolic overloads, some locale facets) can cause runtime behavior gaps in apps that hit them.
- ABI fragility: wrong calling convention, return width (`-ret64`), or decorated-name mismatch can break binary compatibility silently.
- Duplicate-looking wchar families (`G` and `_W`) indicate legacy ABI bridging; inconsistent implementation coverage could produce subtle divergence.
- Mixed real+stub patterns for similar names (e.g., `showmanyc` variants) increase risk of arch/signature-specific regressions.

### Study notes
- Treat this chunk as “ABI inventory,” not behavior logic.
- For follow-up validation, correlate each non-`extern`/non-`stub` export alias (e.g., `basic_streambuf_char_xsputn`) to its implementation function and test coverage.
- Prioritize auditing:
  1. `@ stub` symbols used by real software paths.
  2. Arch-specific signatures that differ materially (`i386 thiscall` vs `win64 cdecl`/MS x64 ABI).
  3. Data exports required during CRT/iostream initialization.
