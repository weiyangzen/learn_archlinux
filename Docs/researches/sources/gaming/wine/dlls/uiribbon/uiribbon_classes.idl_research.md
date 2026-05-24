# Research: sources/gaming/wine/dlls/uiribbon/uiribbon_classes.idl

Source group: `group-019528-496d288c6eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/uiribbon/Makefile.in`
- **Purpose:** Build recipe for Wine’s `uiribbon.dll` module.
- **Important symbols/configuration:**  
  - `MODULE = uiribbon.dll`  
  - `IMPORTS = uuid ole32` (links COM/GUID and OLE runtime deps)  
  - `SOURCES = main.c uiribbon.c uiribbon_classes.idl`
- **Dependencies:** Wine build system + imported DLL interfaces (`uuid`, `ole32`).
- **Integration role:** Declares this DLL as a COM-style component with class factory/object implementation plus class registration metadata from IDL.
- **Risks:** Minimal at this layer; correctness depends on exported entry points and COM implementation in C files.
- **Study notes:** Good entry point to see module composition and external linkage expectations.

## `sources/gaming/wine/dlls/uiribbon/main.c`
- **Purpose:** Implements DLL-side COM class factory and `DllGetClassObject`.
- **Important symbols/configuration:**  
  - `IClassFactoryImpl` with `ref` and `pfnCreateInstance`.  
  - `object_creation[]` maps `CLSID_UIRibbonFramework -> UIRibbonFrameworkImpl_Create`.  
  - `DllGetClassObject()` validates requested interface (`IID_IClassFactory`/`IID_IUnknown`), resolves CLSID, allocates factory.
- **Dependencies:** Win32/COM headers, `uiribbon_private.h`, Wine debug infra, heap/interlocked APIs.
- **Integration role:** Core activation path for clients calling `CoCreateInstance` on `CLSID_UIRibbonFramework`.
- **Risks:**  
  - `IClassFactory::LockServer` is stubbed (`S_OK` without lock accounting).  
  - No visible aggregation enforcement in `CreateInstance` path (`pOuter` passed through; object create function decides behavior).  
  - Error paths are basic; behavior is intentionally minimal.
- **Study notes:** This file defines what CLSIDs are actually supported; expanding functionality starts with `object_creation[]`.

## `sources/gaming/wine/dlls/uiribbon/uiribbon.c`
- **Purpose:** Implements `IUIFramework` object skeleton (`UIRibbonFrameworkImpl`).
- **Important symbols/configuration:**  
  - COM vtable `IUIFramework_Vtbl`.  
  - `UIRibbonFrameworkImpl_Create()` allocates/initializes object (`ref=1`).  
  - `QueryInterface` supports only `IID_IUnknown` and `IID_IUIFramework`.
- **Dependencies:** `uiribbon_private.h`, Wine debug/log macros, Win32 heap/interlocked primitives.
- **Integration role:** Concrete COM object instantiated by class factory; represents Ribbon framework runtime surface.
- **Risks:**  
  - All functional `IUIFramework` methods currently return `E_NOTIMPL` (`Initialize`, `LoadUI`, command property APIs, invalidation, modes, etc.).  
  - Practically non-functional for real Ribbon apps beyond object creation/QI/refcount.
- **Study notes:** This is a scaffold; future implementation work is concentrated in the stubbed `IUIFramework` methods.

## `sources/gaming/wine/dlls/uiribbon/uiribbon.spec`
- **Purpose:** Declares DLL exports for Wine loader/ABI.
- **Important symbols/configuration:** Private stdcall exports:  
  - `DllCanUnloadNow`  
  - `DllGetClassObject`  
  - `DllRegisterServer`  
  - `DllUnregisterServer`
- **Dependencies:** Exported function implementations may be in this or shared Wine infrastructure (not shown in provided chunk).
- **Integration role:** Makes the module discoverable/usable as a COM server.
- **Risks:** If corresponding implementations are missing or stubbed, registration/unload semantics may be incomplete.
- **Study notes:** Cross-check these exports against actual symbol definitions elsewhere in the module tree when validating runtime behavior.

## `sources/gaming/wine/dlls/uiribbon/uiribbon_classes.idl`
- **Purpose:** Class registration IDL unit for Ribbon COM classes.
- **Important symbols/configuration:**  
  - `#pragma makedep register` signals registration-related generation in Wine build flow.  
  - Includes `uiribbon.idl`.
- **Dependencies:** `uiribbon.idl` (not included here) for interface/class declarations.
- **Integration role:** Feeds build-time generation of registration/type metadata used by COM registration/export paths.
- **Risks:** Real class/interface coverage depends entirely on `uiribbon.idl` contents.
- **Study notes:** This file is thin; meaningful schema details are in included IDL.

## `sources/gaming/wine/dlls/uiribbon/uiribbon_private.h`
- **Purpose:** Internal shared declarations for `uiribbon` implementation files.
- **Important symbols/configuration:**  
  - `UIRibbonFrameworkImpl` struct (`IUIFramework_iface`, `LONG ref`).  
  - Factory function prototype: `UIRibbonFrameworkImpl_Create(IUnknown *pUnkOuter, void **ppObj)`.
- **Dependencies:** Public `uiribbon.h` for `IUIFramework` definitions.
- **Integration role:** Contract between class factory code (`main.c`) and object implementation (`uiribbon.c`).
- **Risks:** Struct currently holds only refcount/interface; any future stateful Ribbon behavior will require extending this layout carefully.
- **Study notes:** Central place to track internal object shape changes as implementation matures.

