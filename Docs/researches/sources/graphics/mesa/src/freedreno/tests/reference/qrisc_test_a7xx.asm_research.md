# Research: sources/graphics/mesa/src/freedreno/tests/reference/qrisc_test_a7xx.asm

Source group: `group-020949-407f3a7aa00c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/tests/reference/qrisc_test.asm`
- **Purpose**: Human-readable reference microcode for A6xx QRISC CP firmware test path (`Version: 016ee001`), including jump-table bootstrap and a small set of implemented packet handlers.
- **Important symbols/config**:
  - Entry block loads packet jump table via `CP_SQE_INSTR_BASE` (`0x830`) and `@PACKET_TABLE_WRITE`.
  - Implemented handlers include `CP_ME_INIT`, `CP_MEM_WRITE`, `CP_SCRATCH_WRITE`, `CP_SET_DRAW_STATE`, `CP_SET_BIN_DATA5`, `CP_SET_SECURE_MODE`, `CP_REG_RMW`, `CP_MEMCPY`, `CP_MEM_TO_MEM`, `IN_PREEMPT`.
  - Helper routines: `fxn59` (intentional spin loop) and `fxn63` (iterative compare/subtract routine used by `CP_REG_RMW`).
  - Large label list (`CP_*`, `UNKN*`) mostly aliases to shared fallback tail (`waitin; mov $01, $data`), indicating unimplemented/no-op coverage for test dispatch.
- **Dependencies**:
  - QRISC ISA features (`cwrite`, `cread`, `load/store`, `setsecure`, branch/call/ret, repeat prefixes).
  - Freedreno CP register model (`@REG_READ_ADDR`, `@MEM_READ_*`, `@LOAD_STORE_HI`, etc.).
- **Integration role**: Golden assembly reference used to validate assembler/disassembler/fw packing and packet dispatch behavior for A6xx test infrastructure.
- **Risks**:
  - Many packet opcodes are stubs; accidental reliance on these paths in broader tests can mask real behavior.
  - Spin-loop path (`fxn59`) can hang if preemption/control assumptions change.
  - Register constants are hardware-generation-specific.
- **Study notes**:
  - Focus first on bootstrap/jumptable population and `CP_REG_RMW` (widest ISA coverage).
  - Compare implemented handler set against runtime packet traces to detect untested opcodes.

### `sources/graphics/mesa/src/freedreno/tests/reference/qrisc_test.fw`
- **Purpose**: Binary firmware artifact corresponding to `qrisc_test.asm` (A6xx), stored as reference output.
- **Important symbols/config**:
  - Not symbolized in-file; structure is opaque bytes with embedded version/signature-like fields matching ASM header patterns.
- **Dependencies**:
  - Consumed by freedreno test tooling that loads/verifies firmware blobs.
  - Implicit dependency on assembler encoding stability.
- **Integration role**: Regression oracle for binary output; confirms text ASM compiles to expected bytes.
- **Risks**:
  - Binary diffs are hard to review manually.
  - Format/endianness misunderstandings can produce false-positive regressions.
- **Study notes**:
  - Validate alongside ASM via deterministic assembler output checks.
  - Use disassembly round-trip when investigating mismatches.

### `sources/graphics/mesa/src/freedreno/tests/reference/qrisc_test_a7xx.asm`
- **Purpose**: A7xx reference microcode (`Version: 01730001`) expanding A6xx flow with BV/LPAC support and newer instruction coverage.
- **Important symbols/config**:
  - Main entry still builds packet table from `CP_SQE_INSTR_BASE`, then additionally configures `@BV_INSTR_BASE/@BV_CNTL` and `@LPAC_INSTR_BASE/@LPAC_CNTL`.
  - `CP_REG_RMW` adds A7xx-era ops (`bic`, `bfi`, `setbit`, `clrbit`, `ubfx`, `peek` usage).
  - Includes separate `.section BV` and `.section LPAC`, each with its own `[01000001]` header and jump-table bootstrap.
  - As with A6xx, most labels map to generic wait/return stub paths.
- **Dependencies**:
  - A7xx QRISC ISA and register interface.
  - Multi-engine CP environment (SQE + BV + LPAC).
- **Integration role**: Golden source for A7xx assembler output and dispatch semantics across multiple microcode sections.
- **Risks**:
  - Cross-section base-address math (`+0x200` offsets) is fragile if layout assumptions change.
  - Stub-heavy opcode map can overstate practical coverage.
  - Security/preemption code paths (`setsecure`, `IN_PREEMPT`) remain sensitive to control-flow assumptions.
- **Study notes**:
  - Track deltas vs A6xx: new instructions, new packet names (`CP_EVENT_WRITE7`, timestamps, thread/scope controls).
  - Verify BV/LPAC jump-table parity with main section to catch divergence.

### `sources/graphics/mesa/src/freedreno/tests/reference/qrisc_test_a7xx.fw`
- **Purpose**: Compiled binary reference for A7xx ASM (including main/BV/LPAC sections).
- **Important symbols/config**:
  - Opaque byte stream; contains multiple embedded blocks consistent with multi-section ASM layout.
- **Dependencies**:
  - Assembler/loader behavior for A7xx and sectioned firmware images.
- **Integration role**: Golden binary used for regression checks against expected A7xx firmware encoding.
- **Risks**:
  - Multi-section blobs increase chance of offset/alignment regressions that are non-obvious in raw hex.
  - Hard to audit semantically without disassembly tooling.
- **Study notes**:
  - When failures occur, bisect by section (main vs BV vs LPAC) rather than blob-wide diff only.
  - Keep ASM/FW version headers synchronized during updates.

### `sources/graphics/mesa/src/freedreno/tests/reference/shadow.log`
- **Purpose**: Runtime/reference rendering log summarizing blit and bin-render batches, render targets, formats, and resolve state.
- **Important symbols/config**:
  - Shows multiple `Blit` records with MRT addresses/sizes (`256x144`, `480x272`) and `FMT6_16_UNORM`.
  - Two `Batch` records with draw counts, bin sizes (`768x320`, `640x192`), depth flags (`DEPTHTEST DEPTHWRITE`), and MRT/SRC surfaces including `FMT6_Z24_UNORM_S8_UINT` and `FMT6_8_8_8_8_UNORM`.
  - Contains `NULL BATCH!` marker, likely expected in some transitions.
- **Dependencies**:
  - Generated by freedreno shadow/debug tracing path during test execution.
  - Coupled to GMEM/binning and surface bookkeeping.
- **Integration role**: Behavioral reference log for comparing execution/output structure across runs or driver changes.
- **Risks**:
  - Physical addresses vary by run/environment; naive diffing may be noisy.
  - `NULL BATCH!` may be benign or a symptom depending on expected sequence.
- **Study notes**:
  - Diff by semantic fields (draw count, modes, formats, resolve flags) rather than raw addresses.
  - Correlate log phases with packet handlers/microcode coverage to spot missing command-path execution.

