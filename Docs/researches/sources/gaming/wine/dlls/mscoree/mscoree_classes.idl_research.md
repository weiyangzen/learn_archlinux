# Research: sources/gaming/wine/dlls/mscoree/mscoree_classes.idl

Source group: `group-019058-b3a9ec65cba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mscoree/Makefile.in`
- **Purpose**: Build recipe for `mscoree.dll` in Wine.
- **Important symbols/config**:
  - `MODULE = mscoree.dll`
  - `IMPORTS = dbghelp uuid shell32 advapi32 ole32 oleaut32 shlwapi`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native module behavior in loader scenarios)
  - `SOURCES` lists core runtime host/debug/config/metadata units.
  - `metahost_EXTRADEFS` injects `INSTALL_DATADIR`.
- **Dependencies**: Wine build system + imported Win32/COM DLLs.
- **Integration role**: Declares which implementation units and link imports form the CLR shim.
- **Risks**: Build/link behavior can change subtly with `prefer-native`; `INSTALL_DATADIR` correctness affects Mono discovery paths.
- **Study notes**: Start here to map module composition and where runtime path logic comes from.

## `sources/gaming/wine/dlls/mscoree/assembly.c`
- **Purpose**: Minimal PE/CLR metadata reader for managed assemblies.
- **Important symbols/config**:
  - `ASSEMBLY` state (mapped file/module pointers, PE headers, COR header, metadata header).
  - `assembly_create`, `assembly_from_hmodule`, `assembly_release`.
  - Query helpers: `assembly_get_runtime_version`, `assembly_get_vtable_fixups`, `assembly_get_native_entrypoint`.
- **Dependencies**: `ImageNtHeader`, `ImageRvaToVa`, COR20 header layout (`corhdr.h`), Wine memory/handle lifecycle.
- **Integration role**: Used by metahost/version probing and runtimehost vtable fixup/native entrypoint flow.
- **Risks**:
  - Metadata parsing is lightweight; limited validation.
  - `Version` points into mapped source data, so lifetime tied to assembly object.
- **Study notes**: Key bridge between raw PE and higher-level runtime-selection/fixup logic.

## `sources/gaming/wine/dlls/mscoree/config.c`
- **Purpose**: Parse `.config` XML for runtime policy (`supportedRuntime`, `probing privatePath`, startup flags).
- **Important symbols/config**:
  - SAX state machine (`enum parse_state`, `ConfigFileHandler_startElement/endElement`).
  - `parsed_config_file` population (`supported_runtimes` list, `private_path`).
  - `CreateConfigStream` wraps file as COM `IStream`.
- **Dependencies**: `msxml2` SAX (`ISAXXMLReader`), COM init, Wine list utilities.
- **Integration role**: Feeds runtime selection (`get_runtime_info`) and assembly private probing path in Mono preload hook.
- **Risks**:
  - Multiple unimplemented attributes/options (`sku`, `useLegacyV2RuntimeActivationPolicy`).
  - `parse_config()` always returns `S_OK` even if parser operations fail (error masking).
- **Study notes**: Validate behavior around malformed XML and missing attributes; this file strongly influences binding behavior.

## `sources/gaming/wine/dlls/mscoree/cordebug.c`
- **Purpose**: Partial implementation of `ICorDebug` and `ICorDebugProcess`.
- **Important symbols/config**:
  - `CorDebug_Create`, `CorDebug_CreateProcess`, process list tracking.
  - `DebugProcess` object wraps duplicated process/thread handles.
  - `CorDebug_SetManagedHandler` requires `ICorDebugManagedCallback2`.
- **Dependencies**: COM interfaces from `cordebug.h`, Win32 process APIs.
- **Integration role**: Exposed via `CLSID_CLRDebuggingLegacy` from runtime host.
- **Risks**:
  - Large surface is stubbed (`E_NOTIMPL`), including enumeration/inspection APIs.
  - Process lifecycle correctness depends on explicit terminate/release paths.
- **Study notes**: Treat as compatibility layer, not full debugger; check caller expectations carefully.

## `sources/gaming/wine/dlls/mscoree/corruntimehost.c`
- **Purpose**: Runtime host implementation (`ICorRuntimeHost` + `ICLRRuntimeHost`) and managed execution entrypoints (`_CorExeMain`, `_CorDllMain`), plus vtable fixups.
- **Important symbols/config**:
  - Domain/runtime helpers: `RuntimeHost_GetDefaultDomain`, `RuntimeHost_Invoke`, `RuntimeHost_AddDomain`.
  - Execution: `CLRRuntimeHost_ExecuteInDefaultAppDomain`, `_CorExeMain`.
  - COM activation helper: `create_monodata`.
  - Vtable fixup infra: `FixupVTable*`, arch-specific thunk templates, `GetTokenForVTableEntry`.
- **Dependencies**: Mono embedding API, assembly parser, config parser, registry/activation context APIs.
- **Integration role**: Core runtime bridge from CLR shim APIs into Mono runtime and managed code activation.
- **Risks**:
  - Heavy reliance on partial/stubbed host APIs.
  - Vtable fixup uses executable heap/thunks and asserts hard on failure.
  - Global `private_path` set-once semantics can conflict in unusual flows.
- **Study notes**: Most critical runtime path; read alongside `metahost.c` for startup/load sequencing.

## `sources/gaming/wine/dlls/mscoree/metadata.c`
- **Purpose**: Skeleton `IMetaDataDispenserEx`.
- **Important symbols/config**:
  - `MetaDataDispenser_CreateInstance`.
  - `IMetaDataDispenserEx` vtable methods mostly `E_NOTIMPL`.
- **Dependencies**: COM only; no real metadata backend.
- **Integration role**: Satisfies class/interface creation (`CLSID_CorMetaDataDispenser*`) but not functionality.
- **Risks**: Consumers expecting real metadata read/write APIs will fail at runtime.
- **Study notes**: Compatibility placeholder; verify actual caller uses before relying on it.

## `sources/gaming/wine/dlls/mscoree/metahost.c`
- **Purpose**: `ICLRMetaHost`, `ICLRRuntimeInfo`, runtime discovery/loading, Mono bootstrap, assembly preload policy.
- **Important symbols/config**:
  - Static runtime table (`v1.0.3705`, `v1.1.4322`, `v2.0.50727`, `v4.0.30319`).
  - `load_mono`, `get_mono_path*`, `get_root_domain`.
  - `get_runtime_info` policy engine (config + exe metadata + upgrade flags).
  - Assembly override system: `WINE_MONO_OVERRIDES`, registry overrides, GAC/private/MonoGAC flags.
- **Dependencies**: Registry, activation/env, Fusion, Mono dynamic exports.
- **Integration role**: Central decision point for which runtime to expose and how assembly resolution behaves.
- **Risks**:
  - Global state (`mono_handle`, runtime cache, overrides) with process-wide impact.
  - Several interface methods still stubbed.
  - Runtime selection logic has legacy/native-compat nuances that can surprise callers.
- **Study notes**: This is the policy/control-plane file; essential for debugging runtime mismatch or load failures.

## `sources/gaming/wine/dlls/mscoree/mscoree.spec`
- **Purpose**: Export table contract for `mscoree.dll`.
- **Important symbols/config**:
  - Declares stdcall/stub/private exports and ordinals.
  - Maps implemented APIs (`CLRCreateInstance`, `CorBindToRuntime*`, `_CorExeMain`, etc.) vs stubbed ones.
- **Dependencies**: Wine PE export mechanism.
- **Integration role**: ABI surface consumed by applications and installers.
- **Risks**: Stubbed exports may satisfy load-time linkage but fail behaviorally at runtime.
- **Study notes**: Use this to quickly assess API completeness and entrypoint naming/visibility.

## `sources/gaming/wine/dlls/mscoree/mscoree_classes.idl`
- **Purpose**: COM class registration metadata for CLR host/dispenser coclasses.
- **Important symbols/config**:
  - Coclasses and CLSIDs: `ICLRRuntimeHost`, `CLRRuntimeHost`, `CorMetaDataDispenser`, `CorMetaDataDispenserRuntime`, `CorRuntimeHost`.
  - `#pragma makedep register` indicates registration artifacts generation.
- **Dependencies**: IDL/typelib and registration toolchain.
- **Integration role**: Connects COM activation (`DllGetClassObject`) to expected CLSIDs/progids.
- **Risks**: Mismatch between registered class identity and implemented behavior (many methods stubbed elsewhere).
- **Study notes**: Cross-check CLSIDs with `RuntimeHost_GetInterface` and `create_monodata`.

## `sources/gaming/wine/dlls/mscoree/mscoree_main.c`
- **Purpose**: Main DLL entry + exported CLR shim APIs + class factory + install/support helpers.
- **Important symbols/config**:
  - Entry/lifecycle: `DllMain`, TLS print buffering, `runtimehost_init/uninit`.
  - Runtime binding APIs: `CorBindToRuntime*`, `GetRequestedRuntimeInfo`, `GetCORVersion/SystemDirectory`, `CLRCreateInstance`.
  - COM class factory: `DllGetClassObject` -> `create_monodata`.
  - Mono support installer flow (`install_wine_mono`, MSI checks).
- **Dependencies**: Metahost/runtimehost/metadata modules, registry, MSI, COM, Wine debug channels.
- **Integration role**: User-facing API gateway and process attach/detach coordinator.
- **Risks**:
  - Many exported APIs are stubs/semi-stubs.
  - `GetRequestedRuntimeInfo` rewrites first char of returned version from requested input (quirky compatibility behavior).
  - Installer path has many environment/registry assumptions.
- **Study notes**: Best top-level file for API flow tracing before diving into metahost/runtimehost internals.

## `sources/gaming/wine/dlls/mscoree/mscoree_private.h`
- **Purpose**: Internal shared declarations across mscoree implementation units.
- **Important symbols/config**:
  - Core structs: `CLRRuntimeInfo`, `RuntimeHost`, `CorDebug`, config parsing structs.
  - Mono API function-pointer declarations.
  - Constants/flags: `WINE_MONO_VERSION`, preload flags, `MonoAotMode`.
  - Internal function contracts (`get_runtime_info`, host constructors, assembly helpers).
- **Dependencies**: Wine headers + Mono embedding types.
- **Integration role**: Defines module boundaries and global shared state (`private_path`, `is_mono_started`).
- **Risks**:
  - Global mutable state and broad extern surface increase coupling.
  - ABI assumptions around Mono exports and type layouts must remain consistent.
- **Study notes**: Use as architecture index; maps who owns runtime selection, hosting, debugging, and assembly parsing.

