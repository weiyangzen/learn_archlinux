## `sources/gaming/wine/dlls/msvcp60/msvcp60.spec` (CHUNK `00003/00003`, bytes `524288-670939`)

### Purpose
This chunk defines the tail of the `msvcp60` export table for Wine, mostly covering `std::` iostream/string/locale facets, numeric traits, and CRT-style wide/multibyte conversion helpers, with per-architecture ABI mappings.

### Important symbols and configuration
- Heavy use of architecture/calling-convention selectors:
  - `-arch=arm` + `cdecl`
  - `-arch=i386` + `thiscall`
  - `-arch=win64` + `cdecl`-style decorated C++ ABI
- Export categories in this range:
  - Stream/streambuf APIs: `open`, `overflow`, `pbackfail`, `pubseekoff`, `seekg/seekp/seekoff/seekpos`, `sync`, `sgetc/sputc/sgetn/sputn/xsgetn/xsputn`, `underflow/uflow`, `tellg/tellp`.
  - String APIs: `replace`, `resize`, `reserve`, `rfind`, `substr`, `swap`, reverse iterators (`rbegin/rend`), `size`.
  - Locale/facet APIs: `ctype::{tolower,toupper,widen,narrow,scan_is,scan_not}`, `numpunct::thousands_sep/truename`, `collate::transform`.
  - I/O state/manipulators: `ios_base::{setf,unsetf,width,precision,pword,xalloc,register_callback,sync_with_stdio}`, plus `setbase/setw/setprecision/setiosflags/resetiosflags`.
  - Numeric limits exports: `quiet_NaN`, `signaling_NaN`, `round_error` for many primitive types.
  - CRT helper exports: `_Dscale/_Dtest/_Exp`, `_Mbrtowc`, `_Wcrtomb`, `_Stod/_Stof/_Stold`, `_Tolower/_Toupper`, `mbrtowc/wcrtomb/wcsrtombs/wctype/...`.
- Notable linkage forms:
  - `stub` placeholders (many complex math, monetary, and locale members).
  - `extern` data symbols (`wcin/wcout/wcerr/wclog`, `_Inf`, `_Nan`, etc.).
  - Forwarders/aliases to other libs/functions (e.g., `msvcp90.?to_int_type...`, `_LDscale -> _Dscale`).
  - `-norelay` on `_Getcoll/_Getctype/_Getcvt`.

### Dependencies
- Depends on internal Wine implementations for mapped targets (e.g., `basic_streambuf_*`, `MSVCP_basic_string_*`).
- Depends on `msvcp90` for some `char_traits` helper forwarders.
- Depends on CRT/locale/wchar machinery for multibyte and floating-point support symbols.

### Integration role
- Acts as ABI glue so Windows binaries linked against `msvcp60` can resolve mangled C++ symbols across x86/ARM/x64.
- Preserves old/new overload variants (`open` mode forms, seek signatures, iterator vs index-based string overloads), improving compatibility with compiler/runtime variations.

### Risks
- Large number of `stub` exports means runtime gaps remain for specific callers (especially complex math and monetary/locale punctuation facets).
- High overload density raises risk of subtle signature mismatches (notably `_K`/64-bit size parameters on win64).
- Mixed forwarders to `msvcp90` can create behavioral/version coupling if semantics differ from true `msvcp60`.

### Study notes
- Audit by family, not alphabetically: streambuf virtuals, `basic_string` overload sets, locale facets, then CRT helpers.
- Prioritize unstubbed high-traffic paths (`read/write/seek/sync`, `replace/rfind/substr`) when validating app compatibility.
- Track `stub` call frequency in real workloads to guide implementation priorities.
