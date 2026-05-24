### `sources/gaming/wine/dlls/msvcp110/msvcp110.spec` (chunk `00001/00002`)

**Purpose**
- Wine `.spec` export map for `msvcp110.dll` (MSVC++ 11 runtime).
- Declares exported C++ symbols (mangled names), calling conventions, arch variants, and whether each symbol is implemented, forwarded to helper functions, or stubbed.

**Important symbols/configuration observed**
- Entry types:
  - `@ cdecl` / `@ thiscall`: concrete exports mapped to internal Wine symbol names (e.g., `basic_istream_char_read_int`, `_Locinfo_ctor_cstr`).
  - `@ stub`: export exists but functionality is not implemented.
  - `@ extern`: exported data/vtables (e.g., `cout`, `cin`, locale/time facet vtables, placeholder objects).
- ABI controls:
  - `-arch=arm|i386|win64|win32` per symbol.
  - `-ret64` for 64-bit return on 32-bit ABI boundaries.
  - `-norelay` for exception-heavy/internal calls (`_Rethrow_future_exception`).
- Heavy symbol groups in this chunk:
  - iostream/streambuf (`basic_ios`, `basic_istream`, `basic_ostream`, `basic_iostream`), including many `operator<<` / `operator>>` overloads.
  - locale facets (`ctype`, `codecvt`, `num_get`, `num_put`, `time_get`, `time_put`, `_Locinfo`, `locale::_Locimp`).
  - STL runtime internals (`_Container_base12`, iterator orphan/swap helpers, lock/init helpers).
  - Concurrency runtime internals (`_Concurrent_queue_base_v4`, `_Concurrent_vector_base_v4`, `agent`-related stubs).
  - TR2 filesystem/sys wrappers (`_Stat`, `_Open_dir`, `_Read_dir`, `_Copy_file`, `_Symlink`, etc. for narrow/wide).

**Dependencies**
- Depends on matching implementations in Wine’s `msvcp110` C/C++ sources (the aliases at line ends are the binding targets).
- External runtime/system coupling implied by exports:
  - C runtime/stdio (`_Fiopen`, `_iobuf`),
  - filesystem/time/thread primitives (TR2 sys APIs, lock/mutex helpers),
  - C++ exception/error mapping (`_X*`, `_Throw_*`, `_Syserror_map`, `_Winerror_map`).

**Integration role**
- Compatibility contract layer: this file is the ABI surface applications link/load against.
- Bridges MSVC-mangled binary interface to Wine’s internal symbol names, per-architecture.
- Data exports (global streams, vtables, placeholder objects) are as important as functions for C++ binary compatibility.

**Risks**
- High ABI fragility: wrong calling convention/parameter shape breaks app behavior silently.
- Large stub footprint in core areas (notably some `time_get`, concurrency, error helpers) can cause runtime feature gaps.
- Arch skew risk: symbol implemented on one arch but stubbed/missing on another.
- Mangled-name precision risk: tiny mismatch prevents dynamic resolution.
- This chunk ends mid-entry (`@ cdecl`), so full file review is required before conclusions on completeness.

**Study notes**
- Use alias names (final token per line) to locate concrete implementation quickly.
- Prioritize non-stub hot paths first:
  1. stream extraction/insertion (`??5`/`??6` operators),
  2. locale/num/time parsing/formatting,
  3. TR2 filesystem wrappers,
  4. concurrency vector/queue internals.
- Track commented-out exports (`# extern ...`) as potential intentional omissions/known gaps.
