# Research: sources/gaming/wine/dlls/msvcp140/msvcp140.spec

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msvcp140/msvcp140.spec`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp140/msvcp140.spec/chunk-20d5c2ac4d54-00001-of-00002_research.md` |
| 2 | 262144-482459 | `Docs/researches/chunks/sources/gaming/wine/dlls/msvcp140/msvcp140.spec/chunk-20d5c2ac4d54-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-20d5c2ac4d54-00001-of-00002`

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

### Chunk 2: `chunk-20d5c2ac4d54-00002-of-00002`

## `sources/gaming/wine/dlls/msvcp140/msvcp140.spec` (chunk `20d5c2ac4d54-00002-of-00002`)

### Purpose
This chunk is the export map for a large portion of `msvcp140`’s STL-facing ABI: iostream/locale/ctype/codecvt/time facets, plus CRT/thread/filesystem bridge symbols. It binds decorated MSVC symbol names (per-arch/per-calling-convention) to Wine-side implementations, forwarders, extern data, or stubs.

### Important symbols and configuration patterns
- Export directives encode ABI details: `@ cdecl`, `@ thiscall`, `-arch=i386|win64|arm`, `-ret64`, `-norelay`, `stub`, `extern`.
- Heavy templated STL coverage across char families:
  - `D` (char), `G` (short/wchar-like ABI variant), `_W` (wchar_t family).
  - `basic_ios`, `basic_istream`, `basic_ostream`, `basic_streambuf`, `num_get`, `num_put`, `ctype`, `codecvt`, `time_get`, `time_put`.
- Many methods exported in both “core virtual” (`do_*`, `underflow`, `overflow`, `seekoff`) and public wrappers (`pubseekoff`, `sgetn`, `sputn`, `read`, `write`, `getline`, etc.).
- Locale facet IDs and globals exported as data symbols:
  - `ctype_*_id`, `codecvt_*_id`, `num_get_*_id`, `num_put_*_id`, `time_get_*_id`, `time_put_*_id`.
  - stream globals like `wcin`, `wcout`, `wcerr`, `wclog` (including `G`/`_W` variants).
- Compatibility/legacy overloads appear explicitly (`*_old`, signed vs unsigned state/exception setters).
- Several exports are intentionally disabled (`# extern ...`) or stubbed.

### Dependencies and forwarding targets
- Internal Wine/MSVCP implementations (e.g., `basic_streambuf_char_*`, `ios_base_*`, `codecvt_*`, `time_get_*`).
- Forwarders into other runtimes:
  - `msvcrt.__crtCompareStringA/W`, `msvcrt.__crtLCMapStringA/W`.
  - `tr2_sys__*` filesystem/path helpers (`_Open_dir`, `_Read_dir`, `_Link`, `_Rename`, etc.).
  - `MSVCP__crt*` wrappers for threadpool/timer/synchronization APIs.
- Concurrency primitives (`_Mtx_*`, `_Cnd_*`, `_Thrd_*`) and timing helpers (`_Query_perf_*`, `_Xtime_*`, `xtime_get`) indicate coupling to threading/runtime substrate.

### Integration role
This file is the ABI contract layer between Windows binaries expecting MSVC STL exports and Wine’s implementations. Correctness here determines load-time symbol resolution and runtime behavior parity for C++ apps/games using `msvcp140`.

### Risks
- `stub` exports can cause runtime failures or subtle behavior gaps when apps hit unimplemented paths.
- Signature/calling-convention mismatch risk is high due to dense per-arch overload matrix.
- Mixed char-family variants (`G` vs `_W`) increase chance of wrong binding or incomplete parity.
- Commented-out exports suggest deliberate incompleteness; missing facet/data exports may break niche locale/monetary/time code paths.
- Duplicate-looking overload groups (`*_old`, signed/unsigned setters) are easy regression points during refactors.

### Study notes
- Track by subsystem, not linearly: `ctype`, `codecvt`, `streambuf`, `istream/ostream`, `num_get/num_put`, `time_get/time_put`, threading/filesystem bridges.
- Validate unresolved/stubbed symbols against real game/app import tables first; prioritize high-frequency paths (`read/write`, `seek`, `locale`, thread primitives).
- Cross-check this spec against implementation files for one-to-one coverage and correct arch decorations before changing exports.
