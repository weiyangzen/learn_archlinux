# Research: sources/gaming/wine/dlls/msvideo.dll16/msvideo.dll16.spec

Source group: `group-019193-acac0302310d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvideo.dll16/Makefile.in`

- **Purpose**: Build definition for Wine’s 16-bit `msvideo` compatibility DLL (`msvideo.dll16`).
- **Key configuration**:
  - `MODULE = msvideo.dll16`
  - `IMPORTS = msvfw32 version advapi32 user32` (links to 32-bit Video-for-Windows and Win32 support DLLs).
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,msvfw32.dll` indicates 16-bit build mode and that this module fronts/partners with `msvfw32.dll`.
  - Single source unit: `msvideo16.c`.
- **Dependencies**: Build/runtime coupling to `msvfw32` is explicit; `version` and `advapi32` align with file version/registry logic in code.
- **Integration role**: Thin 16-bit shim layer in Wine’s WoW path, delegating most behavior to existing 32-bit VFW stack.
- **Risks**: Any ABI mismatch with `msvfw32` or 16-bit calling conventions will break bridge behavior; only one C source means this file is a high blast-radius build switch.
- **Study notes**: Track this file together with `.spec` ordinals and `msvideo16.c` wrappers; these three define exported surface + thunk behavior end-to-end.

---

### FILE: `sources/gaming/wine/dlls/msvideo.dll16/msvideo.dll16.spec`

- **Purpose**: Export table/ABI contract for 16-bit `MSVIDEO` entry points and ordinals.
- **Important symbols**:
  - Lifecycle/version exports: `WEP`, `VideoForWindowsVersion`, `VIDEO_LibMain`.
  - Implemented wrappers include `DrawDib*`, `IC*` core codec messaging/open/close paths, `MCIWndCreate16`, `MCIWndRegisterClass16`, and `VideoCapDriverDescAndVer16`.
  - Large number of `stub` entries (capture/streaming/configuration/compressor UI functions) signal incomplete Win16 API emulation.
- **Calling-convention detail**:
  - Mixed `pascal`, `cdecl`, `varargs`, and `-ret16` annotations are critical for 16/32 interop correctness.
- **Dependencies**: Bound to concrete implementation names in `msvideo16.c`; missing implementations intentionally stubbed.
- **Integration role**: Defines what legacy Win16 apps can call and which paths are real vs placeholder.
- **Risks**:
  - Stubbed ordinals may produce runtime feature gaps for old multimedia apps.
  - Ordinal/signature drift would be a hard compatibility break.
- **Study notes**: When debugging app failures, first map failing ordinal here, then confirm whether it is stubbed or routed to a real wrapper.

---

### FILE: `sources/gaming/wine/dlls/msvideo.dll16/msvideo16.c`

- **Purpose**: Core Win16-to-Win32 bridge for Video for Windows APIs: DrawDib, Installable Compression Manager (ICM), callback thunking, and selected MCI window helpers.
- **Important symbols/configuration**:
  - `HKLM_DRIVERS32` registry path constant for codec enumeration.
  - Handle conversion macros: `HDRAWDIB_32/16`, `HIC_32/16`, `HDRVR_16`.
  - Wrapper families: `DrawDib*16`, `ICOpen16`, `ICLocate16`, `ICGetInfo16`, `ICCompress16`, `ICDecompress16`, `ICDraw*16`, `ICSendMessage16`.
  - Mapping helpers:
    - `MSVIDEO_MapMsg16To32` and `MSVIDEO_UnmapMsg16To32` translate message payload structs/pointers between segmented 16-bit and flat 32-bit memory.
    - `MSVIDEO_MapICDEX16To32` handles `ICDECOMPRESSEX` conversion.
  - Callback thunk machinery:
    - `struct msvideo_thunk`, `MAX_THUNKS` (32), `MSVIDEO_AddThunk`, `MSVIDEO_HasThunk`, `IC_Callback3216`.
    - Executable thunk memory allocated with `VirtualAlloc(PAGE_EXECUTE_READWRITE)`.
    - `CRITICAL_SECTION msvideo_cs` guards thunk table lifecycle.
  - Driver metadata path: `VideoCapDriverDescAndVer16` reads `Drivers32` registry/system.ini and file version resources.
  - DLL entry: `VIDEO_LibMain` cleans up critical section on detach.
- **Dependencies**:
  - Win32 APIs: VFW (`DrawDib*`, `IC*`, `MCIWnd*`), registry/version APIs, WOW helpers (`MapSL/MapLS/UnMapLS`, `WOWCallback16Ex`), heap and sync primitives.
  - Struct definitions from `vfw16.h` and Windows headers.
- **Integration role**:
  - Main compatibility layer for Win16 multimedia apps under Wine.
  - Routes direct calls to 32-bit implementations when safe.
  - Performs explicit marshalling for complex ICM message payloads and for 16-bit callback handlers.
- **Risks**:
  - **Pointer/segment mapping fragility**: incorrect `MapSL/MapLS` handling can crash or corrupt data.
  - **Memory management asymmetry**: map/unmap paths are message-specific; unsupported messages hit `FIXME` and may crash.
  - **Thunk capacity limit**: hard `MAX_THUNKS=32`; exhaustion logs `FIXME` and fails callback open path.
  - **Executable writable memory**: RWX thunk page is a security-hardening concern (legacy necessity but notable).
  - **String/locale assumptions**: fixed codepage (`CP_ACP`) and hardcoded version resource block may mis-handle non-expected locales.
- **Study notes**:
  - For behavior bugs, inspect `ICSendMessage16` branch: thunk callback path vs map-to-32 path.
  - For codec metadata issues, trace registry-first then `system.ini` fallback in `VideoCapDriverDescAndVer16`.
  - For message-specific failures, audit both map and unmap switch cases for that exact `ICM_*` message.

---

### FILE: `sources/gaming/wine/dlls/msvideo.dll16/vfw16.h`

- **Purpose**: 16-bit VFW compatibility header defining Win16-facing structs/types/prototypes used by `msvideo16.c`.
- **Important symbols**:
  - Types: `HDRAWDIB16`, `ICINFO16`, `ICDECOMPRESSEX16`, `ICDRAWBEGIN16`, `ICDRAWSUGGEST16`.
  - Function prototypes for exported wrappers (`IC*16`, `ICSendMessage16`, `ICMessage16`, `ICDraw*16`, etc.).
  - `#pragma pack(push,1)` around several structs enforces 16-bit layout/ABI packing compatibility.
- **Dependencies**: Includes `vfw.h`, `wownt32.h`, `wine/windef16.h`, and classic Win headers for mixed 16/32 type definitions.
- **Integration role**: Contract layer between spec exports and C implementation; preserves binary structure layout for marshalling logic.
- **Risks**:
  - Struct layout drift (packing/type width) would break map/unmap logic in `msvideo16.c`.
  - Mixed use of 16-bit handles with 32-bit API calls depends on exact typedef consistency.
- **Study notes**:
  - Keep this header synchronized with map/unmap code paths; every copied field in `MSVIDEO_MapMsg16To32` assumes these exact definitions.
  - `ICINFO16` uses ANSI char buffers, matching conversion logic in `ICM_GETINFO` mapping/unmapping.

