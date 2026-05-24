# Research: sources/graphics/vulkan-loader/tests/framework/shim/windows_shim.cpp

Source group: `group-021950-87fbf4d82407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-loader/tests/framework/shim/CMakeLists.txt`
- **Purpose:** Builds the test shim layer used by Vulkan loader framework tests, splitting shared logic (`shim-common`) from platform-specific interception library (`shim-library`).
- **Important build symbols/config:** `WIN32`, `UNIX`, `APPLE` branches decide library type and source file (`windows_shim.cpp` vs `unix_shim.cpp`), and whether `shim-library` is `SHARED` (Windows/macOS) or `STATIC` (non-Apple Unix).
- **Dependencies:** `testing_framework_util` for common test utilities; Windows links `detours` and `cfgmgr32`; macOS links `CoreFoundation`; Windows also includes loader headers from `${CMAKE_SOURCE_DIR}/loader` for `adapters.h`.
- **Integration role:** Produces the interception artifact consumed by test binaries to redirect OS/loader-facing APIs into deterministic test-controlled behavior.
- **Risks:** Platform-conditional build products differ in linkage semantics (dynamic vs static), which can hide platform-specific failures; hardcoded include path to `/loader` can break with tree layout changes.
- **Study notes:** This file establishes that shim behavior is intentionally OS-specific and that Windows uses API detouring while Unix/macOS rely on symbol interposition patterns.

## FILE: `sources/graphics/vulkan-loader/tests/framework/shim/shim.h`
- **Purpose:** Central interface/state definition for the test shim, including platform-neutral controls and platform-specific mock data structures.
- **Important symbols/config:** `PlatformShim` is the core mutable test state; `GpuType`, `TempFile`, `RegistryEntry`, `DXGIAdapter`, `D3DKMT_Adapter`, `DirEntry`; registry path macros (`VK_*_REGISTRY_LOC`) and exported `get_platform_shim` ABI contract differ by platform.
- **Dependencies:** Heavy OS headers on Windows (`Windows.h`, `cfgmgr32.h`, `dxgi1_6.h`, `adapters.h`), POSIX dir APIs on Unix; framework utilities (`test_defines.h`, `folder_manager.h`, `functions.h`).
- **Integration role:** Shared contract between tests and shim implementations (`shim_common.cpp`, `unix_shim.cpp`, `windows_shim.cpp`) so tests can seed fake filesystem/registry/adapter/elevation/app-package state.
- **Risks:** `PlatformShim` is highly stateful/global by design; test isolation depends on consistent reset/setup discipline. Some Windows paths are marked TODO (`add_CM_Device_ID`) and may not reflect real behavior.
- **Study notes:** `fputs_stderr_log` capture is a key assertion surface for loader diagnostics; exported function shape (`extern "C"`, dynamic on Win/macOS, static on Linux) is essential for loading model in tests.

## FILE: `sources/graphics/vulkan-loader/tests/framework/shim/shim_common.cpp`
- **Purpose:** Implements cross-platform/common helpers and lightweight platform-specific `PlatformShim` methods not tied to interception hooks.
- **Important symbols/config:** `parse_env_var_list` uses `;` on Windows and `:` on Unix; `category_path_name` maps `ManifestCategory` to OS-specific folder/registry names; Windows-only state mutators (`add_manifest_to_registry`, `add_dxgi_adapter`, etc.).
- **Dependencies:** `shim.h` and `env_var_wrapper.h`; Windows code depends on `D3DKMT_Adapter` path conversion and registry-vector fields.
- **Integration role:** Provides normalization utilities used by tests and shim runtime to convert test inputs into per-platform loader-visible structures.
- **Risks:** `parse_env_var_list` always appends final segment (including empty tail), which may or may not match caller expectations; Windows `add_unsecured_manifest_to_registry` ignores non-settings/implicit/explicit categories (drivers not handled there).
- **Study notes:** Reset behavior only clears selected vectors; broader runtime fields (e.g., adapters, logs) are managed elsewhere, so callers must understand full lifecycle.

## FILE: `sources/graphics/vulkan-loader/tests/framework/shim/unix_shim.cpp`
- **Purpose:** Implements Unix/macOS syscall/libc interposition for filesystem, dynamic loading, privilege checks, env access, and log capture in loader tests.
- **Important symbols/config:** Global `platform_shim`, `shim_lock`, `LOCK_IF_NOT_IN_SETUP`; hook entry points for `opendir/readdir/closedir/access/fopen/dlopen/geteuid/getegid/(secure_getenv)/fputs/fputc`; macOS interposer table in `__DATA,__interpose`.
- **Dependencies:** `dlsym(RTLD_NEXT)` for Linux-like interposition; `CoreFoundation` shims on macOS; `file_system_manager` from test framework for redirected paths and deterministic directory ordering.
- **Integration role:** Enforces containment to test-managed directories, deterministic manifest discovery order, fake elevated privilege, optional system library redirection, and capture of loader stderr output.
- **Risks:** Global mutable state plus recursive mutex implies concurrency sensitivity; lifecycle guard (`is_finished_setup`, `is_during_destruction`) is critical to avoid early-init/teardown crashes. Fuzz-file fallback writes temp files on open failure and can alter filesystem side effects.
- **Study notes:** `readdir` logic intentionally filters `.`/`..` and reorders entries to `Folder` ordering, which is central to reproducible loader behavior tests across filesystems.

## FILE: `sources/graphics/vulkan-loader/tests/framework/shim/windows_shim.cpp`
- **Purpose:** Implements Windows API detouring-based shim DLL to fake adapter enumeration, registry content, app package discovery, privilege level, and debug output for loader tests.
- **Important symbols/config:** `DetourFunctions/DetachFunctions`, `DllMain`, `get_platform_shim`; DXGI mocks (`ShimCreateDXGIFactory1`, `ShimEnumAdapters*`, `ShimGetDesc1`); D3DKMT mocks (`ShimEnumAdapters2`, `ShimQueryAdapterInfo`); registry shims (`ShimRegOpenKeyExA`, `ShimRegEnumValueA`); package APIs (`ShimGetPackagesByPackageFamily`, `ShimGetPackagePathByFullName`).
- **Dependencies:** Microsoft Detours, `cfgmgr32` APIs, DXGI/GDI32 entry points, wrapper utilities (`LibraryWrapper`, wide-char helpers). Runtime loads `gdi32.dll` and system `dxgi.dll`.
- **Integration role:** Gives tests full control over Windows-specific loader discovery paths (registry + GPU adapters + package mapping layers) without requiring real machine state.
- **Risks:** Multiple TODO/unimplemented shims return failure (CM_* functions, `ShimRegQueryValueExA` stub), so tests relying on those code paths may be incomplete or misleading. Duplicate `DetourAttach` for `REAL_CM_Get_Device_ID_ListW` appears redundant. `ShimRegCloseKey` calls `exit(-1)` on invalid key, which is harsh and can hide root cause.
- **Study notes:** This file is the Windows behavioral backbone for framework tests; correctness hinges on parity between mocked API semantics and real Windows contract (buffer sizing, status codes, null-termination rules).

