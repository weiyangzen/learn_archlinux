# Research: sources/gaming/wine/dlls/vmm.vxd/vmm.vxd.spec

Source group: `group-019599-4e802d0ebe17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/vmm.vxd/Makefile.in`
- **Purpose**: Declares the Wine module build unit for `vmm.vxd`.
- **Important symbols/configuration**:
  - `MODULE = vmm.vxd`
  - `SOURCES = vmm.c`
- **Dependencies**: Implicitly depends on Wine’s build system conventions for `Makefile.in`.
- **Integration role**: Connects the C implementation to Wine’s DLL/VxD build pipeline so the `vmm.vxd` binary is produced.
- **Risks**: Minimal here; single-source module means all behavior/risk is concentrated in `vmm.c`.
- **Study notes**: Good anchor file to confirm module boundaries and that no additional source/object files participate.

### FILE: `sources/gaming/wine/dlls/vmm.vxd/vmm.c`
- **Purpose**: Partial implementation of Win9x `VMM.VXD` service dispatcher (`VxDCall`) used by legacy callers under Wine.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(vxd)` enables categorized logging.
  - `N_VMM_SERVICE` + `VMM_Service_Name[]` map low-word service IDs to symbolic names for diagnostics.
  - Memory-related constants: `PR_*`, `PD_*`, `PC_*`, `PCC_*`.
  - `page_size = 0x1000` assumes x86 paging granularity.
  - `stack32_pop(CONTEXT*)` manually pops DWORD args from emulated 32-bit stack (`Esp` mutation).
  - `VMM_VxDCall(DWORD service, CONTEXT *context)` is the core dispatcher.
- **Dependencies**:
  - Win32/Wine APIs: `VirtualAlloc`, `VirtualFree`, `VirtualProtect`, `VirtualQuery`.
  - Wine headers/types: `windef.h`, `winbase.h`, `winternl.h`, `wine/debug.h`.
  - Error constants and registry types (`HKEY`, `ERROR_CALL_NOT_IMPLEMENTED`).
- **Integration role**:
  - Handles selected memory services (`PageReserve`, `PageCommit`, `PageDecommit`, `PageModifyPermissions`, `PageFree`) with partial translation to Win32 VM APIs.
  - Handles many registry-related VMM services as stubs, often returning `ERROR_CALL_NOT_IMPLEMENTED`.
  - Provides compatibility surface for old Win9x binaries expecting VMM VxD entrypoints.
- **Risks**:
  - Explicitly partial/stubbed behavior; many services unimplemented.
  - Security/semantic drift: most committed mappings use executable protections (`PAGE_EXECUTE_*`), potentially broader than needed.
  - Architecture assumption (`0x1000` page size, x86-focused) may not generalize.
  - Stack-pop ABI coupling is fragile; wrong calling convention/args can corrupt `Esp`.
  - Registry calls intentionally fail; legacy native `advapi32` interop is unsupported and warned once.
- **Study notes**:
  - Service dispatch key is `LOWORD(service)`; high word ignored for routing.
  - Default path distinguishes known-but-unimplemented vs unknown service IDs for logging clarity.
  - `PageModifyPermissions` maps VMM-style flags to Win32 protection heuristically; worth auditing for correctness vs Win9x behavior.
  - Comments cite historical references, indicating compatibility intent over complete emulation.

### FILE: `sources/gaming/wine/dlls/vmm.vxd/vmm.vxd.spec`
- **Purpose**: Export specification for the `vmm.vxd` module.
- **Important symbols/configuration**:
  - `@ stdcall VxDCall(long ptr) VMM_VxDCall`
- **Dependencies**: Wine spec-file loader/linker conventions; binding to `VMM_VxDCall` in `vmm.c`.
- **Integration role**: Defines the externally visible VxD entrypoint and calling convention used by clients.
- **Risks**:
  - ABI sensitivity: signature/calling convention mismatch would break stack-based argument decoding in `vmm.c`.
- **Study notes**:
  - Single exported API confirms module scope is narrowly focused on dispatching VMM service calls.

