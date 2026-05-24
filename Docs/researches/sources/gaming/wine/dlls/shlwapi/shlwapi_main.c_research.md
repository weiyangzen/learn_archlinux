# Research: sources/gaming/wine/dlls/shlwapi/shlwapi_main.c

Source group: `group-019471-fdf2e687257d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shlwapi/shlwapi.spec`
**Purpose**
- Export table for Wine’s `shlwapi.dll`: defines calling convention, ordinals, forwarded imports, and stubbed entrypoints to match Windows ABI.

**Important symbols/configuration**
- Uses spec directives like `stdcall`, `varargs`, `-ordinal`, `-noname`, `-import`, `stub`.
- Large wrapper surface (`*WrapW`) forwards to `user32`, `kernel32`, `gdi32`, `advapi32`, `ole32`, `wininet`, etc.
- Many exports are forwarded to `shcore` (e.g., `SHCreateMemStream`, `IUnknown_*`, `SHRegGetIntW`), indicating split implementation responsibility.
- Maintains legacy/undocumented ordinal exports and both ANSI/Unicode pairs (`A`/`W`) for compatibility.

**Dependencies**
- Heavy runtime coupling to Win32 subsystem DLLs plus `shcore` and `userenv`.

**Integration role**
- Acts as the ABI contract layer for all SHLWAPI consumers; maps old shell APIs to implemented functions, wrappers, forwards, or stubs.

**Risks**
- ABI fragility: wrong ordinal/signature/forward target breaks binary compatibility.
- Many `stub` exports (zone/security/property bag/context menu/time queue) can cause behavior gaps in apps expecting full Windows behavior.
- Mix of `-import` and local implementations increases chance of divergence from native semantics.

**Study notes**
- Read spec together with implementation files to locate real code vs forward vs stub.
- High-priority compatibility areas: path/url/string helpers, COM helpers, registry helpers, worker/timer queue APIs.

---

## `sources/gaming/wine/dlls/shlwapi/shlwapi_main.c`
**Purpose**
- Core DLL initialization and a small set of base exports (`wnsprintf*`, `wvnsprintf*`, `WhichPlatform`, basic stubs).

**Important symbols/configuration**
- Global `HINSTANCE shlwapi_hInstance`.
- Caches `ntdll` private formatting entrypoints `_vsnprintf` and `_vsnwprintf` in `DllMain`.
- `wnsprintfA/W` wrap `wvnsprintfA/W`; explicit handling for `maxlen <= 0`.
- `WhichPlatform` (`SHLWAPI.276`) infers “integrated browser” state using `shell32!DllGetVersion`, then syncs registry value `HKLM\Software\Microsoft\Internet Explorer\IntegratedBrowser`.
- `SHGetViewStatePropertyBag` and `SHIsLowMemoryMachine` are stubs.

**Dependencies**
- `kernel32` module/proc lookup; `advapi32` registry APIs; shell32 probing via `LoadLibraryA`.

**Integration role**
- Bootstraps runtime globals used by other modules (notably resource loading and formatter wrappers).
- Provides legacy behavior surface for platform-detection code.

**Risks**
- Uses internal `ntdll` exports; portability/behavior can differ if symbols unavailable.
- `WhichPlatform` writes HKLM state, which is side-effectful and permission-sensitive.
- Stubbed APIs may cause missing functionality in shell-heavy apps.

**Study notes**
- Track callers of `WhichPlatform` and whether registry write side effects are expected.
- Validate `wvnsprintf*` behavior against Windows edge cases (`maxlen==0`, truncation return values).

---

## `sources/gaming/wine/dlls/shlwapi/stopwatch.c`
**Purpose**
- Implements SHLWAPI stopwatch/perf logging API surface; mostly placeholder behavior.

**Important symbols/configuration**
- Most exported stopwatch functions are `FIXME` stubs returning neutral values:
  - `StopWatchMode` => `0` (disabled)
  - `StopWatchFlush` no-op
  - `StopWatchW/A` => `ERROR_SUCCESS`
  - handlers/markers mostly no-op
- `StopWatchA` converts ANSI to Unicode via `RtlCreateUnicodeStringFromAsciiz` then calls `StopWatchW`.
- `GetPerfTime` is implemented: uses `QueryPerformanceFrequency/Counter`, returns low 32 bits of milliseconds.
- `StopWatch_SetMsgLastLocation` returns input unchanged.

**Dependencies**
- `ntdll` Unicode string helpers; high-resolution performance counter APIs; Wine debug logging.

**Integration role**
- Preserves export compatibility for old shell instrumentation APIs without full tracing implementation.

**Risks**
- Silent no-op instrumentation can hide performance telemetry expectations.
- `GetPerfTime` low-32-bit millisecond return wraps over time; callers must tolerate rollover.
- Parameter contracts for several ordinals remain unknown (noted in comments), limiting future correctness work.

**Study notes**
- Treat this module as compatibility scaffold; prioritize only if an app depends on stopwatch semantics.
- If implementing later, recover behavior from native traces/tests for unknown ordinals.

---

## `sources/gaming/wine/dlls/shlwapi/string.c`
**Purpose**
- Core SHLWAPI string/formatting/conversion helpers (subset shown): STRRET conversion, duplication, byte/time formatting, mnemonic stripping, ANSI/Unicode conversion.

**Important symbols/configuration**
- Locale-aware numeric formatting via `FillNumberFmt`, `FormatInt`, `FormatDouble`.
- STRRET family:
  - `StrRetToBufA/W`, `StrRetToStrA/W`, `StrRetToBSTR`.
  - Handles `STRRET_WSTR`, `STRRET_CSTR`, `STRRET_OFFSET`; frees `STRRET_WSTR` memory with `CoTaskMemFree`.
- Duplication helpers:
  - `SHStrDupA` (ANSI->Unicode), `SHStrDupW` (Unicode->Unicode), internal `_SHStrDupAA/_SHStrDupAW`.
- Size/time formatting:
  - `StrFormatKBSizeA/W`, `StrFormatByteSizeA/W`, `StrFormatByteSize64A`, `StrFormatByteSizeEx`.
  - `StrFromTimeIntervalA/W` uses resource strings and significance-digit truncation logic.
- Conversion:
  - `SHAnsiToUnicode(CP)`, `SHUnicodeToAnsi(CP)`, `DoesStringRoundTripA/W`.
  - Special code-page branch uses `ConvertINetUnicodeToMultiByte` for UTF7/UTF8/related.

**Dependencies**
- Locale APIs (`GetLocaleInfoW`, `GetNumberFormatW`), NLS conversions, COM allocator (`CoTaskMemAlloc/Free`), BSTR (`SysAllocString`), mlang conversion helper, resources via `shlwapi_hInstance`.

**Integration role**
- High-traffic utility layer used by shell/path/url/UI code and external consumers expecting Windows-compatible text behavior.

**Risks**
- Buffer/length handling is delicate; mixed “return success but truncate” semantics vary by function.
- Behavior differences for UTF code pages in `SHUnicodeToAnsiCP` are nontrivial and easy to regress.
- `StrFromTimeIntervalA` appears to leave `iRet` unchanged in shown code path, worth validating against tests/native behavior.
- `DoesStringRoundTripW` uses fixed `MAX_PATH` intermediate buffer.

**Study notes**
- This file is behavior-critical; back changes with API-level tests for edge cases (small buffers, null input, code-page-specific conversions, STRRET ownership).
- Compare shared logic with shell32 duplicates mentioned in comments to avoid divergence.

---

## `sources/gaming/wine/dlls/shlwapi/thread.c`
**Purpose**
- Thread/synchronization helpers, mostly around global counters (named semaphores) and security attribute setup.

**Important symbols/configuration**
- `CreateAllAccessSecurityAttributes`: builds permissive security descriptor (NT-only check via `GetVersion`).
- `SHGlobalCounter*`:
  - `Create`, `CreateNamedA/W`, `GetValue`, `Increment`, `Decrement`.
  - Naming convention prefixes semaphore names with `"shell."`.
  - `CreateNamedW` tries `CreateSemaphoreW`, falls back to `OpenSemaphoreW`.
- `_SHGetInstanceExplorer` is a thin forward to `SHGetInstanceExplorer`.
- `SHGlobalCounterCreate` builds name from GUID via `SHStringFromGUIDA`.

**Dependencies**
- Kernel synchronization APIs, security descriptor APIs, ANSI/Unicode conversion helpers, GUID formatting.

**Integration role**
- Provides cross-process-ish shared counters used by shell components to coordinate state.

**Risks**
- Counter read logic (`ReleaseSemaphore` then `WaitForSingleObject`) is race-prone under contention.
- Legacy OS-version detection (`GetVersion` high bit) is brittle historically.
- Named semaphore namespace collisions/permission issues can affect interoperability.

**Study notes**
- Verify expected semantics of `SHGlobalCounterGetValue` against native in concurrent scenarios.
- Audit consumers for assumptions about atomicity/ordering.

---

## `sources/gaming/wine/dlls/shlwapi/url.c`
**Purpose**
- URL-related helpers in this slice: autocomplete stub and resource-URL constructors.

**Important symbols/configuration**
- `SHAutoComplete` currently stubbed, returns `S_FALSE`.
- `MLBuildResURLA/W` construct `res://<module-path>/<resource>` URLs.
- `MLBuildResURLW` validates arguments strictly:
  - requires non-null library name/resource/destination/module handle
  - only allows `dwFlags == 0` or `2`.
- Uses `MLLoadLibraryW` / `MLFreeLibrary` and `GetModuleFileNameW` to resolve path.

**Dependencies**
- Win32 path/module APIs, mlang-related ML* helpers, ANSI/Unicode conversion.

**Integration role**
- Bridges shell/web-style resource addressing; used where components load resources by `res://` URI.
- Exposes API-compatible entrypoints even when some features (autocomplete) are not implemented.

**Risks**
- Strict argument checks may differ from caller expectations if native accepts more variants.
- Buffer length math in URL assembly is careful but fragile; regressions can cause truncation/failure.
- `SHAutoComplete` stub can reduce UX/functionality for apps expecting shell autocomplete behavior.

**Study notes**
- Add/consult tests around `MLBuildResURLW` boundary sizes and `dwFlags` acceptance.
- If implementing `SHAutoComplete`, behavior likely depends on shell COM autocomplete components.

