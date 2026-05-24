# Research: sources/gaming/wine/dlls/winaspi.dll16/winaspi.dll16.spec

Source group: `group-019647-28220295f5d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/winaspi.dll16/Makefile.in`
- **Purpose**: Build definition for Wine’s 16-bit `winaspi` shim DLL.
- **Important configuration**
  - `MODULE = winaspi.dll16`
  - `IMPORTS = wnaspi32 advapi32` (depends on 32-bit ASPI + registry/system APIs)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,wnaspi32.dll` (forces 16-bit build and ties it as companion to `wnaspi32.dll`)
  - Single source file: `winaspi.c`.
- **Integration role**: Declares this DLL as a Win16-facing front-end to Wine’s Win32 ASPI implementation.
- **Risks / study notes**
  - Main-module coupling suggests loader/link behavior is sensitive to `wnaspi32` availability.
  - No extra sources means all protocol translation complexity is concentrated in one C file.

### `sources/gaming/wine/dlls/winaspi.dll16/winaspi.c`
- **Purpose**: Win16 ASPI compatibility layer that marshals 16-bit SRB requests to Win32 `SendASPI32Command`.
- **Important symbols**
  - Packed Win16 SRB types (`#pragma pack(push,1)`): `SRB_HaInquiry16`, `SRB_GDEVBlock16`, `SRB_ExecSCSICmd16`, `SRB_Abort16`, `SRB_BusDeviceReset16`, `SRB_Common16`, union `SRB16`.
  - Global state:
    - `ASPIChainFunc` (optional chain callback)
    - `exec_postproc16`, `exec_cmd16` (saved for async post callback thunking)
  - Key functions:
    - `GetASPISupportInfo16()` -> direct forward to `GetASPI32SupportInfo()`
    - `SendASPICommand16(SEGPTR)` -> core command translation/dispatch
    - `InsertInASPIChain16(BOOL16, FARPROC16)` -> single-slot chain install/remove
    - `GetASPIDLLVersion16()` -> returns constant `2`
    - `SRB_PostProc()` -> bridges 32-bit completion back to 16-bit callback via `WOWCallback16`.
- **Dependencies**
  - Wine/WOW bridge APIs: `MapSL`, `WOWCallback16`, Win16 type headers.
  - ASPI32 interface/types/constants from `wnaspi32.h`.
- **Integration role**
  - Entry point for legacy Win16 callers.
  - Converts segmented pointers + packed Win16 SRBs into flat Win32 SRBs, then copies status/result fields back.
- **Risks / limitations**
  - `SC_GET_DEV_TYPE` and `SC_RESET_DEV` are explicitly unimplemented (`FIXME` + invalid SRB path).
  - Callback state uses globals (`exec_postproc16`, `exec_cmd16`): not reentrant/thread-safe if overlapping `SC_EXEC_SCSI_CMD` calls occur.
  - CDB/sense handling is partial:
    - Copies CDB by reported `SRB_CDBLen`.
    - Sense data copy is capped at `min(16, SRB_SenseLen)`, potentially truncating larger sense payloads.
  - Chain callback semantics are strict: nonzero return from chain marks SRB invalid.
- **Study notes**
  - Good example of Win16↔Win32 thunking pattern in Wine: segment pointer mapping, structure reshaping, callback bounce.
  - Review corresponding `wnaspi32` SRB layout to confirm bounds and async behavior assumptions.

### `sources/gaming/wine/dlls/winaspi.dll16/winaspi.dll16.spec`
- **Purpose**: Export table for the 16-bit DLL API surface.
- **Important symbols/config**
  - Ordinal 1: `GetASPISupportInfo` -> `GetASPISupportInfo16` (`pascal -ret16`)
  - Ordinal 2: `SendASPICommand(segptr)` -> `SendASPICommand16`
  - Ordinal 3: `InsertInASPIChain(word segptr)` -> `InsertInASPIChain16`
  - Ordinal 4: `GETASPIDLLVERSION` -> `GetASPIDLLVersion16`
  - Ordinal 5: `___EXPORTEDSTUB` marked `stub`.
- **Dependencies / integration role**
  - Defines ABI contract (ordinal + calling convention) for Win16 consumers.
  - Must stay aligned with `winaspi.c` implementations and Win16 caller expectations.
- **Risks / study notes**
  - `pascal`/`ret16` ABI mismatches would break legacy callers.
  - Presence of a stubbed export indicates intentionally incomplete compatibility surface.

