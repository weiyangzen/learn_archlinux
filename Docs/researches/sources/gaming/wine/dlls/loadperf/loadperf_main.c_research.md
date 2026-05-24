# Research: sources/gaming/wine/dlls/loadperf/loadperf_main.c

Source group: `group-018981-88cf9f040ac7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/loadperf/Makefile.in`
**Purpose**
Build script fragment for Wine’s `loadperf` DLL module.

**Important symbols / configuration**
- `MODULE = loadperf.dll`: names the produced PE module.
- `IMPORTLIB = loadperf`: generates import library for link-time symbol resolution.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: hints Wine loader/build tools to prefer native Windows DLL when available.
- `SOURCES = loadperf_main.c`: single translation unit; implementation is minimal.

**Dependencies**
- Wine build system conventions (`MODULE`, `IMPORTLIB`, `EXTRADLLFLAGS`, `SOURCES`).
- No extra local source dependencies listed beyond `loadperf_main.c`.

**Integration role**
- Registers `loadperf` as a discrete Wine DLL with a native-preference behavior, likely to reduce compatibility risk from incomplete builtin implementation.

**Risks**
- Native-preference can mask builtin behavior in testing (builtin paths may not be exercised).
- Single-source minimal module increases chance of broad stub behavior.

**Study notes**
- If investigating runtime behavior discrepancies, verify whether native or builtin `loadperf.dll` is loaded first due to `--prefer-native`.

---

### `sources/gaming/wine/dlls/loadperf/loadperf.spec`
**Purpose**
Defines exported `loadperf.dll` API surface and calling conventions for Wine.

**Important symbols / configuration**
- Implemented exports (`stdcall`):
  - `InstallPerfDllA/W`
  - `LoadPerfCounterTextStringsA/W`
  - `UnloadPerfCounterTextStringsA/W`
- Declared but unimplemented exports (`stub`):
  - `BackupPerfRegistryToFileW`
  - `LoadMofFromInstalledServiceA/W`
  - `RestorePerfRegistryFromFileW`
  - `SetServiceAsTrustedA/W`
  - `UpdatePerfNameFilesA/W`

**Dependencies**
- Wine `.spec` export mechanism and stdcall ABI.
- Must match symbols implemented in `loadperf_main.c` for non-stub entries.

**Integration role**
- Acts as ABI contract with Windows apps expecting `loadperf.dll` entry points.
- Provides compatibility surface even where functionality is absent.

**Risks**
- Stubbed exports may satisfy load-time linking but fail at runtime feature usage.
- Returning success in partial implementations can cause silent misconfiguration by callers.

**Study notes**
- Map each `stub` to observed app behavior; prioritize implementing those used by target workloads.
- Confirm ordinal/name stability if extending exports.

---

### `sources/gaming/wine/dlls/loadperf/loadperf_main.c`
**Purpose**
Current builtin implementation of subset of `loadperf.dll` APIs; mostly thin ANSI→Unicode wrappers and stubs.

**Important symbols / configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(loadperf)`: enables channelized Wine debug logging.
- `static WCHAR *strdupAW(const char *str)`: ACP-based ANSI-to-wide heap allocator.
- Implemented entry points:
  - `InstallPerfDllA` → converts args, forwards to `InstallPerfDllW`.
  - `InstallPerfDllW` → logs `FIXME`, returns `ERROR_SUCCESS`.
  - `LoadPerfCounterTextStringsA` → forwards to `...W`.
  - `LoadPerfCounterTextStringsW` → logs `FIXME` stub, returns `ERROR_SUCCESS`.
  - `UnloadPerfCounterTextStringsA` → forwards to `...W`.
  - `UnloadPerfCounterTextStringsW` → logs `FIXME` stub, returns `ERROR_SUCCESS`.

**Dependencies**
- Win32/Wine APIs and headers:
  - Memory: `HeapAlloc`, `HeapFree`, `GetProcessHeap`
  - Encoding: `MultiByteToWideChar`, `CP_ACP`
  - Error/status constants: `ERROR_SUCCESS`, `ERROR_OUTOFMEMORY`
  - Debug helpers: `FIXME`, `debugstr_w`
- Local declaration header: `loadperf.h`.

**Integration role**
- Provides enough API presence for applications/installers that only require successful calls.
- Bridges ANSI callers to Unicode implementations following common Windows pattern.

**Risks**
- Functional no-op with success return can create false-positive installation/configuration state for perf counters.
- `CP_ACP` conversion may mismatch expectations for non-ACP input.
- Logging marks incomplete behavior but only visible with debug channels enabled.
- Unimplemented `.spec` stubs remain unavailable beyond load-time compatibility.

**Study notes**
- High-value future work: implement real registry/perf counter text handling in `...W` paths first; ANSI paths are already structured as wrappers.
- For debugging app issues, check whether caller relies on side effects (registry updates, MOF load) currently absent despite success codes.


