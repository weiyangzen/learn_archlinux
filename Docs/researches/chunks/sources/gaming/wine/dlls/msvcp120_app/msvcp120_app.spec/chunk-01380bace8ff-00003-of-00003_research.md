## CHUNK: `sources/gaming/wine/dlls/msvcp120_app/msvcp120_app.spec` (bytes 524288–680352)

**Purpose**
- This chunk is an export map segment for `msvcp120_app`, not implementation code.
- It declares many C++ ABI-level exports (mostly `std::` iostream/locale/ctype/thread/runtime helpers) and forwards most of them to `msvcp120.*` symbols.
- It appears to be the tail portion of the spec (chunk `00003-of-00003`), covering symbols from `overflow/...` through `xtime_get`.

**Important symbols/configuration patterns**
- Architecture-specific calling conventions are explicit per export: `-arch=arm`, `-arch=i386` (`thiscall` heavy), `-arch=win64`.
- ABI details are encoded in decorators such as `-ret64`, `extern`, `stub`, and `-norelay`.
- Heavy template-surface coverage for stream/locale classes:
  - `basic_streambuf` methods (`overflow`, `underflow`, `uflow`, `setg/setp`, `sgetn/sputn`, `seekoff/seekpos`, etc.).
  - `basic_istream`/`basic_ostream` operations (`read`, `write`, `seekg/seekp`, `tellg/tellp`, `putback`, `sync`, `ws`).
  - `ios_base` state/config APIs (`setf`, `unsetf`, `setstate`, `width`, `precision`, `xalloc`, `sync_with_stdio`).
  - Locale facets (`ctype::{tolower,toupper,widen,scan_is,scan_not}`, `codecvt::unshift`, `time_put::put`, `num_put::put`).
- Character-type variants are repeated across `char`/`wchar_t` families via mangled forms (`D`, `G`, `_W`).
- Concurrency and CRT-like low-level exports are included: `_Mtx_*`, `_Cnd_*`, `_Thrd_*`, `_Call_once*`, `xtime_get`, `_Xtime_*`.
- Several entries are explicitly `stub` (unimplemented here), and many constants/globals are `extern` (`wcout`, `wcin`, numeric constants like `_Inf`, `_Nan`, etc.).
- Some lines are commented with `# extern ...`, suggesting intentionally omitted/disabled exports in this spec view.

**Dependencies**
- Primary dependency is `msvcp120` as the implementation target for forwarded symbols.
- Depends on Wine’s `.spec` export mechanism and PE loader behavior for ABI/calling-convention correctness.
- Runtime behavior also depends on availability/quality of underlying CRT/thread/locale support for forwarded low-level helpers.

**Integration role**
- Acts as ABI-compatibility glue so binaries targeting `msvcp120_app` resolve expected MSVC 12 runtime exports while reusing Wine’s `msvcp120` implementation.
- Bridges higher-level STL surface and lower-level C runtime/thread primitives in one export layer.
- Ensures per-architecture symbol shape compatibility without duplicating full implementations in `msvcp120_app`.

**Risks**
- `stub` exports are high risk for runtime failures when applications hit those code paths.
- Signature or calling-convention drift across architectures (especially `thiscall` vs `cdecl`, and `-ret64`) can cause hard-to-debug crashes/corruption.
- Data symbol (`extern`) ABI mismatches are risky, especially for global iostream objects and floating-point classification constants.
- Commented-out `# extern` entries may indicate missing ABI surface relative to some consumers.
- Since this is a partial chunk, completeness of related export families must be validated against full file/module expectations.

**Study notes**
- Treat this file as an ABI contract ledger, not behavior source.
- Prioritize auditing `stub` and commented-out exports first; they represent likely compatibility gaps.
- When debugging app failures, map failing mangled name to this spec entry, then verify arch-specific signature and forward target in `msvcp120`.
- For stream/locale issues, cluster by family (`basic_streambuf`, `basic_ios`, `ctype`, `codecvt`) to spot missing overload variants quickly.
