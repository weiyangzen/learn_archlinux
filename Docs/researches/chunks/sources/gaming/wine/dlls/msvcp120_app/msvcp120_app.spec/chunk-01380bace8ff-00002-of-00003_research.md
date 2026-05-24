## CHUNK: `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec` (bytes 262144–524288)

### Purpose
This chunk is an export table segment for `msvcp120_app`, mapping many decorated MSVC++ runtime symbols to `msvcp120` implementations, plus explicit `stub` and `extern` entries. It is ABI-surface plumbing, not algorithmic code.

### Important symbols/configuration seen
- Export directives are architecture/calling-convention specific:
  - `-arch=win32/win64/i386/arm`
  - `cdecl`, `thiscall`, `-ret64`, `-norelay`
- Forwarders to `msvcp120.?...` dominate (e.g. `@ cdecl ... msvcp120.?symbol...`).
- `stub` exports indicate intentionally unimplemented symbols (examples: `_Throw_Cpp_error`, multiple `time_get<...G...>`/`move`/`agent` methods).
- `extern` exports expose runtime globals/facet IDs:
  - streams: `std::cin`, `std::cout`, `std::cerr`, `std::clog`
  - locale facet IDs: `codecvt`, `ctype`, `collate`, `num_get`, `num_put`, `time_get`, `time_put`, `numpunct`, etc.
- `# extern` commented-out lines indicate intentionally disabled/unexported entries in this spec segment.

### Dependency picture
- Hard dependency on `msvcp120` for actual behavior (this file mostly forwards to it).
- Depends on exact MSVC name-mangled symbol spellings and per-arch ABI signatures.
- Wine loader/spec infrastructure depends on these declarations to expose DLL exports correctly.

### Integration role
- Acts as a compatibility façade for a very large part of the C++ runtime surface:
  - iostream core (`get`, `getline`, `ignore`, `flush`, `copyfmt`, state/flags APIs)
  - locale/codecvt/ctype facets (`do_*`, `in/out`, `narrow/widen`, case conversion, classification)
  - numeric/time facets (`num_get`, `num_put`, `time_get`, `time_put` families)
  - filesystem-style `std::tr2::sys` helpers (`_Rename`, `_Stat`, `_Statvfs`, `_Symlink`, `_Unlink`, `_Remove_dir`)
  - exception helpers (`_Xbad_alloc`, `_Xruntime_error`, etc.)
  - some Concurrency Runtime hooks.

### Risks
- Any signature/calling-convention mismatch can cause hard ABI breakage/crashes.
- Large stubbed areas may fail apps that require those exact runtime paths.
- High maintenance burden: symbol list drift vs native runtime updates is likely.
- Commented-out `extern` entries can create subtle missing-symbol behavior for specific apps/locales/char-type paths.

### Study notes
- Treat this as an ABI contract file; correctness is in export presence + exact prototype metadata.
- Investigate by symbol family, not line-by-line:
  - `do_*` (virtual facet internals) vs public wrappers (`get`, `put`, `in`, `out`, etc.)
  - char-type variants: `D` (char), `G` (short/wchar-like ABI variant), `_W` (wide).
- For compatibility triage, prioritize:
  1. non-stub exports used by target app,
  2. stubbed symbols in app call traces,
  3. arch-specific discrepancies (i386 `thiscall` vs win64 `cdecl` forms).
