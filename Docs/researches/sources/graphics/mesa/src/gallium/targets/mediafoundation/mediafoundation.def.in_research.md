# Research: sources/graphics/mesa/src/gallium/targets/mediafoundation/mediafoundation.def.in

Source group: `group-021228-8d97bee29a63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/dllmain.cpp`
- **Purpose:** COM/WinRT DLL entrypoint and registration logic for a DX12 hardware Media Foundation Transform (HMFT) encoder DLL (H.264/H.265/AV1 selected at build time).
- **Important symbols/config:**
  - Compile-time codec switch: `MFT_CODEC_H264ENC` / `MFT_CODEC_H265ENC` / `MFT_CODEC_AV1ENC`.
  - Per-codec globals: `g_pMFTFriendlyName`, `CLSID_CDX12EncoderHMFT`.
  - COM exports: `DllGetActivationFactory`, `DllGetClassObject`, `DllCanUnloadNow`, `DllMain`, `DllRegisterServer`, `DllUnregisterServer`.
  - Registration helpers: `RegisterMFT`, `UnregisterMFT`, `WriteClassToRegistry`, `RemoveClassFromRegistry`.
  - Uses `rgInputInfo`/`rgOutputInfo` (declared elsewhere) when calling `MFTRegister`.
- **Dependencies:** WRL (`Module<InProc>`), Media Foundation (`MFCreateAttributes`, `MFTRegister`), Win32 registry APIs, GUID helpers, WPP tracing (`WppInit/WppClean`), and frontend headers (`hmft_entrypoints.h`, `macros.h`).
- **Integration role:** Bridges Gallium’s Media Foundation frontend into a Windows-loadable COM DLL and registers/unregisters it as a hardware async video encoder MFT.
- **Risks:**
  - `DllRegisterServer` appears to invert `GetModuleFileName` success handling (`0 == ... ? S_OK : HRESULT_FROM_WIN32(GetLastError())`), which likely misreports success/failure.
  - Registry write path treats existing mismatched `InprocServer32` value as failure before overwrite; behavior is non-obvious and error-prone.
  - Requires admin-level registry writes under `HKCR\CLSID`; deployment/permission-sensitive.
  - `BUILD_FOR_MSDK` disables registration (`E_FAIL`), so packaging mode strongly affects behavior.
- **Study notes:** Check definitions of `rgInputInfo`, `rgOutputInfo`, codec-specific `mf_codecs_cpp_args`, and WPP setup to understand full runtime capabilities and logging.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/dx12enchmft.def`
- **Purpose:** Windows module-definition export list for the HMFT DLL.
- **Important symbols/config:** Exports `DllGetActivationFactory`, `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` as `PRIVATE`.
- **Dependencies:** Must match implemented symbols in `dllmain.cpp` and linker expectations.
- **Integration role:** Controls the exact exported ABI for COM/registration entrypoints.
- **Risks:** Drift between this static `.def` and actual code can break COM loading/registration.
- **Study notes:** Compare with generated `mediafoundation.def` flow in Meson to confirm why static `.def` is preferred.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/mediafoundation.def.in`
- **Purpose:** Template for generated `.def` exports, with placeholders for decorated names and optional COM exports.
- **Important symbols/config:** `@MFInit@`, `@MFDestroy@`, `@DllGetActivationFactory@`, `@DllGetClassObject@`, `@DllCanUnloadNow@`.
- **Dependencies:** Meson `configure_file` + `custom_target` pipeline to substitute and generate final `.def`.
- **Integration role:** Intended cross-toolchain export control (especially stdcall decoration like `@4`).
- **Risks:** In current build file, `vs_module_defs` uses `dx12enchmft.def` instead; this template path may be stale/unused.
- **Study notes:** Verify if any non-Windows or alternate toolchain still consumes this generated file.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/mediafoundation.rc.in`
- **Purpose:** Version/resource script template embedded into DLL.
- **Important symbols/config:** `@VER_*@` placeholders and string metadata (`CompanyName`, `FileDescription`, `ProductVersion`, etc.).
- **Dependencies:** Windows RC toolchain (`rc`) and Meson `configure_file` + `windows.compile_resources`.
- **Integration role:** Produces per-codec resource object linked into each HMFT DLL for file/product metadata.
- **Risks:** Hardcoded locale/codepage block (`040904b0`) may be narrow for localization expectations.
- **Study notes:** Confirm metadata strings match final DLL names and packaging requirements.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/mediafoundation.sym`
- **Purpose:** ELF/GNU ld version script for symbol visibility restriction.
- **Important symbols/config:** Exposes only `MFInit_*_*` and `MFDestroy_*_*`; everything else local.
- **Dependencies:** Enabled only when `with_ld_version_script` in Meson.
- **Integration role:** Non-Windows symbol hygiene to avoid over-exporting internals.
- **Risks:** Pattern-based exports can break if function naming/signature mangling changes.
- **Study notes:** Confirm produced shared objects on non-Windows still export the expected init/destroy symbols.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/meson.build`
- **Purpose:** Build orchestration for Media Foundation Gallium HMFT DLLs and optional tests across configured codecs.
- **Important symbols/config:**
  - Finds `dxcore` and `rc`; sets link libs (`runtimeobject.lib`, `mfplat.lib`, `mfuuid.lib`, `d3d12.lib`, `dxgi.lib`).
  - Conditional linker script support via `with_ld_version_script`.
  - Iterates `mft_codecs`; names DLLs `ms<codec>hmft` (+ `_store` option).
  - Generates RC per codec with version `1.0.9.0`.
  - Builds shared library from `target.c` + `dllmain.cpp`, `cpp_std=c++20`, `link_whole : [mediafoundation_st[codec]]`.
  - Uses static `vs_module_defs : 'dx12enchmft.def'` (generated `mediafoundation.def` is currently commented out).
  - Optional gtest binaries when `with_gallium_mediafoundation_test`.
- **Dependencies:** Gallium libs/winsys libs, D3D12 driver, mesa util, dxheaders, and codec-specific static pieces (`mediafoundation_st`).
- **Integration role:** Central wiring between Gallium internals and Windows COM/MF distribution artifacts.
- **Risks:**
  - Potential dead path: generated `mediafoundation.def` not actually linked.
  - Version fields are hardcoded; easy to drift from release/versioning policy.
  - Broad `link_whole` may increase binary size and surface area.
- **Study notes:** Inspect `mf_codecs_cpp_args`, `mediafoundation_st`, and `with_gallium_mediafoundation_test` definitions upstream for feature/test matrix.

### `sources/graphics/mesa/src/gallium/targets/mediafoundation/target.c`
- **Purpose:** Minimal target anchor source for this Gallium target.
- **Important symbols/config:** Only includes `target-helpers/sw_helper.h`; no local definitions.
- **Dependencies:** Relies on helper header side effects/macros and linked objects for real functionality.
- **Integration role:** Likely satisfies target build conventions for Gallium target modules.
- **Risks:** Easy to misread as unused; functional behavior is indirect through linked components.
- **Study notes:** Follow `sw_helper.h` and linked `mediafoundation_st[codec]` to find actual init paths and driver hooks.

