## `sources/gaming/wine/dlls/msvcp71/msvcp71.spec` (chunk `ee8409a6ba8c-00004-of-00004`)

### Purpose
Late-section export map for Wine’s `msvcp71` shim, declaring C++ runtime/STL symbols (mostly iostream/string/locale/math support) with per-architecture ABI signatures. This chunk is focused on symbols from `r*` through `w*`/`x*` plus CRT helper functions.

### Important symbols/configuration
- Export declaration pattern:
  - `@ <cc> -arch=<arch> <decorated-symbol>(args) <internal-name>`
  - calling conventions vary by arch (`thiscall` i386, `cdecl` win64/arm).
- Heavy STL/iostream coverage:
  - `rdbuf`, `read/readsome`, `seekg/seekp`, `seekoff/seekpos`, `tellg/tellp`, `setstate`, `sync`, `underflow/uflow`, `xsgetn/xsputn`.
- `basic_string` API overload matrix:
  - `replace`, `reserve`, `resize`, `rfind`, `substr`, `swap`, `size`.
  - variants for `char` and wide char instantiations (`G` and `_W` template encodings both present).
- Locale/ctype/numpunct/collate surface:
  - `tolower/toupper/widen/scan_is/scan_not/table`, `thousands_sep`, `truename`, `transform`.
- Numeric/math traits exports:
  - `numeric_limits::*` (`round_error`, `signaling_NaN`) and `_Ctraits` trig/sqrt wrappers.
- Global externs and std globals:
  - e.g., `wcin/wcout/wcerr/wclog`, numeric trait flags (`traps`, `tinyness_before`, `round_style`).
- Stubbed/incomplete entries explicitly marked `stub` (e.g., `_Atexit`, `_Cosh`, some `thousands_sep` on `_Mpunct`).

### Dependencies
- Depends on Wine implementations behind internal names like `MSVCP_basic_string_*`, `basic_streambuf_*`, `ctype_*`, `codecvt_*`.
- Binds to CRT-style helper symbols (`_Stod`, `_Mbrtowc`, `_Wcrtomb`, `_Tolower`, etc.), mixing std:: and low-level locale/mb/wc conversions.
- Requires strict ABI compatibility with MSVC 7.1 name mangling and type widths across `i386`, `win64`, `arm`.

### Integration role
- Acts as the ABI contract layer between Windows binaries expecting `msvcp71.dll` exports and Wine’s internal implementations.
- This tail chunk completes large portions of stream buffer behavior, locale facets, and wchar/mb conversion paths that many C++ apps indirectly rely on.

### Risks
- High ABI fragility:
  - wrong convention/signature/return-width (`-ret64`) can cause crashes or silent corruption.
- Dual wchar template encodings (`G` vs `_W`) increase chance of partial coverage mismatch.
- `stub` exports may satisfy loader resolution but fail behaviorally at runtime.
- Locale/encoding paths are especially regression-prone across different host libc behaviors.

### Study notes
- Treat this file as generated-like ABI inventory; grouping by internal alias prefix (`basic_string_`, `basic_streambuf_`, `ctype_`) is the fastest way to audit implementation completeness.
- For validation, prioritize:
  1. non-stubbed status of commonly hit stream/string methods,
  2. cross-arch signature parity,
  3. wide-char + locale conversion correctness (`mbrtowc/wcrtomb`, `numpunct`, `ctype`).
