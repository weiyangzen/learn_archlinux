## CHUNK Notes: `sources/gaming/wine/dlls/msvcp70/msvcp70.spec` (chunk-d4ab68122edb-00003-of-00004)

### Purpose
This chunk is an export-definition block for Wine’s `msvcp70` DLL, mapping MSVC-mangled C++ symbols to Wine implementation entry points, stubs, or extern data. It preserves ABI compatibility for C++ runtime consumers across architectures.

### Important symbols/configuration in this chunk
- High-volume `basic_string` exports for `char` (`D`) and wide variants (`G`, `_W`): `find_*`, `rfind`, `insert`, `replace`, `reserve`, `resize`, `length`, `max_size`, `push_back`.
- I/O stream family coverage: `basic_istream`/`basic_ostream`/`basic_streambuf` methods like `get`, `getline`, `read`, `readsome`, `peek`, `put`, `putback`, `ignore`, `flush`, `seekg`, `rdbuf`, `pubseekoff/pubseekpos`, `overflow`, `pbackfail`, `sbumpc`.
- Locale/facet operations: `ctype::*`, `codecvt::*`, `numpunct::grouping`, `num_get::get`, `num_put::put`, `time_get::*`, `time_put::put`, `locale::global/name`, `ios_base::{flags,precision,imbue,getloc,rdstate,iword,pword,register_callback}`.
- Numeric limits/statics exported as data/functions: `min/max/infinity/quiet_NaN/round_error`, `is_*` traits, exponent/radix constants.
- Export-state markers:
  - `@ stub` = declared but unimplemented placeholder.
  - `@ extern` = exported data symbol.
  - `# extern ...` = intentionally disabled/commented export line.
- ABI selectors:
  - `-arch=arm`, `-arch=i386`, `-arch=win64`, occasional `-arch=win32`.
  - calling conventions (`cdecl`, `thiscall`) and `-ret64` for 64-bit return ABI details.

### Dependencies and coupling
- Couples directly to Wine `msvcp70` implementation symbols (e.g., `MSVCP_basic_string_*`, `basic_istream_*`, `num_put_*`).
- Depends on precise C++ name mangling and per-arch calling convention behavior.
- Depends on locale/time/numeric facet object layout and exported static IDs (`locale::id` family).

### Integration role
Acts as the DLL contract layer between Windows binaries and Wine runtime implementation. This file determines which C++ runtime APIs resolve at load/link time and which currently degrade to stubs.

### Risks observed
- Large stub surface (notably `messages`, `money_*`, multiple complex-number APIs, several `_Mpunct` methods) can cause runtime `fixme`/incorrect behavior in locale/format-heavy apps.
- Multiple “old/new” overload variants (`open`, `pubseekoff/pubseekpos`, mode arg width `H` vs `I`) raise ABI-drift risk if mapped incorrectly.
- Cross-arch signature drift risk is high in this dense section (pointer/size-width differences between i386 and win64).
- Commented-out `extern` IDs may break apps expecting those facet IDs to exist.

### Study notes
- Read this as an ABI matrix, not business logic: mangled name + arch + convention + Wine target symbol.
- Prioritize verification of `stub` entries that are frequently used by real apps (`money_*`, `messages`, complex functions).
- For debugging unresolved symbols, match the exact decorated name and arch-specific signature first, then trace to the mapped Wine symbol.
