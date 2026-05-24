# Research: sources/gaming/wine/dlls/compstui/compstui_main.c

Source group: `group-018551-509fcdeb87df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/compstui/Makefile.in`
- Purpose: Builds Wine’s `compstui.dll` module and import library `compstui`.
- Important configuration:
  - `MODULE = compstui.dll`
  - `IMPORTLIB = compstui`
  - `IMPORTS = comctl32 user32` (UI/property-sheet dependencies)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL when available)
  - Sources: `compstui.rc`, `compstui_main.c`
- Dependencies: Wine build system + Win32 UI libs (`comctl32`, `user32`).
- Integration role: Declares how this DLL plugs into Wine’s DLL ecosystem and links runtime UI dependencies.
- Risks:
  - `--prefer-native` can shift behavior toward host/native implementation, which may hide or bypass Wine-side behavior during runtime.
- Study notes:
  - This file establishes build/runtime policy; implementation completeness is in `compstui_main.c`.

## `sources/gaming/wine/dlls/compstui/compstui.rc`
- Purpose: Defines localized UI strings used by Common Property Sheet UI.
- Important symbols/configuration:
  - Includes `ddk/compstui.h` for resource IDs.
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`
  - String IDs include `IDS_CPSUI_PROPERTIES`, `IDS_CPSUI_OPTIONS`, duplex/simplex labels, color/monochrome labels, copy count.
- Dependencies: Win32 resource compiler, `windows.h`, `ddk/compstui.h`.
- Integration role: Supplies captions/text loaded at runtime (for example sheet title suffixes in `create_property_sheetW`).
- Risks:
  - Typo-like resource key `IDS_CPSUI_COLOR_APPERANCE` is preserved as-is; could reflect upstream ABI/resource naming and should not be “fixed” casually.
- Study notes:
  - Runtime title construction in C code depends on `IDS_CPSUI_OPTIONS`, `IDS_CPSUI_DEFAULT`, `IDS_CPSUI_PROPERTIES`.

## `sources/gaming/wine/dlls/compstui/compstui.spec`
- Purpose: Declares exported stdcall entry points for the DLL ABI.
- Important symbols:
  - `CommonPropertySheetUIA`
  - `CommonPropertySheetUIW`
  - `GetCPSUIUserData`
  - `SetCPSUIUserData`
- Dependencies: Wine spec/loader export mechanism.
- Integration role: External callers (printer/UI drivers) bind through these exports.
- Risks:
  - Export presence does not imply full behavior; implementation status varies (notably ANSI/user-data APIs are stubs in C file).
- Study notes:
  - Cross-checking this file with `compstui_main.c` quickly reveals API coverage gaps.

## `sources/gaming/wine/dlls/compstui/compstui_main.c`
- Purpose: Core implementation of Common Property Sheets UI flow in Wine.
- Important symbols/configuration:
  - Handle system:
    - `HANDLE_FIRST = 0x43440001`
    - static handle table `handles[0x1000]` with types: propsheet, page, callback-func.
    - allocation/free via `alloc_handle`, `free_handle`, guarded partly by `handles_cs`.
  - Core structs:
    - `propsheet` with `pages[100]` and callback function list.
    - `propsheetpage` stores `HPROPSHEETPAGE` and original `DLGPROC`.
    - `propsheetfunc` stores nested `PFNPROPSHEETUI` callback state.
  - Callback engine:
    - `cps_callback` handles selected `CPSFUNC_*` operations.
    - Supported adds: existing `HPROPSHEETPAGE`, nested callback funcs, ANSI/WIDE page creation.
    - Many `CPSFUNC_*` values are unimplemented (`FIXME` + return 0).
  - Dialog/sheet creation:
    - `create_prop_dlg` drives lifecycle reasons: `BEFORE_INIT`, `INIT`, `GET_INFO_HEADER`, `DESTROY`.
    - `create_property_sheetW` builds `PROPSHEETHEADERW`, loads default strings/icons, calls `PropertySheetW`.
  - Exported API status:
    - `CommonPropertySheetUIW`: implemented path.
    - `CommonPropertySheetUIA`: stub returns `CPSUI_CANCEL`.
    - `GetCPSUIUserData`: stub returns `0`.
    - `SetCPSUIUserData`: stub returns `TRUE`.
- Dependencies:
  - Win32 APIs: `PropertySheetW`, `CreatePropertySheetPageA/W`, `SetWindowLongPtrA/W`, `LoadStringW`.
  - Wine internals: `wine/debug.h`, `wine/list.h`.
  - DDK interface: `ddk/compstui.h`.
- Integration role:
  - Acts as compatibility layer for printer/property-sheet providers using COMPSTUI callback protocol; orchestrates page collection and lifecycle callbacks.
- Risks:
  - Feature completeness: many callback functions unimplemented; callers using those paths may fail silently or degrade.
  - Capacity limits: max 4096 internal handles, max 100 pages.
  - Partial ANSI support: top-level ANSI API is not implemented even though ANSI page add path exists internally.
  - Concurrency sensitivity: handle type checks/data access are not consistently locked across all read paths.
  - Resource/icon behavior incomplete for some icon ID ranges (`FIXME` path).
- Study notes:
  - Key call path: `CommonPropertySheetUIW` -> `create_prop_dlg` -> callbacks populate pages via `cps_callback` -> `create_property_sheetW` -> destroy callbacks/cleanup.
  - Good targets for future research: implement missing `CPSFUNC_*`, wire true ANSI entrypoint, and verify thread-safety expectations for handle table access.

