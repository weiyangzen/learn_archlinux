# Research: sources/gaming/wine/dlls/windows.security.authentication.onlineid/windows.security.authentication.onlineid.spec

Source group: `group-019689-b4f88df01359`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/Makefile.in`
- **Purpose:** Build definition for `windows.security.authentication.onlineid.dll`.
- **Important symbols/configuration:** `MODULE`, `IMPORTS = combase`, `SOURCES` list (`authenticator.c`, `classes.idl`, `main.c`, `ticket.c`).
- **Dependencies:** COM base runtime (`combase`) and generated WinRT artifacts from `classes.idl`.
- **Integration role:** Wires all implementation units into one Wine DLL matching the WinRT namespace.
- **Risks:** If `classes.idl` generation or source list drifts from implemented runtime classes, activation failures appear at runtime.
- **Study notes:** This file confirms scope: only two runtime classes are currently intended (`OnlineIdSystemAuthenticator`, `OnlineIdServiceTicketRequest`).

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/authenticator.c`
- **Purpose:** Implements activation/static surface for `OnlineIdSystemAuthenticator` plus a minimal `IOnlineIdSystemAuthenticatorForUser` object.
- **Important symbols/configuration:**  
  - `struct authenticator_statics` (dual-interface factory object).  
  - `factory_vtbl` for `IActivationFactory`.  
  - `DEFINE_IINSPECTABLE(authenticator_statics, ...)` to expose `IOnlineIdSystemAuthenticatorStatics`.  
  - `authenticator_statics_get_Default()` creates heap `struct authenticator`.  
  - Global `IActivationFactory *authenticator_factory`.
- **Dependencies:** `private.h` WinRT interface declarations, Wine debug logging, COM refcounting (`InterlockedIncrement/Decrement`), allocator (`calloc/free`).
- **Integration role:** Supplies factory queried by `DllGetActivationFactory`; allows callers to obtain a default authenticator-for-user object.
- **Risks:** Most WinRT contract methods are `E_NOTIMPL` (`GetTicketAsync`, app ID/user accessors, `GetForUser`, and many `IInspectable` methods), so real authentication flows are non-functional.
- **Study notes:** Lifetime model is split: static factory is process-lifetime-ish; per-call authenticator instances are heap-owned and freed at refcount zero.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/classes.idl`
- **Purpose:** Declares WinRT runtime classes exported by this DLL.
- **Important symbols/configuration:** `#pragma makedep register`, `#pragma winrt ns_prefix`, namespace `Windows.Security.Authentication.OnlineId` with runtime classes `OnlineIdSystemAuthenticator` and `OnlineIdServiceTicketRequest`.
- **Dependencies:** Imports `windows.security.authentication.onlineid.idl`.
- **Integration role:** Drives generated metadata/registration used by activation and header generation.
- **Risks:** Declared classes exceed actual implementation depth (many stubs), creating API-surface/behavior mismatch.
- **Study notes:** This file is the authoritative class list that `DllGetActivationFactory` should map.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/main.c`
- **Purpose:** DLL entrypoints for COM/WinRT activation.
- **Important symbols/configuration:**  
  - `DllGetClassObject()` always returns `CLASS_E_CLASSNOTAVAILABLE` (COM class object path unused/unimplemented).  
  - `DllGetActivationFactory()` maps runtime class names to `authenticator_factory` and `ticket_factory`.
- **Dependencies:** `initguid.h`, `private.h`, WinRT string API (`WindowsGetStringRawBuffer`), runtime-class constants from generated headers.
- **Integration role:** Central dispatcher from runtime class string to concrete factory object.
- **Risks:** No parameter validation for `factory` (and implicit assumptions about `classid`), and unknown class names silently fall through to `CLASS_E_CLASSNOTAVAILABLE`; can surface as activation failures.
- **Study notes:** This is the key integration seam tying IDL-declared class IDs to C factory globals.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/private.h`
- **Purpose:** Internal shared header for this DLL.
- **Important symbols/configuration:**  
  - Includes core Win32/WinRT headers and generated OnlineId interfaces.  
  - Declares extern globals `authenticator_factory`, `ticket_factory`.  
  - Defines `DEFINE_IINSPECTABLE_` / `DEFINE_IINSPECTABLE` helper macros that delegate interface methods to a chosen base `IInspectable`.
- **Dependencies:** Windows headers (`windef.h`, `winbase.h`, `winstring.h`), WinRT activation/foundation/system/onlineid headers.
- **Integration role:** Reduces boilerplate for secondary interfaces implemented by factory structs.
- **Risks:** Macro-based delegation can hide ownership/interface-casting mistakes; correctness depends on consistent struct layout and `expr` target.
- **Study notes:** Understanding these macros is important for reading both `authenticator.c` and `ticket.c` quickly.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/ticket.c`
- **Purpose:** Implements activation/static factory surface for `OnlineIdServiceTicketRequest`.
- **Important symbols/configuration:**  
  - `struct ticket_request_factory_statics` (activation + `IOnlineIdServiceTicketRequestFactory`).  
  - `factory_vtbl`, `ticket_request_factory_statics_vtbl`.  
  - `DEFINE_IINSPECTABLE(ticket_request_factory_statics, ...)`.  
  - Global `IActivationFactory *ticket_factory`.
- **Dependencies:** Same internal WinRT/COM infrastructure as authenticator path.
- **Integration role:** Provides factory object resolved by `DllGetActivationFactory` for ticket request runtime class.
- **Risks:** Creation APIs (`CreateOnlineIdServiceTicketRequest*`) are stubs (`E_NOTIMPL`), so no actual request object can be produced; also limited QI support may reduce compatibility.
- **Study notes:** Unlike authenticator default path, this file does not instantiate any concrete request object yet.

### `sources/gaming/wine/dlls/windows.security.authentication.onlineid/windows.security.authentication.onlineid.spec`
- **Purpose:** Wine export specification for this DLL.
- **Important symbols/configuration:** Private stdcall exports: `DllCanUnloadNow`, `DllGetActivationFactory`, `DllGetClassObject`.
- **Dependencies:** Wine loader/export mechanism.
- **Integration role:** Exposes activation entrypoints to Wine runtime while marking them private.
- **Risks:** `DllCanUnloadNow` is exported here but not shown in provided sources; implementation must exist elsewhere or link will fail.
- **Study notes:** Confirms this DLL follows Wine’s WinRT activation pattern via `DllGetActivationFactory` rather than classic COM class factories.

