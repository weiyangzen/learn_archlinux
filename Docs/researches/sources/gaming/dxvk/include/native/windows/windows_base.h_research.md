# Research: sources/gaming/dxvk/include/native/windows/windows_base.h

Source group: `group-017791-c95b2b0633d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/include/native/windows/oaidl.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Satisfies include paths for code that expects `oaidl.h` to exist.
- Risks: Any consumer expecting real OLE Automation declarations will fail at compile time or later include resolution.
- Study notes: Treat as intentional placeholder, not a functional Windows SDK replacement.

## `sources/gaming/dxvk/include/native/windows/objbase.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Include-compatibility shim for COM base header name.
- Risks: Missing COM/ObjectBase APIs if referenced by dependent code.
- Study notes: Confirms this tree provides selective minimal Win32 surface only.

## `sources/gaming/dxvk/include/native/windows/ocidl.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Placeholder for OLE Control interfaces header.
- Risks: Code requiring `ocidl` interfaces/types cannot be satisfied here.
- Study notes: Presence likely avoids hard include errors in paths that do not use those symbols.

## `sources/gaming/dxvk/include/native/windows/ole2.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Placeholder for OLE2 include compatibility.
- Risks: Real OLE functions/macros are absent.
- Study notes: Indicates deliberate scope reduction for non-Windows/native builds.

## `sources/gaming/dxvk/include/native/windows/poppack.h`
- Purpose: Restores previous structure packing state via `#pragma pack(pop)`.
- Important symbols/config: Guarded out for `lint` and `RC_INVOKED`.
- Dependencies: Must pair with prior `#pragma pack(push, ...)` (for example `pshpack4.h`).
- Integration role: ABI/layout control helper mirroring Windows SDK/Mingw header pattern.
- Risks: Unbalanced push/pop across includes can corrupt struct layout assumptions globally.
- Study notes: Public-domain mingw-w64 compatibility utility; tiny but ABI-critical.

## `sources/gaming/dxvk/include/native/windows/pshpack4.h`
- Purpose: Pushes packing alignment to 4 bytes via `#pragma pack(push,4)`.
- Important symbols/config: Disabled under `lint` and `RC_INVOKED`.
- Dependencies: Should be later matched by `poppack.h`.
- Integration role: Enforces Windows-compatible 4-byte packing where required.
- Risks: If not popped, downstream type layouts may silently diverge.
- Study notes: Used for deterministic binary layout in C/C++ interop structs.

## `sources/gaming/dxvk/include/native/windows/rpc.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Placeholder for RPC header include compatibility.
- Risks: Missing RPC declarations if actually needed.
- Study notes: Another deliberate no-op include shim.

## `sources/gaming/dxvk/include/native/windows/rpcndr.h`
- Purpose: Stub header; only `#pragma once`.
- Important symbols/config: None.
- Dependencies: None.
- Integration role: Placeholder for RPC NDR include compatibility.
- Risks: Any marshal/NDR-dependent code will not compile against this shim alone.
- Study notes: Confirms minimal strategy: provide filenames first, APIs only when required.

## `sources/gaming/dxvk/include/native/windows/unknwn.h`
- Purpose: Defines core COM `IUnknown` interface and IID helpers for C and C++.
- Important symbols/config: `IID_IUnknown`, `IUnknown` methods (`QueryInterface`, `AddRef`, `Release`), C vtable form, `IUnknown_AddRef/Release` macros, `DECLARE_UUIDOF_HELPER`, `IID_PPV_ARGS`.
- Dependencies: Includes `windows_base.h` for `HRESULT`, `ULONG`, `GUID`, `REFIID`, interface macros, and `__uuidof` machinery.
- Integration role: Foundational COM abstraction used by higher-level DXGI/D3D-style interfaces.
- Risks: `IID_PPV_ARGS` uses C++ `decltype`/lambda pattern and assumes COM pointer typing; misuse can produce hard-to-read template/type errors. This is a simplified compatibility implementation, not full SDK behavior.
- Study notes: Critical file in this group; it bridges C/C++ COM usage patterns in a compact form.

## `sources/gaming/dxvk/include/native/windows/windows.h`
- Purpose: Aggregator header for this minimal Windows layer.
- Important symbols/config: Includes only `windows_base.h` and `unknwn.h`.
- Dependencies: Directly depends on those two internal headers.
- Integration role: Entry point for consumers needing base Win32 typedefs + COM `IUnknown`.
- Risks: Developers may expect full `<windows.h>` breadth; this file intentionally exposes only a narrow subset.
- Study notes: Good first include in this shim tree; functionality is intentionally constrained.

## `sources/gaming/dxvk/include/native/windows/windows_base.h`
- Purpose: Provides a compact Win32/COM compatibility foundation: primitive typedefs, handles, structs, GUID/UUID helpers, HRESULT/status constants, interface macros, and utility macros.
- Important symbols/config:  
  `INT/LONG/HRESULT`, string/pointer aliases, `GUID/IID/REFIID`, `DEFINE_GUID`, `DECLARE_UUIDOF_HELPER`, COM interface declaration macros, `FAILED/SUCCEEDED`, `S_OK` and common `E_*` codes, many `DXGI_*`/`D3D11_*` HRESULT values, packing/ABI-related type aliases, `DEFINE_ENUM_FLAG_OPERATORS`.
- Dependencies: Standard C/C++ headers (`<cstdint>/<cstring>` or `<stdint.h>/<string.h>/<wchar.h>`); no direct external SDK dependency.
- Integration role: Core portability layer enabling DXVK code to compile without full native Windows headers, especially in cross-platform toolchains.
- Risks:  
  Macro-heavy API surface can conflict with other headers (`interface`, calling convention macros, boolean/constants).  
  Partial/inexact Windows emulation may diverge from official SDK in edge cases.  
  ABI-sensitive definitions (GUID layout, pointer-sized types, packing interactions) must remain consistent with target expectations.
- Study notes: This is the key contract header in the set; changes here have wide blast radius across all native Windows shim consumers.

