# Research: sources/base-system/curl/projects/Windows/tmpl/libcurl.vcxproj.filters

Source group: `group-001364-c62dbaf53fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/projects/Windows/tmpl/libcurl.vcxproj`

**Purpose**
- MSBuild/Visual Studio template for building `libcurl` on Windows across a large config matrix: `DLL` vs `LIB`, `Debug` vs `Release`, TLS backends (`OpenSSL` or Windows SSPI/SChannel), optional `WinIDN`, optional `libssh2`, and both `Win32`/`x64`.
- It is a **template**, not a final project: placeholders like `$TOOLSVER`, `$PLATFORMTOOLSET`, `$SUBDIR`, and token blocks (`CURL_LIB_*`) are intended for preprocessing/generation.

**Important symbols/configuration**
- Global identity: `ProjectGuid`, `RootNamespace=libcurl`.
- Build type pivot: `<ConfigurationType>` switches between `DynamicLibrary` and `StaticLibrary`.
- Compile feature flags:
  - Common: `BUILDING_LIBCURL`, `USE_IPV6`
  - Static builds: `CURL_STATICLIB`
  - TLS/auth variants: `USE_OPENSSL`, `USE_WINDOWS_SSPI`, `USE_SCHANNEL`
  - Optional features: `USE_WIN32_IDN`, `USE_LIBSSH2`
  - Build mode: `_DEBUG`/`DEBUGBUILD` vs `NDEBUG`
- Output layout:
  - `OutDir`/`IntDir` routed under `build\Win32` or `build\Win64` with `$SUBDIR\$(Configuration)`.
  - Debug target naming adds `d` suffix via `TargetName`.
- Dependency-specific include/lib search paths point to sibling trees (notably `..\..\..\..\..\openssl\...` and `..\..\..\..\..\libssh2\...`).
- System link libs vary by backend:
  - Base: `ws2_32.lib`, `iphlpapi.lib`, `wldap32.lib`
  - TLS/crypto on Windows/OpenSSL: `secur32.lib`, `bcrypt.lib`, `crypt32.lib`
  - WinIDN: adds `normaliz.lib`
  - OpenSSL: `libcrypto.lib`, `libssl.lib`
  - libssh2: `libssh2.lib` / `libssh2d.lib` (debug)

**Dependencies**
- Visual C++ MSBuild toolchain (`Microsoft.Cpp.*` imports).
- Local user property sheets (`$(UserRootDir)\Microsoft.Cpp.$(Platform).user.props`).
- External libraries expected in sibling directories: OpenSSL and libssh2 builds/headers.
- Source-file lists are injected through placeholders:
  - `CURL_LIB_C_FILES`, `CURL_LIB_CURLX_C_FILES`, `CURL_LIB_VAUTH_C_FILES`, `CURL_LIB_VQUIC_C_FILES`, `CURL_LIB_VSSH_C_FILES`, `CURL_LIB_VTLS_C_FILES` (and matching header/resource sets).

**Integration role**
- Central Windows build template for `libcurl`; likely consumed by a generator script that substitutes placeholders and expands file lists.
- Encodes policy for all supported Windows feature combinations in one canonical definition.

**Risks**
- High duplication across many condition blocks increases drift risk (one config can silently diverge).
- Relative path assumptions to OpenSSL/libssh2 are brittle for non-standard workspace layouts.
- Runtime library choice is fixed (`MultiThreadedDLL`/`MultiThreadedDebugDLL`), which may mismatch consumers expecting static CRT.
- `LinkIncremental=false` for many DLL configs may slow iterative debug workflows.
- Template placeholders must be substituted correctly; unresolved tokens will break project load/build.

**Study notes**
- Treat config names as feature contracts; compare by `PreprocessorDefinitions` + `AdditionalDependencies`.
- When diagnosing build issues, first verify selected `Configuration|Platform` and resolved external library directories.
- If modifying features, update both compile definitions and linker deps consistently across DLL/LIB and Debug/Release variants.

## `sources/base-system/curl/projects/Windows/tmpl/libcurl.vcxproj.filters`

**Purpose**
- Visual Studio UI filter template for organizing project files into virtual folders.

**Important symbols/configuration**
- Defines three filters with GUIDs:
  - `Source Files` (`*.c`)
  - `Header Files` (`*.h`)
  - `Resource Files` (`*.rc`)
- `ToolsVersion="4.0"` and MSBuild XML namespace for VS project metadata.

**Dependencies**
- Depends on the generated `.vcxproj` file containing actual `ClCompile`, `ClInclude`, and resource items; this file only defines filter categories.

**Integration role**
- Companion file to `libcurl.vcxproj`; improves solution explorer structure only (no compile/link behavior).

**Risks**
- No explicit per-file filter mappings are shown here; if generator does not emit mappings elsewhere, files may appear ungrouped.
- Primarily cosmetic, but missing/incorrect filters can reduce maintainability for Windows contributors.

**Study notes**
- Keep filter names/extensions aligned with generated item types if new source categories are introduced.
- Functional build changes belong in `.vcxproj`, not in `.filters`.

