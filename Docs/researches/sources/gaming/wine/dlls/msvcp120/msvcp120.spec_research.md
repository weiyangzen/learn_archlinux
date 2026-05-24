# Research: sources/gaming/wine/dlls/msvcp120/msvcp120.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp120/msvcp120.spec`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp120/msvcp120.spec/chunk-1b5f8b826666-00001-of-00002_research.md` |
| 2 | 262144-482224 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp120/msvcp120.spec/chunk-1b5f8b826666-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1b5f8b826666-00001-of-00002`

## `sources/gaming/wine/dlls/msvcp120/msvcp120.spec` (chunk `00001/00002`)

- **Purpose:** Wine `.spec` export map for `msvcp120` (MSVC++ runtime). It binds decorated C++ symbols to Wine entrypoints, marks missing APIs as `stub`, and publishes runtime globals (`extern`) needed for ABI compatibility.

- **Important symbols/configuration:**
- Uses per-arch/per-ABI declarations: `-arch=arm|i386|win64`, with calling convention tags (`cdecl`, `thiscall`, `stub`, `extern`, `-ret64`, `-norelay`).
- Heavy STL surface: `basic_ios/istream/ostream/streambuf`, `codecvt`, `ctype`, `num_get/num_put`, `time_get/time_put`, `_Locinfo`, `locale::_Locimp`, `_Lockit`, ios init/teardown.
- Large operator coverage (`operator>>`, `operator<<`, assignments, ctor/dtor thunks, virtual-base dtors).
- Concurrency/PPL symbols: `_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `agent`, allocator/NFS helpers, async ID hooks.
- Filesystem TR2 wrappers: `_Stat`, `_Lstat`, `_Open_dir`, `_Read_dir`, `_Copy_file`, `_Rename`, `_Symlink`, `_Last_write_time`, etc. (char/wchar variants).
- Externed runtime objects and ABI metadata: vtables/vbtables, `cin/cout/cerr/clog` pointers, locale IDs/counters, placeholders `_1.._20`.
- `# extern ...` commented lines indicate intentionally omitted/disabled exports in this spec snapshot.

- **Dependencies inferred from this chunk:**
- Implementation side in Wine’s `msvcp120` sources for mapped aliases (e.g., `basic_ostream_char_print_int`).
- Underlying CRT/Win32 shims for locale, threading, filesystems, and error mapping.
- Strict dependence on MSVC name mangling and per-arch calling-convention correctness.

- **Integration role:**
- Acts as the ABI contract layer so Windows binaries linked against `msvcp120.dll` can resolve expected C++ runtime symbols in Wine.
- Bridges mangled exports to maintainable internal function names, enabling incremental implementation while shipping stubs for gaps.

- **Risks:**
- High count of `stub` exports (notably in some `time_get`, `agent`, MP helpers, iterator internals) can cause runtime failures/unimplemented paths.
- Any signature/calling-convention mismatch here is catastrophic (stack/register corruption).
- Exporting vtables/globals is fragile; wrong layout or init order can break RTTI/iostream/locale behavior.
- Chunk ends mid-symbol (`do_put...`), so this is an incomplete view; full coverage/risk requires chunk `00002/00002`.

- **Study notes:**
- Triage by family: iostream, locale/facets, concurrency, filesystem.
- Prioritize replacing stubs in hot paths used by game launchers/logging/config parsing (`istream/ostream`, locale, filesystem).
- Validate against native `msvcp120.dll` export list per architecture when auditing ABI parity.

### Chunk 2: `chunk-1b5f8b826666-00002-of-00002`

### CHUNK Notes — `sources/gaming/wine/dlls/msvcp120/msvcp120.spec` (bytes `262144-482224`)

**Purpose**
- This chunk is the export map for a large mid/late slice of `msvcp120.dll` compatibility symbols in Wine.
- It binds decorated C++ STL/CRT/Concurrency entrypoints to Wine internal implementations (or marks them as `stub`/`extern`), preserving MSVC 2013 ABI surface.

**Important symbols/configuration**
- Heavy iostream/locale facet coverage: `basic_ios`, `basic_istream`, `basic_ostream`, `basic_streambuf`, `ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`.
- Multi-charset variants are explicit: `D` (char), `G` (short/wide-style), `_W` (`wchar_t`) with parallel exports.
- Multi-arch ABI rules are explicit per line: `-arch=arm/i386/win64`, `thiscall` vs `cdecl`, plus `-ret64` where return width differs.
- Export status markers matter:
  - Implemented bindings: decorated name -> internal symbol (e.g., `... basic_streambuf_char_sgetc`).
  - `@ stub ...`: declared but unimplemented behavior.
  - `@ extern ...`: exported data symbols (facet IDs, globals like `wcout`).
  - `# extern ...`: intentionally disabled/commented exports.
- Alias/forward-style bindings exist (e.g., `_LDscale` -> `_Dscale`, `_Stold` -> `_Stod`), reducing duplicate implementations.

**Dependencies**
- Depends on internal implementations named on the right-hand side of spec entries (e.g., `num_put_char_put_long`, `codecvt_char_in`, `_Thrd_create`).
- Depends on correct name mangling + calling convention compatibility with binaries built against MSVC120.
- Concurrency and threading exports imply runtime dependency on Wine threading/synchronization primitives (`_Mtx_*`, `_Cnd_*`, `_Thrd_*`, `_Call_once*`).

**Integration role**
- Acts as the ABI contract layer between Windows binaries and Wine’s C/C++ runtime internals.
- This section specifically covers stream I/O, locale conversion/classification, numeric/time formatting/parsing, synchronization, and low-level float/number conversion helpers.

**Risks**
- Many `stub` exports in Concurrency and math/runtime helpers (`agent::*`, `_Mtx_timedlock`, `_Tss_*`, several `_Xp_*`, etc.) can cause runtime failures or silent feature degradation.
- Commented-out `extern` facet IDs (money/messages/time_get short variant) indicate partial locale facet surface; apps relying on those facets may misbehave.
- ABI fragility: any mismatch in calling convention, parameter width, or arch-specific signature can cause hard crashes.
- Dual wide-character families (`G` and `_W`) increase risk of inconsistent behavior across apps/locales.

**Study notes**
- Fast triage approach: categorize by namespace/prefix (`basic_*`, `num_*`, `time_*`, `_Mtx/_Cnd/_Thrd`, `agent@Concurrency`) and count `stub` density.
- High-value implementation targets are stubs in commonly used paths: stream state transitions, thread primitives, and locale/time parsing.
- Verify parity across `D/G/_W` variants when fixing one path to avoid charset-specific regressions.
