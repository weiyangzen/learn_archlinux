# Research: sources/graphics/mesa/src/gallium/auxiliary/rtasm/rtasm_execmem.h

Source group: `group-020993-be31b3c2fc65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/rtasm/rtasm_execmem.c`

- **Purpose**: Cross-platform executable-memory allocator used by runtime x86 codegen (`rtasm`) so emitted machine code can be executed.
- **Important symbols/config**:
  - `rtasm_exec_malloc`, `rtasm_exec_free`: public API.
  - POSIX path: single `EXEC_HEAP_SIZE` (10 MiB) arena via `mmap(PROT_EXEC|PROT_READ|PROT_WRITE)` + suballocation with `u_mm`.
  - `exec_mutex`, `exec_heap`, `exec_mem`: global shared allocator state.
  - Windows path: `VirtualAlloc(..., PAGE_EXECUTE_READWRITE)`.
  - Fallback path: plain `MALLOC/FREE` (non-W^X-safe, likely non-executable on hardened systems).
- **Dependencies**:
  - Mesa utils: `simple_mtx`, `u_mm`, `u_debug`, `u_memory`.
  - OS APIs: `mmap/munmap`-style behavior (though no explicit unmap), `VirtualAlloc/VirtualFree`.
- **Integration role**: Backing store for `x86_function.store` in `rtasm_x86sse.c` (allocation, growth, release of JIT code buffers).
- **Risks**:
  - RWX pages (`PROT_EXEC|PROT_WRITE`) violate strict W^X hardening policies.
  - Global 10 MiB arena is never explicitly released; process-lifetime footprint.
  - No instruction-cache flush step (usually OK on x86, risky to port assumptions).
- **Study notes**:
  - Allocation alignment is forced to 32 bytes (`u_mmAllocMem(..., 5, ...)`).
  - Thread safety is allocator-global, not per-function, via `exec_mutex`.

---

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/rtasm/rtasm_execmem.h`

- **Purpose**: Minimal interface for executable memory management.
- **Important symbols/config**:
  - `rtasm_exec_malloc(size_t)`, `rtasm_exec_free(void*)`.
  - Include guard `_RTASM_EXECMEM_H_`.
- **Dependencies**:
  - `util/compiler.h` for portability/compiler helpers.
- **Integration role**: Imported by JIT emitters (notably `rtasm_x86sse.c`) to remain OS-agnostic at call sites.
- **Risks**:
  - Very thin API; no size-aware free, no explicit init/shutdown hooks.
- **Study notes**:
  - Header comment says `exemem.c` (likely historical typo; source file is `execmem`).

---

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/rtasm/rtasm_x86sse.c`

- **Purpose**: Runtime x86/x86-64 machine-code emitter for scalar x86, SSE/SSE2, MMX, and x87 instructions, including function prologue/init, jump fixups, and ABI-aware argument access.
- **Important symbols/config**:
  - Core buffer machinery: `reserve`, `do_realloc`, `emit_*`, `emit_modrm`, `emit_op_modrm`.
  - Function lifecycle: `x86_init_func`, `x86_init_func_size`, `x86_get_func`, `x86_release_func`.
  - Control flow patching: `x86_jcc_forward`, `x86_jmp_forward`, `x86_call_forward`, `x86_fixup_fwd_jump`.
  - ABI/calling helpers: `x86_fn_arg`, `x86_cdecl_caller_push_regs/pop_regs`.
  - CPU caps captured in `x86_init_func_common` from `util_get_cpu_caps()`.
  - Debug toggles: `DUMP_SSE`, `DISASSEM`.
- **Dependencies**:
  - `rtasm_execmem` for executable code buffers.
  - Mesa utilities: `u_cpu_detect`, `u_debug`, `u_pointer`, `compiler` helpers.
  - Struct/enum contracts from `rtasm_x86sse.h`.
- **Integration role**:
  - Acts as Gallium’s low-level JIT backend for generated helper code paths needing runtime emission on x86-family CPUs.
  - Exposes high-level emitter calls while hiding opcode/modrm encoding details.
- **Risks**:
  - Partial x86-64 support: comments and assertions indicate limited extended-register/SIB/addressing coverage.
  - Many invariants enforced by `assert`; release builds may lose protection.
  - Uses RWX allocator underneath; same security hardening concern.
  - `x86_fn_arg` stack math is marked with `/* ??? */`, signaling convention fragility/technical debt.
  - Manual x87 stack tracking (`x87_stack`) can desync if APIs are misused.
- **Study notes**:
  - Code starts with ENDBR-like bytes (`0xfb1e0ff3` or `0xfa1e0ff3`) for CET/IBT compatibility intent.
  - `x86_mov`/`x64_mov64` contain “special hack” handling for registers `r8+`.
  - `need_emms` tracks MMX state cleanup requirement before returning to x87/SSE-sensitive code.

---

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/rtasm/rtasm_x86sse.h`

- **Purpose**: Public API and data model for the x86/SSE runtime assembler.
- **Important symbols/config**:
  - Data structures: `struct x86_reg`, `struct x86_function`.
  - Feature flags: `X86_MMX`, `X86_SSE`, `X86_SSE2`, etc.
  - Target ABI enum: `X86_32`, `X86_64_STD_ABI`, `X86_64_WIN64_ABI` + `x86_target()` selector.
  - Large opcode-emitter API surface (x86, SSE/SSE2, MMX, x87).
- **Dependencies**:
  - `util/compiler.h`, `util/detect.h`.
  - Architecture gating: only active for `DETECT_ARCH_X86 || DETECT_ARCH_X86_64`.
- **Integration role**:
  - Contract layer consumed by higher Gallium components generating JIT routines.
  - Defines register encoding abstraction shared across emitter implementations.
- **Risks**:
  - Bitfield layout in `x86_reg` is compiler/ABI-sensitive in theory (though common in Mesa code).
  - API is broad and low-level; misuse can silently produce invalid machine code.
  - `SHUF_NOOP` uses `RSW(0,1,2,3)` while only `SHUF` is defined here; potential typo or external macro dependency.
- **Study notes**:
  - Header states caller must ensure CPU instruction support; runtime checks are not enforced per-emission call.
  - Duplicate prototypes exist for some SSE2 shuffle helpers (harmless but noisy).

