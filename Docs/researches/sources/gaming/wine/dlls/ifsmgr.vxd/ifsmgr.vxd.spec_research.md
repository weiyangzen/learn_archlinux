# Research: sources/gaming/wine/dlls/ifsmgr.vxd/ifsmgr.vxd.spec

Source group: `group-018903-48efa51ae4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ifsmgr.vxd/Makefile.in`

- **Purpose**: Declares a minimal Wine VxD module build for `ifsmgr.vxd`.
- **Important symbols/configuration**:
  - `MODULE = ifsmgr.vxd`
  - `IMPORTS = kernel` (depends on Wine kernel-side exports)
  - `SOURCES = ifsmgr.c`
- **Dependencies**: Build-time dependency on Wine’s module build system and `kernel` import set.
- **Integration role**: Registers this directory as a single-source VxD component; all runtime behavior is in `ifsmgr.c`.
- **Risks**: Very thin config; any missing ABI expectations must be handled entirely in source/spec, not here.
- **Study notes**: Cross-check with nearby VxD `Makefile.in` files to confirm whether additional imports are typically required for interrupt/context bridging modules.

## `sources/gaming/wine/dlls/ifsmgr.vxd/ifsmgr.c`

- **Purpose**: Implements `IFSMGR` VxD `DeviceIoControl` shim used by legacy networking components (`MSNET32.DLL` per file note), mainly forwarding specific IOCTLs to DOS interrupt handlers.
- **Important symbols/configuration**:
  - IOCTL constants:
    - `IFS_IOCTL_21` = `100`
    - `IFS_IOCTL_2F` = `101`
    - `IFS_IOCTL_GET_RES` = `102` (stub)
    - `IFS_IOCTL_GET_NETPRO_NAME_A` = `103` (stub)
  - `struct win32apireq`: register-style request/response payload (`eax..edi`, partial control state via `ebp`, plus `proid/error/pad`).
  - Conversion helpers:
    - `win32apieq_2_CONTEXT(...)`
    - `CONTEXT_2_win32apieq(...)`
  - External bridge:
    - `__wine_call_int_handler16(BYTE intnum, CONTEXT *context)`
  - Exported handler:
    - `IFSMGR_DeviceIoControl(...)`
- **Dependencies**:
  - Wine headers/types: `windef.h`, `winbase.h`, `CONTEXT`.
  - Wine debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(vxd)`.
  - 16-bit interrupt dispatch mechanism from Wine core (`__wine_call_int_handler16`).
- **Integration role**:
  - For IOCTL `100/101`, maps user buffer register snapshots into a CPU context, calls interrupt `0x21` or `0x2f`, then maps results back.
  - For IOCTL `102/103` and unknown controls, logs `FIXME` and returns failure.
- **Risks**:
  - **Partial context handling**: only integer regs + `Ebp`; comments admit incomplete `CONTEXT_CONTROL`.
  - **Ignored fields**: `ar_proid`, `ar_error`, `ar_pad` are not used/restored semantically.
  - **No explicit buffer-size validation**: relies on caller correctness for `lpvInBuffer/lpvOutBuffer` layout; potential robustness issue if malformed.
  - **Behavioral incompleteness**: two known IOCTLs are unimplemented, possibly impacting legacy network/provider flows.
  - **Guess-based implementation**: file comment states behavior inferred from limited docs.
- **Study notes**:
  - Compare this bridge with other Wine VxDs that marshal `CONTEXT` to see expected flag/control coverage.
  - Trace real call sites (e.g., `MSNET32.DLL`) to verify required semantics of `ar_error`/`proid`.
  - Validate whether modern Wine paths still exercise `IFS_IOCTL_GET_RES` / `GET_NETPRO_NAME_A`; if yes, these are likely compatibility gaps.

## `sources/gaming/wine/dlls/ifsmgr.vxd/ifsmgr.vxd.spec`

- **Purpose**: Defines the module export surface.
- **Important symbols/configuration**:
  - Single stdcall export:
    - `DeviceIoControl(long ptr long ptr long ptr ptr) -> IFSMGR_DeviceIoControl`
- **Dependencies**: Wine spec/loader infrastructure for mapping 16/32-bit-compatible exports to C symbol.
- **Integration role**: Connects external callers of `IFSMGR.VXD` to the C implementation entrypoint.
- **Risks**:
  - ABI is tightly coupled to parameter ordering/types in `IFSMGR_DeviceIoControl`; any mismatch would break callers.
  - Only one export means missing ancillary IFSMGR services, if expected by some software.
- **Study notes**:
  - Confirm calling convention/argument width assumptions against other VxD spec files and historical IFSMGR expectations.

