# Research: sources/gaming/wine/dlls/wow64/wow64_private.h

Source group: `group-019834-9f989a514f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wow64/system.c`

**Purpose**
- Implements WoW64-side wrappers for system-level NT APIs, mainly `NtQuerySystemInformation*` and related calls.
- Core job is 32-bit/64-bit structure translation so 32-bit callers get Windows-compatible 32-bit layouts.

**Important symbols / configuration**
- Conversion helpers: `put_system_basic_information`, `put_group_affinity`, `put_logical_proc_info_ex`, `put_system_proc_info`.
- Entry points: `wow64_NtQuerySystemInformation`, `wow64_NtQuerySystemInformationEx`, `wow64_NtWow64GetNativeSystemInformation`, plus many direct pass-through wrappers.
- Uses `FIXME` logging for unsupported info classes/levels/commands and returns `STATUS_INVALID_INFO_CLASS` / `STATUS_NOT_IMPLEMENTED`.
- Special handling for emulation classes (`SystemEmulationBasicInformation`, `SystemEmulationProcessorInformation`) and optional CPU callback `pBTCpuUpdateProcessorInformation`.

**Dependencies**
- NT native APIs (`NtQuerySystemInformation`, `NtQuerySystemInformationEx`, etc.).
- WoW64 conversion/util helpers from `wow64_private.h` (`get_ptr`, `get_ulong`, `unicode_str_32to64`, `put_vm_counters`, `put_client_id`, `Wow64AllocateTemp`).
- Struct definitions from `struct32.h` (via header include chain).

**Integration role**
- Acts as the compatibility boundary for process/system enumeration and metadata in 32-bit apps on 64-bit Wine.
- Normalizes kernel-returned native structures into 32-bit ABI-compatible buffers and sizes.

**Risks**
- Size math and offset translation are complex; mistakes can corrupt output or cause length mismatch loops.
- Several paths intentionally zero native pointers (`ImageBaseAddress`, `MappedBaseAddress`, `DefaultBase`) which may differ from some caller expectations.
- Unsupported class handling is explicit; missing implementations can break niche tools.
- Heavy reliance on temp-buffer sizing heuristics (`len * 2`, recomputed counts) may fail for edge-case growth between probe and fetch.

**Study notes**
- Trace `SystemProcessInformation` and `SystemLogicalProcessorInformationEx` paths first; they represent the densest marshaling logic.
- Compare `retlen` rewrite logic across module/handle classes to understand ABI contract shaping.
- Watch where functions forward directly vs. where they translate structures; this indicates compatibility surface maturity.

---

### `sources/gaming/wine/dlls/wow64/virtual.c`

**Purpose**
- Implements WoW64 wrappers for virtual memory and section-related NT APIs.
- Handles pointer/size conversion, extended-parameter conversion, and JIT/emulation notifications around memory lifecycle events.

**Important symbols / configuration**
- Cross-process notification path: `send_cross_process_notification` using `RtlOpenCrossProcessEmulatorWorkConnection` and wow64 work lists.
- Conversion helpers: `memory_range_entry_array_32to64`, `mem_extended_parameters_32to64`.
- Memory lifecycle wrappers with pre/post hooks: allocate/free/protect/map/unmap/flush.
- `notify_map_view_of_section` checks image section + machine match before calling `pBTCpuNotifyMapViewOfSection`; may unmap on failure.
- Handles Wine-specific `MemoryWineLoadUnixLib*` query classes with wow64 remapping behavior.
- `set_limit` behavior injects `MemExtendedParameterAddressRequirements` capped by `highest_user_address` for current-process mappings/allocations.

**Dependencies**
- NT VM APIs (`NtAllocateVirtualMemory*`, `NtMapViewOfSection*`, `NtQueryVirtualMemory`, etc.).
- WOW64 private globals/callbacks: `highest_user_address`, `current_machine`, `pBTCpu*`.
- TEB coordination via `NtCurrentTeb()->Tib.ArbitraryUserPointer` and `NtCurrentTeb32()` for map operations.

**Integration role**
- Critical runtime bridge between 32-bit user-mode code and 64-bit memory manager semantics.
- Coordinates emulator/JIT state with memory operations both in-process and cross-process.

**Risks**
- Hook ordering and error rollback are subtle; e.g., map notification can force unmap and replace success with failure.
- Parameter conversion for `MEM_EXTENDED_PARAMETER` has strict assumptions on types and pointer validity; malformed input can yield `STATUS_INVALID_PARAMETER`.
- Truncation boundaries (`put_size`, `PtrToUlong`) can hide large-size/native-address details from 32-bit callers.
- `send_cross_process_notification` returns `TRUE` even if no free entry was available, so some notifications may be dropped silently.

**Study notes**
- Focus on pre/post notification symmetry in `NtAllocateVirtualMemory`, `NtFreeVirtualMemory`, `NtProtectVirtualMemory`.
- Review `NtQueryVirtualMemory` class switch for explicit ABI adaptations and `highest_user_address` clipping.
- Understand TEB pointer swapping around map calls; it is key to compatibility with image mapping callbacks.

---

### `sources/gaming/wine/dlls/wow64/wow64.spec`

**Purpose**
- Export specification for `wow64` DLL functions (calling convention, relay behavior, stubs).

**Important symbols / configuration**
- Declares real exports like `Wow64AllocateTemp`, `Wow64SystemServiceEx`, `Wow64KiUserCallbackDispatcher`, exception helpers.
- Marks many entries as `stub` (not implemented).
- Uses `-norelay` on hot/sensitive paths (`Wow64PrepareForException`, `Wow64SystemServiceEx`) to avoid relay tracing overhead/noise.

**Dependencies**
- Tied to Wine build/export tooling and corresponding C implementations.
- Contract surface for other Wine components expecting these exported symbols.

**Integration role**
- Defines external ABI of `wow64.dll`, controlling which entry points are callable and how dispatch hooks into implementation.

**Risks**
- Stubbed exports can surface runtime `STATUS_NOT_IMPLEMENTED` behavior when hit by applications/components.
- Spec/implementation drift would cause unresolved exports or incorrect calling convention issues.

**Study notes**
- Correlate each non-stub export with implementation files to identify missing or partial feature areas.
- `Wow64SystemServiceEx` is a key syscall dispatch choke point worth deeper tracing.

---

### `sources/gaming/wine/dlls/wow64/wow64_private.h`

**Purpose**
- Internal shared header for WoW64 layer: syscall prototypes, globals, conversion helpers, and callback declarations.

**Important symbols / configuration**
- Auto-declares all wow64 syscall entrypoints via `ALL_SYSCALLS32`.
- Global runtime configuration: `native_machine`, `current_machine`, `args_alignment`, `highest_user_address`, `default_zero_bits`.
- CPU/emulator callback function pointers (`pBTCpuNotify*`, `pBTCpuFlushInstructionCache*`, etc.).
- Core marshaling helpers: argument readers (`get_ulong`, `get_handle`, `get_ptr`, `get_ulong64`), structure converters (`unicode_str_32to64`, `objattr_32to64`, `secdesc_32to64`, etc.), output writers (`put_addr`, `put_size`, `put_handle`, `put_client_id`).
- `get_machine_wow64_dir` maps machine type to Windows system directory path.

**Dependencies**
- Depends on `../ntdll/ntsyscalls.h`, `struct32.h`, and NT/WIN32 base types.
- Consumed by implementation units like `system.c` and `virtual.c`.

**Integration role**
- Central ABI translation toolkit for the whole wow64 DLL; ensures consistent argument packing/alignment and 32<->64 struct semantics.

**Risks**
- Helper bugs propagate widely across syscall wrappers.
- `put_size` clamps to `MAXDWORD`; callers must tolerate lossy size reporting.
- Security descriptor conversion handles both relative and absolute forms; incorrect assumptions here can create subtle security/handle failures.

**Study notes**
- Treat this header as the canonical conversion policy document for the module.
- `get_ulong64` alignment logic and `objattr_32to64`/`secdesc_32to64` are high-value review points for ABI correctness.

