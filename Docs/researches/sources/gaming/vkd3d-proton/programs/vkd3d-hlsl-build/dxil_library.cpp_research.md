# Research: sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/dxil_library.cpp

Source group: `group-018341-dc2f497669c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/dxbc_library.cpp`
- **Purpose**: Runtime wrapper around `d3dcompiler_47.dll` for compiling HLSL to DXBC and stripping non-essential metadata.
- **Important symbols/config**:
  - `d3dcompiler_library::d3dcompiler_library()` loads DLL and resolves `D3DCompile` / `D3DStripShader`.
  - `compile(...)` maps fxc-like args (`-O*`, `-Ges`, `-WX`, etc.) via `argument_map` to `D3DCOMPILE_*` flags.
  - Always enables `D3DCOMPILE_ENABLE_UNBOUNDED_DESCRIPTOR_TABLES`; defaults to `D3DCOMPILE_OPTIMIZATION_LEVEL3` unless user provided optimization controls.
  - Post-process uses `D3DCOMPILER_STRIP_REFLECTION_DATA | D3DCOMPILER_STRIP_DEBUG_INFO`.
- **Dependencies**: Win32 loader APIs (`LoadLibraryA`, `GetProcAddress`, `FreeLibrary`), D3DCompiler COM blobs (`ID3DBlob`), `<d3dcompiler.h>`.
- **Integration role**: Provides DXBC path for SM5-era targets in the toolchain used by `main.cpp` (`work_item::compile`).
- **Risks**:
  - Unknown argument hard-fails compile early.
  - Assumes `d3dcompiler_47.dll` exists on runtime system.
  - Mixed narrow/wide stderr usage (`std::wcerr` with char buffer cast) may be encoding-fragile.
- **Study notes**: Flag handling is opinionated (forces unbounded descriptors and strips metadata), so output parity vs external `fxc` may differ in edge cases.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/dxbc_library.h`
- **Purpose**: Declares DXBC compiler wrapper class and dynamic function pointer types.
- **Important symbols/config**:
  - `pfn_d3d_compile`, `pfn_d3d_strip_shader_proc` typedefs mirror D3DCompiler exports.
  - `class d3dcompiler_library` with deleted copy/assign and `compile(...) const`.
  - State: `HMODULE m_d3dcompiler`, proc pointers.
- **Dependencies**: `<d3dcompiler.h>`, Windows types (`HMODULE`, calling convention macros), STL vectors/wstrings.
- **Integration role**: Public interface consumed by `main.cpp` and implemented in `dxbc_library.cpp`.
- **Risks**: Lifetime correctness depends on ctor successfully initializing proc pointers; callers must handle `false` from `compile`.
- **Study notes**: Minimal API surface; all policy (arg validation/flags/stripping) lives in `.cpp`.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/dxil_library.cpp`
- **Purpose**: Runtime wrapper around `dxcompiler.dll` (DXC) for compiling HLSL to DXIL object blobs.
- **Important symbols/config**:
  - Global singleton: `dxc_library dxc_library::instance;`
  - Loads `DxcCreateInstance` dynamically; per-call creates `IDxcUtils`, `IDxcCompiler3`, include handler.
  - Adds size-minimizing defaults: `-Qstrip_debug`, `-Qstrip_reflect`, then appends caller arguments.
  - Uses `BuildArguments(...)`, `Compile(...)`, then explicit `GetStatus(...)` check (required for DXC).
  - Extracts `DXC_OUT_OBJECT` on success; prints `DXC_OUT_ERRORS` on failure.
- **Dependencies**: `dxcompiler.dll`, DXC COM interfaces from `vkd3d_dxcapi.h`, Win32 dynamic loading.
- **Integration role**: DXIL backend for SM6+ targets; called from `main.cpp` when parsed profile major version >= 6.
- **Risks**:
  - Runtime dependency on `dxcompiler.dll`.
  - Assumes source encoding as `DXC_CP_UTF8` for raw byte input.
  - Comment notes objects are “not thread-safe”; code mitigates by creating per-call instances.
- **Study notes**: Error-path handling is careful but nested; good place to inspect if diagnostics look incomplete in CI logs.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/dxil_library.h`
- **Purpose**: Declares DXC wrapper class API and shared singleton.
- **Important symbols/config**:
  - `class dxc_library` with static `instance`, deleted copy/assign, `compile(...) const`.
  - Internal members: `HMODULE m_dxcompiler`, `DxcCreateInstanceProc m_dxc_create_instance`.
- **Dependencies**: `<vkd3d_dxcapi.h>`, STL vector/wstring, Windows module handle types.
- **Integration role**: Header contract for DXIL compile implementation used by `main.cpp`.
- **Risks**: Singleton/global init order can be sensitive across translation units (though simple here).
- **Study notes**: API parallels DXBC wrapper shape, easing backend switching in caller logic.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/main.cpp`
- **Purpose**: CLI tool that scans `.hlsl` files, infers compile targets/options from filenames, compiles to DXIL/DXBC, and emits C headers containing shader byte arrays and `D3D12_SHADER_BYTECODE`.
- **Important symbols/config**:
  - `shader_profile::parse(...)`: validates `*_M_m` profile token and classifies DXIL (`M>=6`) vs DXBC.
  - `shader_profile::add_argument(...)`: converts dot-delimited option token into argument vector (space-splitting supported).
  - `work_item::parse(...)`: filename protocol parser; supports up to 2 profiles; binds options to last seen profile.
  - `work_item::needs_update()`: incremental build by `last_write_time`.
  - `work_item::compile(...)`: reads source, compiles each profile (`main` entrypoint fixed), emits header via `emit_binary(...)`.
  - `thread_manager`: queue + worker threads up to `hardware_concurrency`; shared `compiler_instances`.
  - CLI: `-a` rebuild all, `-t <dir>` target dir, optional input dir, default output `input/headers`.
- **Dependencies**: C++ STL threading/filesystem/IO, local `dxbc_library` and `dxil_library`.
- **Integration role**: Orchestrator tying file discovery, compile backend selection, incremental build logic, and header generation into one executable.
- **Risks**:
  - Filename-driven configuration is strict; malformed names/options cause hard errors.
  - `from_wide_string` is lossy (char cast), acceptable only for ASCII-ish paths.
  - `create_directory` is non-recursive; nested output paths may fail.
  - Shared compiler wrappers across threads rely on backend call safety; DXC path mitigates by per-call COM instances.
- **Study notes**: Naming convention is core contract (`name.profile[.opts].profile[.opts].hlsl`); understanding this is key before changing build input layout.

## `sources/gaming/vkd3d-proton/programs/vkd3d-hlsl-build/meson.build`
- **Purpose**: Meson target definition for building the `vkd3d-hlsl-build` utility.
- **Important symbols/config**:
  - Source set: `dxbc_library.cpp`, `dxil_library.cpp`, `main.cpp`.
  - Non-MSVC adds `-Wno-cast-function-type` (needed due to `GetProcAddress` function pointer casts).
  - Build gated to Windows: `if vkd3d_platform == 'windows'` then `executable('vkd3d-hlsl-build', ...)`.
- **Dependencies**: Uses project-level vars (`vkd3d_is_msvc`, `vkd3d_platform`, `vkd3d_header_files`, `vkd3d_private_includes`).
- **Integration role**: Ensures tool is only produced where runtime DLL/compiler APIs make sense (Windows).
- **Risks**: Non-Windows environments won’t build this helper, so cross-platform automation must not assume binary availability.
- **Study notes**: Warning suppression suggests intentional ABI cast pattern; avoid “fixing” without reworking dynamic loader typedef strategy.

