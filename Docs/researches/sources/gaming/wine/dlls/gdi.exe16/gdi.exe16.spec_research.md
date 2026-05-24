# Research: sources/gaming/wine/dlls/gdi.exe16/gdi.exe16.spec

Source group: `group-018841-01640ae6257e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdi.exe16/Makefile.in`
- **Purpose:** Build definition for Wine’s 16-bit `gdi.exe16` module.
- **Important symbols/configuration:** `MODULE = gdi.exe16`; `IMPORTS = user32 advapi32 gdi32 win32u`; `EXTRADLLFLAGS = -m16 -Wb,--main-module,gdi32.dll,--heap,65520`; product version `1,0,0,0`; sources are `bidi.c`, `env.c`, `gdi.c`, `metafile.c`, `printdrv.c`.
- **Dependencies:** Relies on modern 32-bit/NT-side graphics and user stacks (`gdi32`, `win32u`, `user32`) while exposing Win16 ABI.
- **Integration role:** Declares this DLL as a Win16 façade layered over `gdi32.dll`.
- **Risks:** Fixed tiny heap flag (`65520`) and Win16 mode (`-m16`) imply tight memory/ABI constraints.
- **Study notes:** This file is the quickest map of subsystem boundaries and where functionality is split.

## `sources/gaming/wine/dlls/gdi.exe16/bidi.c`
- **Purpose:** Win16 BiDi/Hebrew API surface (ordinals 530+), currently mostly placeholders.
- **Important symbols/configuration:** All exported functions log `FIXME` and return `0`; only `RawGetTextExtent16` has explicit typed args but is still stubbed.
- **Dependencies:** `wine/wingdi16.h`, core Win headers, Wine debug channel `gdi`.
- **Integration role:** Satisfies legacy export presence from `gdi.exe16.spec` so apps can link/call without missing symbol failures.
- **Risks:** Behavior is non-functional; callers may silently continue with incorrect layout/measurement.
- **Study notes:** If BiDi compatibility matters, this file is a high-priority implementation gap tied directly to spec ordinals 530, 531, 532, 536, etc.

## `sources/gaming/wine/dlls/gdi.exe16/env.c`
- **Purpose:** Implements Win16 printer “driver environment” storage (`SetEnvironment16`/`GetEnvironment16`) unrelated to process environment variables.
- **Important symbols/configuration:** Static `EnvTable[20]` of `{ATOM, HGLOBAL16}`; `GDI_GetNullPortAtom()` reads `[windows] nullport`; port names normalized by stripping trailing `:`.
- **Dependencies:** Atom APIs (`AddAtomA/FindAtomA`), profile APIs (`GetProfileStringA`), Win16 global memory APIs (`GlobalAlloc16/Lock16/Size16`).
- **Integration role:** Preserves legacy per-port DEVMODE persistence behavior expected by old printer driver flows.
- **Risks:** Hard cap of 20 entries; possible null-deref path in `SetEnvironment16` if atom exists but `SearchEnvTable(atom)` fails before `GlobalFree16(env->handle)`; no synchronization.
- **Study notes:** Null-port handling is non-obvious: for null-port, `lpdev` is treated as key material in atom lookup.

## `sources/gaming/wine/dlls/gdi.exe16/gdi.c`
- **Purpose:** Main Win16 GDI thunk layer: converts handles/types/callbacks and forwards most operations to Win32/NT GDI.
- **Important symbols/configuration:** `HGDIOBJ_16/32` handle casts; thunk machinery (`GDI_Thunks`, `GDI_MAX_THUNKS=32`, `GDI_Callback3216`) for `SetAbortProc`; global tracking lists (`saved_regions`, `saved_bitmaps`, `dib_segptr_list`); extensive struct conversion helpers (`LOGFONT16/W`, `ENUMLOGFONTEX`, metrics).
- **Dependencies:** `gdi32` APIs, low-level NTGDI (`ntgdi.h`), WOW bridge (`WOWCallback16Ex`, `MapSL/MapLS/UnMapLS`), selector management (`AllocSelectorArray16`, `SetSelectorBase`, `FreeSelector16`), Wine list/debug infra.
- **Integration role:** Core compatibility implementation for hundreds of ordinals in `gdi.exe16.spec`; this is the central Win16→Win32 graphics bridge used by drawing, font, region, bitmap, palette, path, and printing calls.
- **Risks:**  
  - Fixed thunk pool can exhaust (`Out of mmdrv-thunks`).  
  - Many APIs are stubs or “no longer supported” (`SetDCHook16`, `GetPath16`, `SetDCOrg16`, vis-region APIs, etc.).  
  - Multiple global/static objects are process-global and not thread-safe (`hPrimaryPalette`, static `HRGN` in `GetClipRgn16`/`InquireVisRgn16`).  
  - Some conversion/allocation paths are fragile (unchecked allocs in places, partial DIB handling in `GetObject16`, many legacy edge cases in `Escape16`).
- **Study notes:** For behavior debugging, start with `Escape16`, font enumeration callbacks, and lifecycle cleanup in `DeleteDC16`/`DeleteObject16`; they concentrate most non-trivial logic.

## `sources/gaming/wine/dlls/gdi.exe16/gdi.exe16.spec`
- **Purpose:** Win16 export table/ABI contract for `gdi.exe16` by ordinal, calling convention, and implementation binding.
- **Important symbols/configuration:** Massive ordinal map (1..1000+); `pascal` signatures with `-ret16`; many `stub` entries; Hebrew/BiDi ordinals 530+ mapped to `bidi.c`; aliases/legacy names (e.g., `RectVisibleOld`, `RectInRegionOld`, `SysDeleteObject` aliasing `DeleteObject16`).
- **Dependencies:** Coupled tightly to function names in `gdi.c`, `metafile.c`, `env.c`, `printdrv.c`, `bidi.c`.
- **Integration role:** Defines exactly what legacy Win16 applications can import and how stack/return width semantics are interpreted.
- **Risks:** Signature drift risk (spec vs implementation) is high due to breadth; numerous stubbed ordinals mean compatibility gaps despite symbol presence.
- **Study notes:** Treat this as authoritative for ABI coverage and as a checklist for unimplemented compatibility work.

## `sources/gaming/wine/dlls/gdi.exe16/metafile.c`
- **Purpose:** Win16 metafile compatibility layer, including 16↔32 metafile conversion and Win16 callback-based enumeration.
- **Important symbols/configuration:** `create_metafile16`/`create_metafile32`; header checks in `IsValidMetaFile16` (`METAFILE_MEMORY`, `METAFILE_DISK`, `MFVERSION=0x300`); identity-style `GetMetaFileBits16`/`SetMetaFileBits16`; callback loop in `EnumMetaFile16` using `WOWCallback16Ex`.
- **Dependencies:** Win16 global memory APIs, 32-bit metafile APIs (`GetMetaFileBitsEx`, `SetMetaFileBitsEx`, `PlayMetaFile`), WOW callback bridge.
- **Integration role:** Bridges legacy metafile handles/data layout to modern GDI execution paths.
- **Risks:** `create_metafile32` locks via `MF_GetMetaHeader16` but does not unlock in that helper path; validation is intentionally shallow; enum path manually computes segmented pointers and is sensitive to malformed record sizes.
- **Study notes:** `EnumMetaFile16` is the key interop hotspot (object handle table management + callback ABI packing).

## `sources/gaming/wine/dlls/gdi.exe16/printdrv.c`
- **Purpose:** Partial Win16 printing/driver-data support: queue primitives, spool-job wrappers, and printer registry data APIs.
- **Important symbols/configuration:** Registry key constants (`Printers`, `DefaultDevMode`, `Printer Model`, `PrinterDriverData`); simplistic queue structs (`hpq`) and print-job table (`MAX_PRINT_JOBS = 1`); exported printer data functions `DrvGetPrinterData16`/`DrvSetPrinterData16`.
- **Dependencies:** Winspool/GDI printing APIs (`StartDocA`, `EndDoc`, `ExtEscape(PASSTHROUGH)`), registry APIs (`RegOpenKeyA`, `RegQueryValueExA`, `RegSetValueExA`), Win16 types/handles.
- **Integration role:** Emulates legacy Print Manager-era entry points and registry-driven printer settings expected by older drivers/apps.
- **Risks:**  
  - Queue/job handling is largely stubbed or minimal (`CreatePQ16`, `MinPQ16`, `SizePQ16`, spool page funcs).  
  - `FindPrintJobFromHandle` ignores input handle and always returns slot 0.  
  - Single-job global table and incomplete cleanup can cause leaks/state corruption in multi-job scenarios.  
  - Registry logic has fragile buffer/size handling patterns.
- **Study notes:** High-value hardening targets are handle validation, multi-job support, and consistent memory/registry error handling.

