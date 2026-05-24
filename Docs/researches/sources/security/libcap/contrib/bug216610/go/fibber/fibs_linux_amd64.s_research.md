# Research: sources/security/libcap/contrib/bug216610/go/fibber/fibs_linux_amd64.s

Source group: `group-026752-c6e166673795`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/libcap/contrib/bug216610/go/fibber/fib.go`

**Purpose**
- Go-facing API for a Fibonacci generator whose compute logic lives in external C code linked as `.syso`.
- Wraps native state and dispatches to assembly/C bridge calls.

**Important symbols / configuration**
- `type State struct { B, A uint32 }`
  - Field order is critical: `cPtr()` returns `&s.B`, implying C expects contiguous layout starting at `B`.
- `func (s *State) cPtr() unsafe.Pointer`
  - Unsafe conversion used to pass Go memory to non-Go code.
- `NewState()`
  - Calls `syso__fib_init.call(...)`; initializes sequence to `A=0, B=1` per comment.
- `(*State).Next()`
  - Calls `syso__fib_next.call(...)`; updates sequence, with latest value in `s.B`.

**Dependencies**
- Go `unsafe`.
- External symbols `syso__fib_init` / `syso__fib_next` and their `.call` method-like wrapper (defined elsewhere in this contrib set).
- ABI-compatible C struct/function contract.

**Integration role**
- High-level module boundary: consumers call pure-Go methods while execution crosses into assembly shim then C kernel.

**Risks**
- ABI/layout fragility: changing `State` field order/types breaks C interop silently.
- GC/lifetime assumptions: passing raw pointer outside Go safety model.
- Integer overflow at `uint32` boundary is expected but may surprise callers if undocumented.

**Study notes**
- Verify paired C `struct state` definition exactly matches `(B, A)` and 32-bit widths.
- Track where `syso__fib_*` are bound to concrete function pointers.

---

## `sources/security/libcap/contrib/bug216610/go/fibber/fibs_linux_amd64.s`

**Purpose**
- amd64 Go assembly trampoline (`·syso`) that calls an arbitrary C function pointer with state pointer argument.

**Important symbols / configuration**
- `TEXT ·spacer(SB),$0`
  - Debug convenience anchor for text section.
- `TEXT ·syso(SB),$0-16`
  - Wrapper signature frame suggests two 8-byte args: `cFn`, `state`.
- Register mapping:
  - `SI <- cFn` (function pointer)
  - `DI <- state` (first SysV AMD64 arg)
  - `CALL *SI`

**Dependencies**
- Go assembler syntax/ABI for parameter access via `FP`.
- SysV x86-64 C calling convention (comment links psABI wiki).

**Integration role**
- Architecture-specific call bridge used by higher-level Go wrapper objects (`syso__...`) to invoke `.syso` and reach C code.

**Risks**
- Very ABI-sensitive: wrong register use or frame layout causes crashes/corruption.
- No scheduler/preemption safety beyond comment warning; long C calls may affect goroutine scheduling behavior.
- No explicit stack alignment handling shown; correctness depends on Go ABI guarantees at entry.

**Study notes**
- Confirm current Go toolchain ABI compatibility for this hand-written assembly.
- Validate unwind/debug behavior if used under `gdb` and panic stacks.

---

## `sources/security/libcap/contrib/bug216610/go/fibber/fibs_linux_arm.s`

**Purpose**
- ARM (32-bit) assembly trampoline equivalent of amd64 version for calling C function pointer with state pointer.

**Important symbols / configuration**
- `TEXT ·spacer(SB),$0` debug anchor.
- `TEXT ·syso(SB),$0-8`
  - Two 4-byte args at `FP`: `cFn`, `state`.
- Register mapping:
  - `R14 <- cFn` (used as branch target)
  - `R0 <- state` (first ARM C arg)
  - `BL (R14)` then `RET`.
- Comment documents register conventions (`PC/R15`, `SP/R13`, `LR/R14`, `IP/R12`).

**Dependencies**
- Go ARM assembler conventions.
- ARM EABI calling convention assumptions (linked StackOverflow reference in comment).

**Integration role**
- Platform-specific interop layer so same Go API (`fib.go`) can call the same C kernel on ARM Linux builds.

**Risks**
- Uses `R14`/`LR` as function pointer scratch before `BL`; correctness depends on assembler semantics and call linkage details.
- Same scheduler/ABI fragility as amd64 variant.
- Portability risk across ARM variants/toolchain ABI changes.

**Study notes**
- Cross-check against official ARM Procedure Call Standard docs (AAPCS) for stronger assurance than StackOverflow reference.
- Run architecture-specific tests to confirm argument passing and return stability.

