## CHUNK Notes: `sources/gaming/wine/dlls/msvcp90/ios.c` (bytes `262144-524288`)

### Purpose
This chunk implements a large middle section of Wine’s `msvcp90` iostream runtime: `basic_ostream`, `basic_istream`, `basic_iostream`, and file-stream classes for `char`, `wchar_t`, and `short`-trait variants. It maps many MSVC-mangled entrypoints to C functions via `DEFINE_THISCALL_WRAPPER`.

### Important Symbols and Configuration
- `DEFINE_THISCALL_WRAPPER(...)`: ABI glue for MSVC thiscall exports.
- Version/config gates:
  - `_MSVCP_VER >= 100` affects `streamsize` ABI and wrapper arity.
  - `_MSVCP_VER >= 110` changes `seekg/tellg` behavior (notably eof/fail handling).
  - `STREAMOFF_BITS == 64` changes seek wrapper signatures.
- Core state/format flags:
  - `IOSTATE_goodbit/failbit/badbit/eofbit`
  - `FMTFLAG_*` (`skipws`, `left`, `unitbuf`, basefield handling)
  - width reset via `ios_base_width_set(..., 0)`.
- Virtual-inheritance helpers:
  - many `*_get_basic_ios`, `*_to_basic_ios`, `*_from_basic_ios` using `vbtable` offsets.
- Sentry lifecycle:
  - `*_sentry_create/destroy` handles locking, tie flush, whitespace skipping, osfx/flush behavior.

### Dependencies
- Streambuf API: `sgetc/snextc/sbumpc/sputc/sputn/pubsync/pubseek*`, lock/unlock.
- Locale facets:
  - output: `num_put_*_use_facet`, `num_put_*_put_*`
  - input: `num_get_*_use_facet`, `num_get_*_get_*`
  - classification: `ctype_*_use_facet`, `ctype_*_is_ch`.
- String helpers: `MSVCP_basic_string_*` for extraction/insertion.
- Memory/lifetime: `operator_delete`, vector-dtor patterns with element count stored before array.

### Integration Role
- Provides exported behavior expected by MSVC-compiled binaries running under Wine.
- Bridges C++ iostream semantics to Wine’s internal C implementation with ABI-accurate symbols and calling conventions.
- Supplies both formatted and unformatted IO paths:
  - formatted numeric/bool/pointer/complex extraction/insertion
  - raw `read`, `readsome`, `write`, `getline`, `ignore`, `peek`, `putback`, `unget`, seek/tell.
- Implements file stream wrappers (`ifstream/ofstream/fstream`) over `basic_filebuf_*` with open/close/is_open/rdbuf and constructor overload families.

### Risks and Behavioral Edges
- Several formatted output functions initialize `state = goodbit` and do not explicitly propagate facet write failure from iterator state; potential divergence from strict STL error semantics.
- `basic_ostream_wchar_flush` is explicitly marked “not matching C++ specification”.
- Many paths depend on precise `vbtable` offsets; any layout mismatch breaks object identity/lifetime.
- Complex extraction supports only limited textual forms: `real`, `(real)`, `(real, imag)`.
- `ignore` uses `INT_MAX` sentinel logic while `streamsize` may be 64-bit; edge behavior may differ from modern STL expectations.
- Large duplication across char/wchar/short variants increases regression risk when fixing one path only.

### Study Notes
- Treat this as ABI-compatibility code first, idiomatic C++ second.
- Track behavior by family:
  - sentry + locking
  - formatted facet IO
  - unformatted buffer IO
  - stream class constructors/destructors/open-close wrappers.
- For debugging differences vs native MSVCP, focus on:
  - state-bit transitions after partial reads/writes
  - eof/fail interactions in `getline`, `readsome`, `seekg/tellg`
  - width/padding reset and locale facet selection paths.
