# Research: sources/gaming/wine/dlls/wow64cpu/wow64cpu.spec

Source group: `group-019835-8bc97eed7404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wow64cpu/Makefile.in`
- **Purpose:** Build definition for `wow64cpu.dll`, the WoW64 CPU transition helper DLL.
- **Important configuration:**
  - `MODULE = wow64cpu.dll`
  - `IMPORTS = wow64 ntdll` (links against WoW64 layer + low-level NT runtime)
  - `EXTRADLLFLAGS = -nodefaultlibs -Wl,--image-base,0x7a400000`
  - `SOURCES = cpu.c`
- **Dependencies:** Relies on Wine build system plus imported `wow64`/`ntdll` symbols.
- **Integration role:** Produces a tightly controlled low-level DLL with explicit image-base and no default libs, matching its assembly-heavy, runtime-sensitive role.
- **Risks:** Fixed image-base and `-nodefaultlibs` increase fragility if assumptions about loader layout or explicit symbol coverage break.
- **Study notes:** The explicit image-base aligns with `cpu.c`’s `<4G` address assumptions for 32-bit thunking.

### FILE: `sources/gaming/wine/dlls/wow64cpu/cpu.c`
- **Purpose:** Implements WoW64 CPU-mode bridging between 32-bit guest execution context and 64-bit host execution (syscalls, Unix callbacks, context conversion, exception recovery).
- **Important symbols/configuration:**
  - Packed thunk structs: `thunk_32to64`, `thunk_opcodes` encode far-jump trampolines.
  - `code_buffer[0x1000]` aligned page stores executable thunk opcodes.
  - Segment globals: `cs32_sel`, `ss32_sel`, `cs64_sel`, `ds64_sel`, `fs32_sel`.
  - Entry points:
    - Assembly: `syscall_32to64`, `unix_call_32to64`, `BTCpuSimulate`
    - C exports: `BTCpuProcessInit`, `BTCpuGetBopCode`, `__wine_get_unix_opcode`, context APIs, reset/turbo control.
  - `BTCpuProcessInit`:
    - validates thunk address fits 32-bit (`<4G`)
    - marks `WOW64_CPUFLAGS_MSFT64`
    - resolves `__wine_unix_call_dispatcher` from `ntdll`
    - captures segment selectors and builds jump thunks
    - flips thunk page to `PAGE_EXECUTE_READ`.
- **Dependencies:**
  - NT/WoW64 runtime APIs: `RtlWow64Get/SetThreadContext`, `Wow64SystemServiceEx`, `RtlCaptureContext`, `NtProtectVirtualMemory`, `LdrGetDllHandle`, `RtlFindExportedRoutineByName`, `RtlIsProcessorFeaturePresent`.
  - ABI/layout assumptions for `CONTEXT`, `I386_CONTEXT`, TEB TLS slots, and machine frame layout.
- **Integration role:** Core execution bridge for WoW64 in Wine; provides callable BOP/unix opcodes for 32-bit side and handles transitions plus recovery after faults.
- **Risks:**
  - Hard-coded structure offsets in assembly (`context` fields, TLS slot offset `0x1488`) are brittle across ABI/layout changes.
  - `copy_context_64to32` leaves `xstate` as `FIXME`; advanced CPU state may be incomplete.
  - Minimal error handling in init path (export lookup/protection calls not fully checked).
  - Global selector state assumes correct one-time process init.
- **Study notes:**
  - Transition path to trace: `BTCpuGetBopCode` thunk -> `syscall_32to64` -> `Wow64SystemServiceEx` -> return block (`ljmp`/`iretq` depending reset flag).
  - `BTCpuResetToConsistentState` is key for post-exception repair when fault originated in 32-bit mode.

### FILE: `sources/gaming/wine/dlls/wow64cpu/wow64cpu.spec`
- **Purpose:** Export map for `wow64cpu.dll` public entry points used by WoW64 components.
- **Important symbols/configuration:**
  - Exports CPU bridge/control functions: `BTCpuProcessInit`, `BTCpuGetBopCode`, `BTCpuSimulate`, context get/set, reset, feature query, turbo control, `__wine_get_unix_opcode`.
  - `BTCpuSimulate` marked `-norelay` (avoid relay/debug thunking overhead/interference on critical low-level path).
  - Turbo dispatch stubs are commented out.
- **Dependencies:** Must stay synchronized with implementations in `cpu.c` and callers in Wine WoW64 stack.
- **Integration role:** Defines callable ABI surface and calling conventions (`stdcall`) for the module.
- **Risks:** Export/signature drift between `.spec` and implementation can break runtime linking or corrupt calls.
- **Study notes:** Compare this list against `cpu.c` when auditing regressions; commented turbo stubs signal incomplete/disabled feature area.

