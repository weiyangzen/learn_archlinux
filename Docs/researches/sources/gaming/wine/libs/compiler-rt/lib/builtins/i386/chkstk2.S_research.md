# Research: sources/gaming/wine/libs/compiler-rt/lib/builtins/i386/chkstk2.S

Source group: `group-020033-00ed43d14cea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/i386/chkstk.S`

- **Purpose**: Implements `__chkstk_ms` for 32-bit Windows ABI stack probing. It touches each 4 KiB page before large stack growth to trigger guard-page expansion safely.
- **Important symbols/config**:
  - `DEFINE_COMPILERRT_FUNCTION(__chkstk_ms)` / `END_COMPILERRT_FUNCTION(...)` from `assembly.h`.
  - Guarded by `#ifdef __i386__`; only built for 32-bit x86.
  - Probe stride is hardcoded to `0x1000`.
- **Behavior**:
  - Input size in `EAX`.
  - Saves/restores `ECX` and `EAX`.
  - Computes caller stack base via `lea 12(%esp), %ecx`, probes downward page-by-page with `test %ecx,(%ecx)`, then probes final partial page.
  - Returns without adjusting `ESP` (caller/prologue sequence handles final allocation).
- **Dependencies**:
  - Relies on x86 paging/guard-page semantics and Windows-compatible stack growth model.
  - Depends on compiler-rt assembly macro layer (`assembly.h`) for symbol/export conventions.
- **Integration role**: Runtime helper used by compiler-emitted stack-check sequences for large local allocations in Windows-targeted i386 builds.
- **Risks / study notes**:
  - `0x1000` assumes 4 KiB probing granularity; mismatches with unusual page sizes/ABI expectations would be problematic.
  - Correctness is tightly coupled to call-frame layout (`12(%esp)` after pushes); changes in calling convention would break it.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/i386/chkstk2.S`

- **Purpose**: Implements `_alloca` and `__chkstk` (same routine) for i386 Windows-style stack probing **and** stack pointer adjustment.
- **Important symbols/config**:
  - Dual entry points: `DEFINE_COMPILERRT_FUNCTION(_alloca)` and `DEFINE_COMPILERRT_FUNCTION(__chkstk)`.
  - `#ifdef __i386__`.
  - 4 KiB page-step probe loop (`0x1000`).
- **Behavior**:
  - Input allocation size in `EAX`.
  - Saves `ECX`, probes every crossed page from old `ESP` down to `ESP - EAX`.
  - Installs new stack pointer (`mov %ecx,%esp`), rewrites return address onto new stack, restores `ECX`, and restores original `EAX` value semantics via `sub %esp,%eax`.
  - Preserves all registers except `ESP` and flags (as documented in comments).
- **Dependencies**:
  - Same `assembly.h` macro dependency.
  - Assumes Windows/i386 caller expectations for `_alloca`/`__chkstk`.
- **Integration role**: Low-level support for compiler-generated dynamic stack allocation paths where stack must be committed before use.
- **Risks / study notes**:
  - Return-address shuffling is fragile and highly ABI-layout dependent (`lea 4(%esp), %eax` etc.).
  - Any mismatch in prologue/epilogue assumptions can cause control-flow corruption.

---

### `sources/gaming/wine/libs/compiler-rt/lib/builtins/i386/moddi3.S`

- **Purpose**: Implements `__moddi3` (signed 64-bit remainder) on i386, where native 64-bit integer division is unavailable.
- **Important symbols/config**:
  - `DEFINE_COMPILERRT_FUNCTION(__moddi3)`.
  - `#ifdef __i386__`.
  - Ends with `NO_EXEC_STACK_DIRECTIVE`.
- **Core algorithm**:
  - Converts both operands to absolute values via sign masks.
  - Calls unsigned-style remainder logic using 32-bit `divl`/`mull`/`imull`, with separate paths:
    - General case when high word of divisor is non-zero (bit-scan + normalized quotient estimate).
    - Special case label `9` when divisor high word is zero (two-stage 32-bit division).
  - Reapplies original dividend sign to the remainder before return.
- **Dependencies**:
  - Uses callee-saved registers (`ESI`, `EBX`, `EDI`) with explicit save/restore.
  - Depends on exact x86 division semantics (including divide-by-zero trap behavior).
- **Integration role**: Compiler-rt fallback builtin for `%` on `di_int` in 32-bit targets; linked when compiler lowers 64-bit signed modulo to runtime call.
- **Risks / study notes**:
  - Division-by-zero intentionally follows hardware trap behavior; no software guard.
  - Complexity and multiple arithmetic paths make maintenance/error auditing non-trivial.
  - Comments include repeated wording around branch labels; rely on instruction flow more than comment text when reviewing correctness.

