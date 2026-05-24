# Research: sources/multimedia/ffmpeg/tests/checkasm/aarch64/checkasm.S

Source group: `group-023634-c3a9b380f21b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/checkasm/aarch64/checkasm.S`

**Purpose**
- AArch64-side support for FFmpeg `checkasm`: wraps tested asm functions to detect ABI violations (callee-saved register corruption) and stack clobbering, and provides a helper to intentionally dirty stack memory.

**Important symbols/config**
- `register_init`: fixed 64-bit pattern table used as expected values for preserved registers and as “garbage” seed values.
- `error_message_register` / `error_message_stack`: diagnostic strings passed to failure callback.
- `MAX_ARGS 15`: upper bound for arguments any tested asm function is assumed to use.
- `CLOBBER_STACK`: aligned byte count used by stack-clobber helper.
- `ARG_STACK`: aligned space for stack-passed args plus extra canary slot (`+16` includes canary reference area).

**Key functions**
- `checkasm_stack_clobber`:
  - Temporarily decrements `sp`, writes repeated `x0/x1` pairs, then restores original `sp`.
  - Effect: memory below stack pointer gets overwritten without changing caller-visible `sp`.
- `checkasm_checked_call`:
  - Saves frame pointer/link register plus callee-saved GPRs `x19-x28` and FP/SIMD regs `d8-d15`.
  - Initializes preserved regs from `register_init`, copies stack args for call setup, fills caller-saved regs `x8-x17` with garbage to avoid accidental dependencies.
  - Installs stack canary derived from first non-parameter stack slot (inverted value).
  - Calls target function pointer (`blr x12`) with up to 8 register args + copied stack args.
  - Post-call checks:
    - Stack canary unchanged (stack overwrite detection).
    - Preserved NEON/GPR registers match init table (`check_reg_neon`, `check_reg` macros).
  - On failure calls `checkasm_fail_func` with relevant error string; always restores saved state and returns.

**Dependencies**
- `libavutil/aarch64/asm.S` macros (`const`, `function`, `endfunc`, `movrel`, `X(...)` symbol handling).
- External C-visible callback symbol: `checkasm_fail_func`.
- Assumes AArch64 AAPCS64 register preservation rules.

**Integration role**
- Core low-level verifier used by `checkasm` tests when executing candidate asm routines on AArch64.
- Bridges high-level test harness and raw function pointers, enforcing ABI correctness beyond output-value checks.

**Risks / limitations**
- Hardcoded `MAX_ARGS=15`: mismatch with real call sites could break stack-arg handling.
- Offset math is tightly coupled to current wrapper stack layout; fragile to manual edits.
- Only checks classic FP/SIMD preserved regs (`d8-d15` / `q8-q15` view), not SVE state.
- Canary strategy depends on correctly supplied stack-arg count sentinel at expected stack slot.

**Study notes**
- Reconstruct stack layout around `x29` to understand all fixed offsets (`#16`, `#32`, etc.).
- Trace canary lifecycle: derive from stack slot -> invert/store -> reload/invert/compare.
- Note that wrapper preserves return values by stashing `x0/x1` around validation/failure path.
- Macro-based register comparison is vectorized for NEON then reduced to scalar OR-accumulator (`x3`).

