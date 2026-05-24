# Research: sources/multimedia/ffmpeg/tests/checkasm/arm/checkasm.S

Source group: `group-023635-3b508a3c555c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/ffmpeg/tests/checkasm/arm/checkasm.S](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/tests/checkasm/arm/checkasm.S)

**Purpose**
- ARM assembly wrapper used by FFmpeg `checkasm` to call test targets and verify ABI cleanliness after the call.
- Detects clobbers of callee-saved GPRs, VFP callee-saved registers, FPSCR (with masked exceptions), and stack corruption.

**Important symbols / configuration**
- `register_init`: fixed 64-bit pattern table used as expected values for preserved registers.
- Error strings: `error_message_fpscr`, `error_message_gpr`, `error_message_vfp`, `error_message_stack`.
- `MAX_ARGS` = `15`: maximum supported argument count for wrapped asm calls.
- `ARG_STACK`, `ARG_STACK_A`: stack-frame sizing/alignment helpers (8-byte alignment + canary storage).
- Macro `clobbercheck variant`: generates wrapper functions:
  - `checkasm_checked_call_vfp` (when `HAVE_VFP || HAVE_NEON`)
  - `checkasm_checked_call_novfp` (always)
- Build-time conditionals:
  - `HAVE_VFP`, `HAVE_NEON`
  - `__APPLE__` special-case: skips `r9` preservation check due to iOS ABI volatility.
- Top-of-file FPU override (`.fpu vfp`) intentionally rejects NEON instructions in this source.

**Dependencies**
- Includes `libavutil/arm/asm.S` for assembler macros (`const`, `function`, `endfunc`, `movrel`, etc.).
- Calls external `checkasm_fail_func` on any preservation failure.
- Assumes ARM EABI/AAPCS calling conventions and VFP register behavior.

**Integration role**
- Sits between C checkasm harness and candidate asm routines.
- Repackages arguments from wrapper call layout to target-call layout, executes target via `blx`, then validates post-call state.
- Produces targeted failure messages so checkasm can report exactly what ABI rule was broken.

**Risks / caveats**
- Hard limit of 15 args; harness/callee mismatch beyond this is unsupported.
- Stack-canary check validates one derived sentinel location; broad stack corruption may evade this exact check pattern.
- FPSCR check masks some bits (0–4, 7, top 5 bits), so changes there are tolerated by design.
- `r9` behavior differs across platforms (`__APPLE__` path), so cross-platform expectations must stay aligned with ABI.
- NEON-disabled assembly context here is intentional; accidental NEON usage in this file would fail assembly.

**Study notes**
- Wrapper prologue saves ABI-preserved state, seeds registers from `register_init`, forwards args, calls target, then compares state.
- VFP variant checks `d8-d15` individually and restores original FPSCR on return.
- Inferred calling contract: wrapper receives function pointer in `r0`; actual target args are sourced from `r2/r3` plus stack slots.

