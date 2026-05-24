# Research: sources/gaming/wine/dlls/ddrawex/ddrawex_private.h

Source group: `group-018729-6fef826deaa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddrawex/Makefile.in`
- **Purpose:** Build recipe for `ddrawex.dll` in Wine.
- **Important symbols/config:** `MODULE=ddrawex.dll`, `VER_PRODUCTVERSION=5,3,0,900`, sources are `ddraw.c`, `ddrawex.idl`, `main.c`, `surface.c`.
- **Dependencies:** Links against `dxguid`, `uuid`, `ddraw`, `ole32`, `advapi32`.
- **Integration role:** Defines this DLL as a COM/DirectDraw extension layer over core `ddraw`.
- **Risks:** Version/import drift can silently break registration/runtime if imports or source list diverge.
- **Study notes:** Start here to see module boundaries and external DLL contracts.

## `sources/gaming/wine/dlls/ddrawex/ddraw.c`
- **Purpose:** Implements `IDirectDraw`/`IDirectDraw2`/`IDirectDraw3`/`IDirectDraw4` wrapper object (`struct ddrawex`) forwarding to inner `IDirectDraw4`.
- **Important symbols/config:**
  - `ddrawex*_vtbl` tables unify behavior across interface versions.
  - `ddrawex_factory_CreateDirectDraw()` creates wrapper, inner object, and cooperative level.
  - `DDSD_to_DDSD2()` / `DDSD2_to_DDSD()` perform descriptor thunking between API generations.
  - `dd_get_inner()` exposes inner `IDirectDraw4` when object is a ddrawex wrapper.
  - Special handling in `CreateSurface()` for combined `DDSCAPS_VIDEOMEMORY|DDSCAPS_SYSTEMMEMORY` to emulate permanent-DC behavior.
- **Dependencies:** Heavy reliance on core `ddraw.dll` methods; surface wrapping via `dds_get_outer()` and `prepare_permanent_dc()` from `surface.c`; COM GUID/IID checks from DirectX headers.
- **Integration role:** Core adapter layer that preserves older DirectDraw interface contracts while using modernized internal object (`IDirectDraw4`) and ddrawex surface wrappers.
- **Risks:**
  - Multiple `FIXME` paths: aggregation (`outer_unknown`), duplicate-surface wrapping, partial interface coverage.
  - Legacy thunk paths can be fragile (descriptor and callback conversion correctness).
  - Some calls assume wrapped objects (mixed wrapped/unwrapped surface pointers may cause behavior gaps).
- **Study notes:** Focus on wrapper lifecycle (`AddRef/Release`), descriptor conversion helpers, and callback thunking (`Enum*` methods).

## `sources/gaming/wine/dlls/ddrawex/ddrawex.idl`
- **Purpose:** Declares COM coclass metadata for `DirectDrawFactory`.
- **Important symbols/config:** `uuid(4fd2a832-86c8-11d0-8fca-00c04fd9189d)`, `threading(both)`, interface `IDirectDrawFactory`.
- **Dependencies:** MIDL/typelib generation and COM registration flow.
- **Integration role:** Supplies COM identity used by `DllGetClassObject` and class factory logic in `main.c`.
- **Risks:** UUID mismatch with header/runtime code would break activation.
- **Study notes:** Cross-check GUID consistency with `ddrawex_private.h`.

## `sources/gaming/wine/dlls/ddrawex/ddrawex.spec`
- **Purpose:** Wine export spec for COM entrypoints.
- **Important symbols/config:** Private exports `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Dependencies:** Wine loader/export mechanism and COM infrastructure.
- **Integration role:** Connects runtime loader to class-factory and registration functions.
- **Risks:** Missing/incorrect export decoration can make COM server undiscoverable.
- **Study notes:** Pairs directly with implementation in `main.c` and registry script machinery elsewhere.

## `sources/gaming/wine/dlls/ddrawex/ddrawex_private.h`
- **Purpose:** Internal contract for ddrawex interfaces, GUIDs, wrapper structs, and helper APIs.
- **Important symbols/config:**
  - `CLSID_DirectDrawFactory`, `IID_IDirectDrawFactory`.
  - `IDirectDrawFactory` interface declaration including `CreateDirectDraw` and `_DirectDrawEnumerate`.
  - Wrapper structs: `struct ddrawex` and `struct ddrawex_surface`.
  - `IID_DDrawexPriv` alias (uses `IID_IDirectDrawSurface4`) for private-data tagging.
  - Helper prototypes: `dd_get_outer`, `dd_get_inner`, `dds_get_outer`, `prepare_permanent_dc`.
- **Dependencies:** DirectDraw headers, COM macros/types, surface and core wrapper implementations.
- **Integration role:** Shared ABI/glue across `main.c`, `ddraw.c`, and `surface.c`.
- **Risks:** Private GUID strategy depends on app/private-data behavior; collision or misuse is explicitly noted by runtime warnings.
- **Study notes:** Treat this as the map of object model and cross-file ownership.

## `sources/gaming/wine/dlls/ddrawex/main.c`
- **Purpose:** COM server front door: class factory implementation and `DllGetClassObject`.
- **Important symbols/config:**
  - `struct ddrawex_class_factory` with `pfnCreateInstance`.
  - `struct ddrawex_factory` implementing `IDirectDrawFactory`.
  - `ddrawex_factory_create()` rejects aggregation and returns requested interface.
  - `ddrawex_factory_DirectDrawEnumerate()` is stubbed (`E_FAIL`).
- **Dependencies:** COM (`IClassFactory`, `IUnknown`), GUIDs from `ddrawex_private.h`, creation path in `ddraw.c`.
- **Integration role:** Instantiates the `IDirectDrawFactory` COM object that clients use to create wrapped DirectDraw instances.
- **Risks:**
  - `_DirectDrawEnumerate` not implemented.
  - `LockServer` stub may affect edge COM hosting expectations.
- **Study notes:** Useful for understanding activation path before entering rendering/surface wrapper logic.

## `sources/gaming/wine/dlls/ddrawex/surface.c`
- **Purpose:** Implements `IDirectDrawSurface3` and `IDirectDrawSurface4` wrappers (`struct ddrawex_surface`) with forwarding and behavior fixes.
- **Important symbols/config:**
  - `ddrawex_surface3_vtbl` / `ddrawex_surface4_vtbl`.
  - `dds_get_outer()` caches wrapper pointer in inner surface private data (`IID_DDrawexPriv`).
  - `prepare_permanent_dc()` enables ddrawex “permanent DC” semantics.
  - `unsafe_impl_from_IDirectDrawSurface{3,4}` validates wrapper ownership by vtable identity.
  - Descriptor thunking and enum callback thunking preserve API compatibility.
- **Dependencies:** Core `ddraw` surface APIs, conversion helpers from `ddraw.c`, private-data API for wrapper lookup.
- **Integration role:** Critical glue ensuring all returned surfaces remain wrapped, preserving ddrawex behavior differences (notably GetDC/ReleaseDC + lock interactions).
- **Risks:**
  - Several methods are stubs (`GetDDInterface`) or partially implemented (`FIXME` for gamma/texture/device interfaces).
  - Wrapper assumptions via `unsafe_impl_*` can fail when mixed with non-ddrawex surface pointers.
  - Private-data-based wrapper discovery can be fragile if applications manipulate same tag.
- **Study notes:** Key file for correctness; trace reference ownership and callback thunk paths first, then permanent-DC behavior.

