# Research: sources/gaming/wine/dlls/ntdll/tests/unwind.c

Source group: `group-019255-46c55a5ef791`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/unwind.c`

### Purpose
Architecture-specific Wine unit test suite for Windows unwinding behavior in `ntdll`, focused on:
- `RtlVirtualUnwind` and optional `RtlVirtualUnwind2`
- static, dynamic, chained, and growable function tables
- correctness of restored PC/SP/frame and nonvolatile registers
- handler discovery/data propagation and error cases (`STATUS_BAD_FUNCTION_TABLE`, `STATUS_ACCESS_VIOLATION`)

### Important symbols and configuration
- Global setup:
- `code_mem`: executable test buffer used to inject synthetic machine code and unwind metadata
- `pRtl*` / `pNtAllocateVirtualMemoryEx`: dynamically resolved `ntdll` APIs in `START_TEST(unwind)`

- Core per-arch harnesses:
- `call_virtual_unwind_arm()`, `test_virtual_unwind_arm()`
- `call_virtual_unwind_arm64()`, `test_virtual_unwind_arm64()`
- `call_virtual_unwind_x86()`, `test_virtual_unwind_x86()`

- Data models:
- `results_arm`, `results_arm64`, `results_x86`: expected unwind outcomes at specific instruction offsets
- `unwind_test_*`: per-case function bytes + unwind bytes + expected outcomes

- Unwind opcode helpers:
- ARM/ARM64/x64-specific `UWOP_*` macro sets encode compact metadata by hand
- `SET_RUNTIME_FUNC_LEN` abstracts architecture differences in `RUNTIME_FUNCTION` length fields

- Dynamic-table path:
- `dynamic_unwind_callback()` + `test_dynamic_unwind()` validate:
- `RtlAdd/DeleteFunctionTable`
- `RtlInstallFunctionTableCallback`
- `RtlAddGrowableFunctionTable`, `RtlGrowFunctionTable`, `RtlDeleteGrowableFunctionTable`
- `RtlLookupFunctionEntry`, `RtlLookupFunctionTable`

### Dependencies
- Windows/Wine NT runtime headers (`winnt.h`, `winternl.h`, `rtlsupportapi.h`)
- Wine test framework (`wine/test.h`: `ok`, `trace`, `win_skip`, `broken`)
- Execution environment with relevant CPU arch guards:
- excluded on `__i386__`
- ARM tests only under `__arm__`
- ARM64 tests under `__aarch64__` and also exercised from `__x86_64__` (ARM64EC paths)
- x64 tests under `__x86_64__`

### Integration role
- Conformance/regression test bed for Wine’s unwind emulation across complex real-world patterns:
- prologue/epilogue transitions
- tail jumps and epilogue detection quirks
- machine/context frame pseudo-ops
- chained runtime functions
- ARM64EC metadata/table lookup interactions
- Protects behavior parity versus Windows across versions (explicit `broken(...)` allowances and comments).

### Risks / fragility
- Highly offset-sensitive: many expected values depend on exact byte layout and synthetic stack patterns.
- Cross-version behavior drift is known; several checks include “broken before Win11/Win10 …” compatibility branches.
- Disabled cases (`#if 0`) indicate known unstable/crashing scenarios on some Windows versions.
- Manual opcode/unwind encoding is dense and error-prone; small macro misuse can invalidate many assertions.
- Uses executable RWX memory regions for test code, which is intentional but security-sensitive in non-test contexts.

### Study notes
- Treat this file as three large independent suites (ARM, ARM64/ARM64EC, x64) plus dynamic-table API tests.
- Start from `START_TEST(unwind)` to see runtime capability probing and dispatch path.
- For understanding failures, inspect one `function_N`/`unwind_info_N`/`results_N` trio at a time; each is a self-contained scenario.
- `broken(...)` and comments are essential context: they encode expected Windows-version divergences, not just flaky behavior.

