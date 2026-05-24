# Research: sources/gaming/wine/dlls/msident/msident_classes.idl

Source group: `group-019109-ec6f8e46ef7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msident/Makefile.in`
- **Purpose:** Build definition for `msident.dll` in Wine.
- **Important config/symbols:** `MODULE = msident.dll`; `SOURCES` includes `msident.c` and `msident_classes.idl`; `EXTRADLLFLAGS = -Wb,--prefer-native`.
- **Dependencies:** Wine build system (`winebuild`/make rules), IDL compilation pipeline for class registration metadata.
- **Integration role:** Wires C COM implementation + class IDL into one DLL artifact and marks it as native-preferred at load time.
- **Risks:** `--prefer-native` can hide Wine behavior during testing if a native `msident.dll` is available; behavior differences may appear across environments.
- **Study notes:** Confirm how `--prefer-native` is resolved in your runtime setup before debugging this module.

## `sources/gaming/wine/dlls/msident/msident.c`
- **Purpose:** Minimal COM server for `CLSID_UserIdentityManager` with mostly stubbed identity-management behavior.
- **Important symbols/configuration:** `EnumUserIdentity` object + `IEnumUserIdentityVtbl`; `UserIdentityManager` singleton + `IUserIdentityManagerVtbl`; class factory `UserIdentityManagerCF`; `DllGetClassObject` dispatches only `CLSID_UserIdentityManager`.
- **Dependencies:** Windows/COM ABI (`IUnknown`, `IClassFactory`, `IUserIdentityManager`, `IEnumUserIdentity`), GUIDs from `msident.h`/`initguid.h`, Wine debug macros (`WINE_DEFAULT_DEBUG_CHANNEL(msident)`), allocator/free (`malloc`, `free`).
- **Integration role:** Provides enough COM surface for apps that instantiate/query the identity manager, but not real identity functionality.
- **Risks:** Most methods return `E_NOTIMPL`; `Logon` returns `E_USER_CANCELLED`; `EnumIdentities` always yields empty count (`GetCount` sets `0`); `CreateInstance` ignores `outer` (no explicit aggregation handling); static manager uses non-owning fixed refcounts (`AddRef` returns `2`, `Release` returns `1`), so lifetime semantics are intentionally nonstandard.
- **Study notes:** If app compatibility issues appear, first trace calls to `EnumIdentities`, `Logon`, and `GetIdentityByCookie`; these are current functional gaps.

## `sources/gaming/wine/dlls/msident/msident.spec`
- **Purpose:** Export table declaration for the DLL.
- **Important symbols/configuration:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; comments note register/unregister are not exported by native.
- **Dependencies:** Wine spec/winebuild export generation.
- **Integration role:** Controls what entry points Wine exposes for this module to COM/runtime infrastructure.
- **Risks:** In this snippet, only `DllGetClassObject` is visibly implemented in `msident.c`; unresolved behavior for other exports depends on generated/default handling.
- **Study notes:** Validate generated stubs/linked implementations for `DllCanUnloadNow` and registration exports when auditing runtime behavior.

## `sources/gaming/wine/dlls/msident/msident_classes.idl`
- **Purpose:** Declares COM coclass metadata for registration/build.
- **Important symbols/configuration:** `#pragma makedep register`; coclass `UserIdentityManager`; UUID `a9ae6c91-1d1b-11d2-b21a-00c04fa357fa`; `threading(both)`; helpstring `"LW Identities"`.
- **Dependencies:** Wine IDL toolchain and registry script generation path.
- **Integration role:** Supplies class identity and threading model metadata used by COM activation/registration flow.
- **Risks:** Threading model says both, but implementation is largely stub/singleton-based; functional completeness, not threading, is the main practical limitation here.
- **Study notes:** Cross-check UUID against `CLSID_UserIdentityManager` consumers and registry output generated from this IDL.

