# Research: sources/multimedia/ffmpeg/tests/checkasm/x86/checkasm.asm

Source group: `group-023637-e4d1fea9a60e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/checkasm/x86/checkasm.asm`

### Purpose
x86/x86_64 assembly support for FFmpeg `checkasm` tests. It provides low-level wrappers that:
- invoke candidate asm functions with controlled calling-convention behavior,
- detect callee-saved register clobbers,
- verify MMX/x87 state cleanup (`emms` expectation),
- and report failures through `fail_func`.

### Important Symbols / Configuration
- `max_args = 15`: maximum forwarded argument count; comment notes stack-alignment constraint (`max_args % 4 == 3`).
- `fail_func` (`cextern`): callback used to mark check failures with a message.
- Read-only error strings:
  - `error_message`: register preservation failure.
  - `error_message_emms`: missing/incorrect `emms` handling.
- x86_64 random sentinels:
  - GPR sentinels `n7..n14`.
  - XMM sentinels `x6..x15` (notably used on Win64 where XMM6+ are callee-saved).
- Exported routines/macros:
  - `checkasm_stack_clobber`: fills stack area below `rsp` with a pattern.
  - `CHECKED_CALL` macro emits:
    - `checked_call`
    - `checked_call_emms`
    - `checked_call_float`

### Dependencies
- `libavutil/x86/x86inc.asm`: macro framework (`cglobal`, register aliases, ABI helpers, SIMD init).
- Platform/ABI conditionals:
  - `ARCH_X86_64` vs 32-bit path.
  - `WIN64` vs `UNIX64` argument and callee-saved handling differences.
- FPU/MMX instructions (`fstenv`, `emms`) and SIMD ops (`movq`, `mova`, `pxor`, `por`, `packsswb`).

### Integration Role
This file is a correctness guard in `checkasm`: functions under test are called through these wrappers so ABI violations are surfaced during test/benchmark runs. It intentionally routes args via stack/register shuffles to catch fragile assumptions (e.g., accidental reliance on 32->64 zero-extension).

### Risks / Edge Cases
- `max_args` must stay synchronized with actual test-call usage and stack layout assumptions.
- ABI-specific paths are intricate; wrong offsets or register sets can cause false positives/negatives.
- `fstenv`-based x87 state check is legacy-sensitive and tightly coupled to expected FPU tag behavior.
- Sentinel-based detection is probabilistic (reduced collision chance, not impossible).
- Win64 extra XMM preservation check depends on correct use of `x6..x15` initialization and reduction logic.

### Study Notes
- Compare UNIX64 and WIN64 argument remapping blocks carefully; offsets differ significantly.
- `checked_call_emms` skips `fstenv` validation and unconditionally issues `emms` after call.
- `checked_call_float` skips MMX-cleanup validation (`%elifnidn %1, _float` branch logic).
- The wrapper preserves `rdx:rax` across failure reporting (`report_fail`) so function return values remain intact for the harness.

