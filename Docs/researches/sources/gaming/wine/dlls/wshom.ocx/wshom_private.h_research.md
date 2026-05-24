# Research: sources/gaming/wine/dlls/wshom.ocx/wshom_private.h

Source group: `group-019846-d47fa95b8f4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wshom.ocx/Makefile.in`
- **Purpose:** Build recipe for Wine’s `wshom.ocx` module (Windows Script Host Object Model COM server).
- **Important symbols/config:**  
  - `MODULE = wshom.ocx`  
  - `IMPORTS = uuid oleaut32 ole32 shell32 user32 advapi32 scrrun`  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native DLL when available)  
  - `SOURCES = network.c shell.c wshom.idl wshom.rc wshom_main.c`
- **Dependencies:** COM/OLE, shell APIs, registry/security APIs, `scrrun` text stream support.
- **Integration role:** Declares compilation/link inputs that tie IDL/type library, COM factories, shell/network object implementations, and registry resource together.
- **Risks:** `--prefer-native` can mask Wine implementation gaps during runtime/testing.
- **Study notes:** Start here to see module boundaries and which source files are authoritative.

## `sources/gaming/wine/dlls/wshom.ocx/network.c`
- **Purpose:** Implements `IWshNetwork2` COM object (`WScript.Network`) behavior.
- **Important symbols/config:**  
  - Singleton static object: `static IWshNetwork2 WshNetwork2` with static vtable.  
  - Factory: `WshNetworkFactory_CreateInstance()` delegates to `QueryInterface`.  
  - Implemented getters: `get_UserDomain` (`USERDOMAIN` env), `get_UserName` (`GetUserNameW`), `get_ComputerName` (`GetComputerNameW`).
- **Dependencies:** `wshom_private.h` (`get_typeinfo`, `get_env_var`), COM `ITypeInfo` dispatch plumbing, Win32 user/computer name APIs.
- **Integration role:** Provides one of two class factories exposed by `DllGetClassObject` (`CLSID_WshNetwork` path).
- **Risks:**  
  - `AddRef/Release` return constants (non-owning singleton), unlike normal refcounted COM objects.  
  - Many methods are stubs (`E_NOTIMPL`) for drive/printer mapping and enumeration.  
  - Error/behavior compatibility with native WSH incomplete.
- **Study notes:** Good file to map implemented vs unimplemented `IWshNetwork2` surface quickly.

## `sources/gaming/wine/dlls/wshom.ocx/shell.c`
- **Purpose:** Main implementation of `IWshShell3` (`WScript.Shell`) plus helper COM objects: `IWshExec`, `IWshEnvironment`, `IWshCollection`, `IWshShortcut`.
- **Important symbols/config:**  
  - Static shell singleton: `WshShellImpl WshShell3`.  
  - Per-instance refcounted types: `WshExecImpl`, `WshEnvironment`, `WshCollection`, `WshShortcut`.  
  - Core methods implemented: `Run`, `Popup`, `CreateShortcut`, `ExpandEnvironmentStrings`, `RegRead`, `RegWrite`, `Exec`, current directory get/put.  
  - Process piping path: `WshExec_create()` + `DoOpenPipeStream()` for stdin/stdout/stderr text streams.
- **Dependencies:** `shell32`/`user32` APIs, registry APIs, `IShellLinkW` + `IPersistFile`, COM typeinfo dispatch, `scrrun` text stream interface (`ITextStream`).
- **Integration role:** Primary automation surface backing script-host scenarios (shell launch, shortcut editing, registry access, process control).
- **Risks:**  
  - Multiple stubs: `RegDelete`, `LogEvent`, `AppActivate`, `SendKeys`, parts of `IWshShortcut`, `IWshEnvironment` mutation/enumeration, `IWshExec::ExitCode`.  
  - `split_command()` is simple quote-aware token split; edge cases in command parsing likely differ from native.  
  - `Popup` thread/timeout behavior depends on message/thread timing; compatibility nuances possible.  
  - Some methods assume non-null stream pointers when returning `StdIn/StdOut/StdErr`.
- **Study notes:** This is the highest-value compatibility file; compare method-by-method against native WSH docs/tests.

## `sources/gaming/wine/dlls/wshom.ocx/wshom.idl`
- **Purpose:** Defines COM type library `IWshRuntimeLibrary`, interfaces, enums, DISPIDs, and coclasses for WSH object model.
- **Important symbols/config:**  
  - Interfaces: `IWshShell`, `IWshShell2`, `IWshShell3`, `IWshNetwork`, `IWshNetwork2`, `IWshExec`, `IWshShortcut`, `IWshEnvironment`, `IWshCollection`, plus `ITextStream`/filesystem-related interfaces.  
  - Enums: `WshExecStatus`, `IOMode`, etc., used directly by implementation.  
  - Coclasses/CLSIDs/ProgIDs: `WScript.Shell(.1)`, `WScript.Network(.1)`, `WshExec`.
- **Dependencies:** Imports `oaidl.idl`, `stdole2.tlb`; drives generated headers/proxy/stubs/type info registration.
- **Integration role:** ABI contract for dispatch and vtable calls; `get_typeinfo()` in runtime depends on these GUIDs matching.
- **Risks:** IDL/interface drift from C implementation creates runtime dispatch mismatches or unimplemented DISPIDs.
- **Study notes:** Use as ground truth when auditing which DISPIDs/methods are stubbed vs implemented.

## `sources/gaming/wine/dlls/wshom.ocx/wshom.ocx.spec`
- **Purpose:** Wine export specification for DLL entry points.
- **Important symbols/config:** Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Implementations come from module C files / Wine infrastructure.
- **Integration role:** Defines external COM server contract and registration lifecycle.
- **Risks:** If declared exports diverge from implementation/registration resources, COM activation fails.
- **Study notes:** Small but critical linkage manifest for COM visibility.

## `sources/gaming/wine/dlls/wshom.ocx/wshom.rc`
- **Purpose:** Resource script embedding registration script.
- **Important symbols/config:** `1 WINE_REGISTRY wshom.rgs`.
- **Dependencies:** Wine resource compiler + `wshom.rgs`.
- **Integration role:** Binds registry metadata into the module for self-registration logic.
- **Risks:** Missing/incorrect RGS content causes class/category registration gaps.
- **Study notes:** Minimal wrapper; real registry semantics live in `wshom.rgs`.

## `sources/gaming/wine/dlls/wshom.ocx/wshom.rgs`
- **Purpose:** Registry script for COM category registration under `HKCR\CLSID`.
- **Important symbols/config:** Adds `Implemented Categories\{40fc6ed5-2438-11cf-a3db-080036f12502}` to four CLSIDs (shell/network legacy + newer IDs).
- **Dependencies:** Consumed by `WINE_REGISTRY` resource and register/unregister entry points.
- **Integration role:** Marks COM classes as implementing a specific category (automation/script-related compatibility marker).
- **Risks:** Script appears focused on categories only; full class/progid registration may rely on typelib/other mechanisms.
- **Study notes:** Validate at runtime whether ProgID/CLSID activation paths are fully covered beyond category keys.

## `sources/gaming/wine/dlls/wshom.ocx/wshom_main.c`
- **Purpose:** Module core: type library loading/cache, `IProvideClassInfo` helper, class factories, and DLL entry points.
- **Important symbols/config:**  
  - Global typelib cache: `typelib`, `typeinfos[LAST_tid]`.  
  - `tid_ids[]` maps internal enum (`tid_t`) to interface GUIDs used by dispatch code.  
  - Factory objects: `WshShellFactory`, `WshNetworkFactory`.  
  - `DllGetClassObject` handles `CLSID_WshShell` and `CLSID_WshNetwork`.
- **Dependencies:** OLE type library APIs (`LoadRegTypeLib`, `ITypeLib_GetTypeInfoOfGuid`), GUID definitions from generated headers, factory create functions in `shell.c`/`network.c`.
- **Integration role:** Shared runtime glue enabling `IDispatch`/`IProvideClassInfo` behavior for all objects.
- **Risks:**  
  - Typelib must be properly registered or many methods fail during dispatch/typeinfo lookup.  
  - Singleton/static factory behavior may hide lifecycle issues compared to native COM unloading expectations.
- **Study notes:** Central place to understand dispatch plumbing and CLSID routing.

## `sources/gaming/wine/dlls/wshom.ocx/wshom_private.h`
- **Purpose:** Internal header defining shared types/prototypes across `wshom.ocx` sources.
- **Important symbols/config:**  
  - `tid_t` enum (`IWshCollection_tid` ... `IWshNetwork2_tid`) for typeinfo cache indexing.  
  - `struct provideclassinfo` wrapping `IProvideClassInfo` delegation.  
  - Prototypes: `get_typeinfo`, `init_classinfo`, `get_env_var`, class factory creators.
- **Dependencies:** Win32/OLE headers (`windef.h`, `winbase.h`, `ole2.h`, `olectl.h`).
- **Integration role:** Contract tying module-private COM/typeinfo utilities together.
- **Risks:** `tid_t` and `tid_ids[]` (in `wshom_main.c`) must stay synchronized; mismatch breaks dispatch.
- **Study notes:** Read with `wshom_main.c` to understand how all interface implementations share typeinfo and class-info behavior.

