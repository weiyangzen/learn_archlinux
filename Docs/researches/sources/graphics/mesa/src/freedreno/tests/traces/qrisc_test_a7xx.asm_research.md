# Research: sources/graphics/mesa/src/freedreno/tests/traces/qrisc_test_a7xx.asm

Source group: `group-020953-665026db9f18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/tests/traces/glxgears-a420.rd.gz`
- **Purpose:** Likely a captured Freedreno replay trace (`.rd.gz`) from running `glxgears` on Adreno A420; used as fixed regression input.
- **Important symbols/configuration:** No readable symbols in provided bytes (compressed binary payload only). Filename encodes workload (`glxgears`) and GPU target (`a420`).
- **Dependencies:** Trace replay/parse tooling in `freedreno/tests/traces` and whatever reader understands `.rd` stream format.
- **Integration role:** Acts as a golden workload artifact to validate replay, decoding, and driver behavior across changes.
- **Risks:** Opaque binary is hard to review; format/version drift can silently break tests; architecture-specific capture may not generalize.
- **Study notes:** Inspect with repo trace tools plus `gzip -dc` before deeper analysis; correlate with test harness that references this filename.

### FILE: `sources/graphics/mesa/src/freedreno/tests/traces/qrisc_test.asm`
- **Purpose:** Synthetic QRisc firmware source for assembler/disassembler regression; explicitly **not** intended to execute on GPU.
- **Important symbols/configuration:**
  - Firmware/jumptable headers: `[016ee001]`, `[#jumptbl]`, `.jumptbl`.
  - Extensive opcode label table (`CP_*`, `UNKN*`) mapping packet IDs.
  - Instruction coverage includes ALU ops, `cwrite/cread`, `sread/swrite`, `setsecure`, `bl/iret`, `(rep)`, `(xmovN)`, `(sds)`, branch-delay behavior.
  - `euclid` routine intentionally stresses compare/branch semantics.
- **Dependencies:** QRisc assembler/disassembler implementation, symbolic register/control definitions (`@REG_*`, `@MEM_*`, `%SP`, special regs like `$memdata`, `$regdata`, `$rem`).
- **Integration role:** Golden source to verify round-trip correctness: assemble -> compare binary, disassemble -> compare text.
- **Risks:** Delay-slot and conditional-branch semantics are subtle; unknown opcode placeholders can mask decode regressions; comments note incomplete modeling (e.g., pre-increment flag handling).
- **Study notes:** Track this file alongside reference binary/disassembly artifacts and jump-table generation logic; changes should be validated as strict round-trip diffs.

### FILE: `sources/graphics/mesa/src/freedreno/tests/traces/qrisc_test_a7xx.asm`
- **Purpose:** A7xx-specific variant of QRisc regression firmware, adding new ISA/features and multi-engine sections.
- **Important symbols/configuration:**
  - Header `[01730001]` plus `.section BV` and `.section LPAC` blocks, each with its own `[01000001]` + jump table.
  - A7xx controls: `@BV_INSTR_BASE`, `@BV_CNTL`, `@LPAC_INSTR_BASE`, `@LPAC_CNTL`.
  - Extra instruction coverage vs non-a7xx file: `bic`, `bfi`, `setbit`, `clrbit`, `ubfx`, `(peek)` and related semantics.
  - Alignment and layout controls: `.align 32`, trailing test word `[0100beef]`.
- **Dependencies:** Same QRisc toolchain as above, plus assembler support for multi-section emission and a7xx register/opcode definitions.
- **Integration role:** Validates a7xx assembler/disassembler support, section handling, and BV/LPAC firmware layout assumptions.
- **Risks:** Section offsets/alignment are brittle; duplicated opcode tables across main/BV/LPAC can drift; engine-base calculations are easy to break.
- **Study notes:** Compare with `qrisc_test.asm` to isolate a7xx deltas; verify per-section jump-table offsets and emitted binaries for all sections.

### FILE: `sources/graphics/mesa/src/freedreno/tests/traces/shadow.rd.gz`
- **Purpose:** Likely another captured replay trace (`shadow` workload) used as regression stimulus.
- **Important symbols/configuration:** No readable symbols in excerpt (compressed binary stream). Filename indicates scenario/workload identity.
- **Dependencies:** Same `.rd` replay/trace parser stack used by Freedreno trace tests.
- **Integration role:** Complements other traces (e.g., `glxgears-a420`) with different command stream behavior to widen regression coverage.
- **Risks:** Binary-only artifact is non-self-describing; capture provenance/tool version may be unclear; failures can be difficult to localize without decode tooling.
- **Study notes:** Decode with trace utilities before behavioral analysis; map this trace to the specific test entry that replays it to understand expected pass/fail criteria.

