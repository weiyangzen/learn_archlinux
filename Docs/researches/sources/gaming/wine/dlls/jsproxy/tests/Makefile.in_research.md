# Research: sources/gaming/wine/dlls/jsproxy/tests/Makefile.in

Source group: `group-018943-22eca6c22950`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/jsproxy/tests/Makefile.in`

- **Purpose**: Declares the Wine test module for `jsproxy.dll`, building a single test source file (`jsproxy.c`) into the test DLL harness.
- **Important symbols/configuration**:
  - `TESTDLL = jsproxy.dll`: test target is associated with the `jsproxy` DLL surface.
  - `IMPORTS = jsproxy`: links/imports the DLL under test.
  - `SOURCES = jsproxy.c`: only one test translation unit.
- **Dependencies**: Wine test build system conventions (`Makefile.in` variables) and the `jsproxy` module being present.
- **Integration role**: Minimal wiring layer that ensures `jsproxy.c` is compiled and run as part of Wine’s DLL test suite.
- **Risks**:
  - Very sparse config: if source file names or DLL naming change, this file can silently become stale.
  - No explicit conditional guards here; platform/version behavior is handled only in C test logic.
- **Study notes**:
  - Useful as a pattern for other Wine DLL test directories: target + imports + flat source list.
  - No behavior logic here; all semantic coverage is in `jsproxy.c`.

## FILE: `sources/gaming/wine/dlls/jsproxy/tests/jsproxy.c`

- **Purpose**: Validates `jsproxy.dll` PAC-script evaluation APIs, especially initialization/deinitialization flow and proxy resolution behavior for different script buffer/length cases.
- **Important symbols/configuration**:
  - Dynamic function pointers:
    - `pInternetInitializeAutoProxyDll`
    - `pInternetDeInitializeAutoProxyDll`
    - `pInternetGetProxyInfo`
  - `old_jsproxy`: feature-detection flag (`InternetGetProxyInfoEx` absence) used for compatibility expectations.
  - Test entry: `START_TEST(jsproxy)` dynamically loads `jsproxy.dll`, resolves exports, and conditionally skips if unsupported.
- **Dependencies**:
  - Win32/WININET types and APIs (`windef.h`, `winbase.h`, `wininet.h`).
  - Wine test framework macros (`ok`, `win_skip`, `trace`, `broken` from `wine/test.h`).
  - Runtime export availability from `jsproxy.dll` rather than link-time binding.
- **Integration role**:
  - Acts as conformance/behavior regression coverage for PAC parsing and `InternetGetProxyInfo` return semantics.
  - Encodes observed Windows-version differences (notably skip path when API behavior indicates lack of support on Windows 11).
- **Behavior covered**:
  - Initialization failure on invalid `dwScriptBufferSize` (`ERROR_INVALID_PARAMETER` expected when supported).
  - PAC return values `"DIRECT"` and `"PROXY host:port"` correctness.
  - Handling of script buffers with extra trailing bytes and null-termination edge cases.
  - `InternetGetProxyInfo` pre-init failure (`ERROR_CAN_NOT_COMPLETE`) and post-init success.
  - URL/host length parameter tolerance (exact, +1, -1) and substring behavior with custom script logic (`"testa"` + length 4 => `"test loca"`).
  - Required cleanup via `InternetDeInitializeAutoProxyDll` and `GlobalFree(proxy)`.
- **Risks**:
  - Tests rely on specific error codes and message-level behavior that may vary across Windows versions.
  - Uses in-place mutation of script buffers (`script3[0] = 0`), so accidental reuse assumptions could break future edits.
  - Dynamic loading lacks explicit null-check for `LoadLibraryA`/module before `GetProcAddress`; implied by subsequent checks but still brittle if module load fails unexpectedly.
- **Study notes**:
  - This file is a practical map of PAC engine API contracts as Wine expects them.
  - The `broken(old_jsproxy && !ret)` assertion documents tolerated legacy divergence and is key for cross-version maintenance.
  - Memory ownership pattern is explicit: returned `proxy` must be freed with `GlobalFree`.

