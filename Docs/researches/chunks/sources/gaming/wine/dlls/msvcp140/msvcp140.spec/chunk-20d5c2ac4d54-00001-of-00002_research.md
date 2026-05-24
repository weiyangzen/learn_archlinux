## `sources/gaming/wine/dlls/msvcp140/msvcp140.spec` (chunk 1/2)

### Purpose
This chunk is the Wine `.spec` export map for `msvcp140.dll` (MSVC C++ runtime/STL surface). It defines which decorated C++ symbols are exported, with per-arch calling conventions and either:
- mapped internal implementations (e.g. `_Yarn_char_ctor`, `num_get_char_do_get_uint64`), or
- `stub` placeholders for unimplemented exports, or
- `extern` data symbols (vtables, globals, static counters), or
- forwarded imports (notably `kernel32.GetCurrentThreadId`).

### Important symbols/configuration in this chunk
- ABI config by architecture: `-arch=arm`, `-arch=i386`, `-arch=win64`, plus `win32/win64`-specific exports.
- Calling convention/ABI metadata: `cdecl`, `thiscall`, `-ret64`, `-norelay`, and explicit parameter signatures.
- Major STL families covered:
  - `basic_ios` / `basic_istream` / `basic_ostream` / `basic_iostream` / `basic_streambuf`
  - locale facets: `codecvt`, `ctype`, `num_get`, `num_put`, `time_get`, `time_put`
  - locale infra: `_Locinfo`, `locale::_Locimp`, `facet`, `ios_base`, init/lock helpers
  - `_Yarn` helper symbols (`char`, `wchar`, partial `G` variant often stubbed)
- Concurrency/PPL surface appears too: `_ContextCallback`, `_TaskEventLogger`, chore scheduling helpers, `_ExceptionHolder`.
- Data exports include vtables/vbtables and globals like `cin/cout/cerr/clog`, `_Ptr_*`, init counters, locale IDs.

### Dependencies seen directly
- Explicit forwarder: `GetCurrentThreadId` to `kernel32.GetCurrentThreadId`.
- Tight coupling to Wine’s internal `msvcp140` implementation symbol set (the right-hand aliases).
- Implicit ABI coupling to MSVC mangled names and class layout (vtables/vbtables).

### Integration role
This file is a compatibility contract layer: it lets Windows binaries (especially C++ game/application binaries) resolve MSVC STL/runtime symbols against Wine’s `msvcp140` implementation. It is central for loader-time symbol resolution and C++ object ABI compatibility.

### Risks / attention points
- High ABI fragility: mangled-name, calling-convention, or signature drift breaks binary compatibility.
- Many `stub` exports indicate incomplete behavior; apps may fail at runtime when hitting those paths.
- Cross-arch parity risk: symbol exists on one arch/conv but is stubbed or differs on another.
- Vtable/vbtable and `extern` data exports are layout-sensitive; mismatch can cause hard crashes/UB.
- Chunk is partial and ends mid-entry (`num_put_...`), so coverage/completeness cannot be judged from this slice alone.

### Study notes
- Treat this as an export manifest, not logic implementation.
- For behavior debugging, next step is cross-referencing mapped aliases to corresponding C sources in `dlls/msvcp140/`.
- Prioritize unresolved `stub` entries in hot STL paths (`time_get`, stream ops, locale facets) for game/runtime compatibility impact.

