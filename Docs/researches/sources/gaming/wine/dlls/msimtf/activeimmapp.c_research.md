# Research: sources/gaming/wine/dlls/msimtf/activeimmapp.c

Source group: `group-019112-a7c1d4492c68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msimtf/Makefile.in`
- **Purpose:** Build recipe for `msimtf.dll` (Wine’s ActiveIMM/TSF bridge-side DLL).
- **Important config/symbols:**
  - `MODULE = msimtf.dll`
  - `IMPORTS = uuid imm32` (COM GUID helpers + IMM32 API surface)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - `SOURCES = activeimmapp.c main.c msimtf.idl`
- **Dependencies:** Wine build system, `uuid`, `imm32`, generated COM registration/artifacts from IDL.
- **Integration role:** Wires together COM class factory (`main.c`), interface implementation (`activeimmapp.c`), and coclass metadata (`msimtf.idl`) into one DLL.
- **Risks:** `--prefer-native` can hide Wine implementation gaps during runtime by deferring to host-native behavior, making regressions harder to detect.
- **Study notes:** Check how `msimtf.idl` output contributes to registration and whether all coclasses declared there are backed by class factory paths.

## `sources/gaming/wine/dlls/msimtf/activeimmapp.c`
- **Purpose:** Implements `IActiveIMMApp` and `IActiveIMMMessagePumpOwner` COM objects as wrappers around IMM APIs.
- **Important symbols/configuration:**
  - `ActiveIMMApp` struct embeds two interfaces + `refCount`.
  - `ActiveIMMApp_Constructor` allocates object, assigns both vtables.
  - `ActiveIMMAppVtbl` contains broad IMM forwarding surface.
  - `ActiveIMMMessagePumpOwnerVtbl` mostly stubs (`E_NOTIMPL`).
  - Uses `WINE_DEFAULT_DEBUG_CHANNEL(msimtf)` with `TRACE/FIXME/WARN`.
- **Dependencies:** `dimm.h` interface definitions, `imm.h` Win32 IMM APIs, Win32 heap/interlocked functions.
- **Integration role:** Core runtime behavior for COM `CActiveIMM` class; most methods are thin adapters from COM calls to `Imm*` functions.
- **Risks / correctness gaps:**
  - Multiple methods are stubs (`EnumRegisterWord*`, `GetCodePageA`, `GetLangId`, `EnumInputContext`, message pump owner methods).
  - Possible success/failure inversion in `ConfigureIMEA/W` (`rc` true currently maps to `E_FAIL`).
  - `GetCandidateListCountW` calls `ImmGetCandidateListCountA` (ANSI call in W path).
  - Some methods return raw BOOL/LRESULT as `HRESULT` (`GetOpenStatus`, `IsIME`, `IsUIMessage*`), risking COM contract mismatch.
  - Many wrappers return `S_OK` without translating error conditions beyond output value conventions.
- **Study notes:** Prioritize method-by-method HRESULT conformance audit versus native behavior; add focused tests for A/W parity and stubbed paths used by IME-heavy apps.

## `sources/gaming/wine/dlls/msimtf/main.c`
- **Purpose:** DLL COM entrypoint/class-factory implementation (`DllGetClassObject`) for `msimtf`.
- **Important symbols/configuration:**
  - `ClassFactory` struct with constructor function pointer `cf`.
  - `ClassFactory_CreateInstance` delegates to constructor then `QueryInterface`.
  - `DllGetClassObject` only recognizes `CLSID_CActiveIMM` and binds it to `ActiveIMMApp_Constructor`.
- **Dependencies:** COM/OLE headers (`ole2.h`, `rpcproxy.h`), `dimm.h` CLSID/IID definitions.
- **Integration role:** Connects COM activation to the ActiveIMM object implementation.
- **Risks:**
  - `AddRef/Release` are non-refcounted constants (common for static factory, but nonstandard-looking).
  - Unknown CLSIDs log `FIXME` and fail with `CLASS_E_CLASSNOTAVAILABLE`; this matters because IDL declares extra coclasses.
- **Study notes:** Verify whether `CActiveIMMAppEx` / `CActiveIMMAppEx_Trident` should be activatable here or intentionally registry-only placeholders.

## `sources/gaming/wine/dlls/msimtf/msimtf.idl`
- **Purpose:** Declares COM coclasses for msimtf and registration metadata.
- **Important symbols/configuration:**
  - `#pragma makedep register` (build-time registration dependency hook).
  - Coclasses:
    - `CActiveIMM` (`uuid 4955dd33-b159-11d0-8fcf-00aa006bcc59`)
    - `CActiveIMMAppEx` (`uuid c1ee01f2-b3b6-4a6a-9ddd-e988c088ec82`)
    - `CActiveIMMAppEx_Trident` (`uuid 50d5107a-d278-4871-8989-f4ceaaf59cfc`)
  - All marked `threading(apartment)` and expose `IActiveIMMApp`.
- **Dependencies:** MIDL/Wine IDL toolchain, `IActiveIMMApp` interface from included platform headers.
- **Integration role:** Defines COM class identities and apartment threading model expected by clients.
- **Risks:** Declared coclasses may not all be backed by `DllGetClassObject` paths, leading to activation mismatch for some CLSIDs.
- **Study notes:** Cross-check generated registry entries and activation coverage against `main.c`.

## `sources/gaming/wine/dlls/msimtf/msimtf.spec`
- **Purpose:** Export table for DLL entrypoints and additional API symbols.
- **Important symbols/configuration:**
  - Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
  - Stub exports: `MsimtfIsGuidMapEnable`, `MsimtfIsWindowFiltered`.
- **Dependencies:** Wine loader/spec mechanism; COM server registration flow.
- **Integration role:** Makes COM loader-visible entrypoints available and advertises additional msimtf APIs (currently stubbed).
- **Risks:** Stubbed public-ish functions can break applications expecting real filtering/guid-map behavior.
- **Study notes:** Trace who imports `MsimtfIsGuidMapEnable` / `MsimtfIsWindowFiltered`; prioritize implementation if used by target game/app stack.

