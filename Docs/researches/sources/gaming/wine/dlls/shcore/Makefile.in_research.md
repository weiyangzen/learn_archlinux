# Research: sources/gaming/wine/dlls/shcore/Makefile.in

Source group: `group-019431-3f71938642e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shcore/Makefile.in`

- **Purpose:** Build config for Wine’s `shcore.dll` implementation.
- **Important symbols/configuration:**  
  - `MODULE = shcore.dll`, `IMPORTLIB = shcore`  
  - `IMPORTS = advapi32` (direct link-time import)  
  - `DELAYIMPORTS = user32 ole32` (loaded lazily)  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (bias toward native DLL when available)  
  - `SOURCES = main.c` (single translation unit)
- **Dependencies:** Wine build system + Win32 API DLL import graph (`advapi32`, delayed `user32`/`ole32`).
- **Integration role:** Declares ABI/build wiring for all `shcore` exports defined in `shcore.spec`, implemented mostly in `main.c`.
- **Risks:** `--prefer-native` can hide builtin behavior differences during debugging; delayed imports can defer failures to runtime paths.
- **Study notes:** Useful starting point to understand why some APIs are wrappers vs stubs (native fallback expected for missing coverage).

## `sources/gaming/wine/dlls/shcore/main.c`

- **Purpose:** Core Wine implementation of `shcore` exports, combining real implementations, wrappers, and stubs.
- **Important symbols/configuration:**  
  - Global state: `shcore_tls` (TLS slot), `process_ref` (process-wide `IUnknown*`).  
  - Lifecycle: `DllMain` alloc/free TLS index.  
  - DPI wrappers: `Get/SetProcessDpiAwareness`, `GetDpiForMonitor` delegate to `*Internal` APIs.  
  - Command line parser: full `CommandLineToArgvW` quoting/backslash logic.  
  - Stream subsystem: `struct shstream` + vtables (`memstreamvtbl`, `filestreamvtbl`, `regstreamvtbl`, dummy stream).  
  - Thread ref subsystem: `SHCreateThreadRef`, `SHGetThreadRef`, `SHSetThreadRef`, `SHCreateThread`.  
  - Registry helpers: `SHGet/SetValue*`, `SHQueryValueEx*`, `SHCopyKey*`, delete/enumeration wrappers.  
  - AppUserModelID handling via PEB process parameters.  
  - Feature/scaling APIs: several `FIXME` stubs returning defaults / `E_NOTIMPL`.
- **Dependencies:**  
  - Win32 base/registry/file/thread APIs (`CreateFileW`, `Reg*`, `CreateThread`, etc.).  
  - COM interfaces (`IStream`, `IUnknown`, `IServiceProvider`, `IObjectWithSite`, `IInternetSecurityManager`).  
  - NTDLL internals (`RtlAcquirePebLock`, `RtlGetCurrentPeb`, unicode helpers).  
  - Wine debug/logging macros.
- **Integration role:** Main ABI surface backing `shcore.spec`; provides compatibility layer used by Windows apps expecting shell-core utilities.
- **Risks:**  
  - Multiple stubs (`SHReleaseThreadRef`, scale/feature notifications, random-access stream APIs) may break feature-dependent apps.  
  - `SetProcessReference`/`SHSetThreadRef` do not enforce strong lifetime ownership (no AddRef discipline at set-time).  
  - `shstream_create` treats `malloc(0)` as failure path; zero-length streams may be allocator-dependent.  
  - `filestream_CopyTo` compares `written_chunk` to requested `left` rather than actual `read_chunk` in partial-read cases.  
  - `IsOS` uses legacy `GetVersionExA` semantics and many coarse/placeholder feature mappings.
- **Study notes:**  
  - High-value test targets: command-line parsing edge cases, stream read/write/seek semantics, registry copy/query expansion behavior (`REG_EXPAND_SZ`).  
  - Conformance gaps are easiest to spot by scanning `FIXME` logs and `E_NOTIMPL` returns.

## `sources/gaming/wine/dlls/shcore/shcore.spec`

- **Purpose:** Export table and ABI contract for `shcore.dll` in Wine.
- **Important symbols/configuration:**  
  - Declares named and ordinal exports, calling conventions, and parameter layouts (`stdcall ...`).  
  - Maps C symbol aliases (e.g., `IStream_Read` -> `_IStream_Read`).  
  - Forwards some exports directly to other DLLs (`SHRegGetValueA/W -> advapi32.RegGetValueA/W`).  
  - Large set of explicit stubs for unsupported APIs, including many ordinal-only entries.
- **Dependencies:** Loader/spec system in Wine; runtime linkage to `main.c` implementations and forwarded DLLs.
- **Integration role:** Defines what external callers can import and how calls are marshaled; must stay consistent with implementation and Windows expectations.
- **Risks:**  
  - Stub-heavy surface can satisfy import resolution but fail behaviorally at runtime.  
  - Signature/export drift between `.spec` and `main.c` can cause stack/ABI issues on 32-bit calling conventions.  
  - Ordinal stubs preserve binary compatibility shape but may mask missing functionality until late testing.
- **Study notes:**  
  - Use this file as the authoritative checklist for implementation coverage.  
  - Prioritize non-stub exports most used by modern apps (DPI, streams, registry, threading helpers).

