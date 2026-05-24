## Chunk: `sources/gaming/wine/dlls/msvcp100/msvcp100.spec` (bytes 0–262144)

- **Purpose**
  - This `.spec` chunk is an export map for Wine’s `msvcp100` (MSVC++ 2010 runtime) DLL.
  - It binds mangled MSVC C++ symbols to Wine implementation entrypoints, with per-architecture calling conventions and signatures.

- **Important symbols / configuration patterns**
  - Export line patterns encode ABI details:
    - `@ cdecl|thiscall ... -arch=i386|win64|arm ... alias`
    - `@ stub ...` means exported but not implemented.
    - `@ extern ...` means symbol is provided as external data/object (vtables, globals).
  - Large coverage of STL/iostream/locale internals:
    - `basic_ios/basic_istream/basic_ostream/basic_iostream/basic_streambuf`
    - locale facets (`ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`)
    - `ios_base`, `_Locinfo`, `locale::_Locimp`, `numeric_limits`.
  - ABI surface includes constructors/destructors/operators (`??0`, `??1`, `??4`, `??5`, `??6`) and virtual infrastructure (`vtable`, `vbtable`, vbase dtors).
  - Character-type matrix appears in three families (`D`, `G`, `_W`) across most facets/streams.
  - Concurrency Runtime symbols are present (`_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `agent`, `NFS_*`, threading helpers).
  - Some exports are intentionally commented out (`# extern ...`), signaling known omissions.

- **Dependencies implied by this chunk**
  - Depends on matching implementations in Wine’s `msvcp100` source (entrypoint aliases must exist).
  - Depends on CRT/locale/thread primitives beneath STL internals (`_Mutex`, `_Lockit`, stdext thread mutex helpers, locale globals).
  - Depends on strict MSVC ABI compatibility per architecture and calling convention.

- **Integration role**
  - Acts as the ABI contract between Windows binaries and Wine’s runtime implementation.
  - Enables C++ binaries linked against `msvcp100.dll` to resolve mangled symbols exactly, including class layout-related artifacts (vtables/vbtables).

- **Risks**
  - High `stub` density means runtime failures are likely when applications hit unimplemented code paths (especially Concurrency/TR1/less-common facet paths).
  - Any signature/calling-convention mismatch can cause hard crashes or subtle corruption.
  - Partial or asymmetric char-type coverage (`D/G/_W`) can break apps depending on specific template instantiations.
  - Commented-out exports may create compatibility gaps for binaries expecting those exact symbols.

- **Study notes**
  - Treat this file as ABI inventory first, implementation guide second.
  - Prioritize non-stub high-traffic paths: iostream state ops, locale initialization, numeric parsing/formatting, lock/mutex lifecycle.
  - For follow-up diffing/testing, group symbols by subsystem:
    - stream core (`basic_*stream*`, `ios_base`)
    - locale facets (`ctype/codecvt/num_get/num_put/time_*`)
    - concurrency (`_Concurrent_*`, `agent`, `NFS_*`)
    - globals/metadata (`extern` vtables, `cin/cout/cerr`, locale globals).
