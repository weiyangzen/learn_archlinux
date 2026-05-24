# Research: sources/multimedia/ffmpeg/tests/checkasm/riscv/checkasm.S

Source group: `group-023636-9e4d3579087f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/tests/checkasm/riscv/checkasm.S`

### Purpose
RISC-V assembly wrapper layer for FFmpeg `checkasm` tests. It calls a selected test function and verifies ABI correctness by detecting clobbers of callee-saved/unallocatable registers (integer, FP, and vector-related state paths).

### Important symbols and configuration
- `checkasm_set_function`: stores target function pointer in thread-local storage (`.Lchecked_func`).
- `checkasm_get_wrapper`: selects wrapper variant based on CPU flags (`av_get_cpu_flags`) and ABI:
  - `checkasm_checked_call_i`: integer-only checks.
  - `checkasm_checked_call_if`: integer + floating-point checks.
  - `checkasm_checked_call_iv`: integer + vector-state clobber prelude.
  - `checkasm_checked_call_ifv`: FP + vector-state clobber prelude.
- TLS scratch/state:
  - `.Lchecked_func` (function pointer)
  - `.Lsaved_xregs` (RA/SP/GP/TP + `s0-s11`)
  - `.Lsaved_fregs` (`fs0-fs11` + RA)
- ABI/arch macros:
  - `__riscv_xlen` controls `lx/sx` and `REG_MAGIC`.
  - float ABI macros control `flf/fsf` and `FSZ` (`soft/single/double/quad`).
  - stack helpers: `STACK_ALIGN`, `STACK_SPACE`.
- Failure messages:
  - `.Lfail_s_reg`, `.Lfail_fs_reg`, `.Lfail_rsvd_reg`.
- Vector clobber helper:
  - `.Lclobber_v` writes vector registers and vector CSRs (`vxrm`, `vxsat`), perturbs `vtype/vl`.

### Dependencies
- `libavutil/riscv/asm.S` for assembler helper macros (`func`, `endfunc`, `lpad`, etc.).
- External C symbols:
  - `av_get_cpu_flags`
  - `checkasm_fail_func`
- RISC-V ISA/ABI features:
  - integer base, optional FP ABI variants, optional RVV (`zve32x` path tags).

### Integration role
This file is the architecture-specific enforcement layer for `checkasm` on RISC-V:
- C test code sets a candidate function via `checkasm_set_function`.
- `checkasm_get_wrapper` returns the best wrapper for current CPU/ABI capabilities.
- wrapper intentionally poisons registers/state, runs the function, and reports violations through `checkasm_fail_func`.

### Risks / edge considerations
- Correctness relies on precise ABI assumptions (callee-saved sets, TP/GP/SP invariants).
- TLS IE addressing (`la.tls.ie + tp`) assumes expected TLS model/toolchain behavior.
- Vector-state manipulation (`vsetvl` with illegal type pattern) may expose simulator/toolchain differences.
- Soft-float branch still uses FP instructions in the `if` path only when CPU flags indicate FP-capable RVV mode; mismatched flag detection would misroute.
- Mixed XLEN/FP-width combinations are macro-driven; regressions here can be subtle and architecture-specific.

### Study notes
- Read in call order: `checkasm_get_wrapper` -> selected `checkasm_checked_call_*`.
- Track two invariants separately:
  - “must restore” saved values (`s*`, `fs*`, RA snapshot),
  - “must not change” special registers (`SP/GP/TP`).
- The file tests both register preservation and state hygiene under hostile pre-call clobbering, which is the core of `checkasm` ABI validation.

