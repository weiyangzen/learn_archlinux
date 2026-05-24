# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/sync.expected

Source group: `group-021487-4f9feb7883f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/dp4a.asm`
- **Purpose:** Gen12 assembler test vectors for `dp4a`/`dp4a.sat` forms across signed/unsigned destination and source type combinations.
- **Important symbols/configuration:** `dp4a(8)` only, `align1 1Q`, explicit dependency controls (`@n`, `$n.dst`), mixed `D` vs `UD` operands, and saturation variant `dp4a.sat`.
- **Dependencies:** Depends on Intel EU ISA support for DP4A on Gen12 and the Mesa `brw` test harness that assembles and compares encodings.
- **Integration role:** Source side of asm↔binary golden tests; ensures parser + encoder preserve opcode, type bits, saturate flag, and dependency metadata.
- **Risks:** Easy to regress type/sign encoding (`D`/`UD`) and saturate bit; register overlap cases can hide bugs in hazard annotation handling.
- **Study notes:** Read alongside `dp4a.expected` line-by-line; focus on which byte changes when toggling `D`/`UD` or `.sat`.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/dp4a.expected`
- **Purpose:** Golden machine-code bytes for each `dp4a.asm` instruction.
- **Important symbols/configuration:** One 16-byte encoded instruction per line; near-identical lines isolate single-bitfield changes.
- **Dependencies:** Consumed by test runner comparing assembler output to expected hex.
- **Integration role:** Acts as regression lock for exact Gen12 encoding behavior.
- **Risks:** Brittle to intentional encoding-format updates; any mismatch fails tests even if semantic intent is unchanged.
- **Study notes:** Diff adjacent lines to infer bitfields for type/sign and `.sat`; useful for reverse-mapping encoder fields.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/send.asm`
- **Purpose:** Coverage for Gen12 `send`/`sendc` encoding across many message classes and descriptor styles.
- **Important symbols/configuration:** Indirect descriptors via `a0<0>UD`, immediate desc/exdesc forms, predicates (`+f1.0`, `+f0.0.any8h`), EOT cases, message targets (`hdc0/hdc1`, `sampler`, `urb`, `render`, `ts/btd`), SIMD8/16 and varying `mlen/ex_mlen/rlen`.
- **Dependencies:** Relies on message-descriptor decoding tables and send opcode encoding logic in `brw`.
- **Integration role:** Validates descriptor packing, SFID routing, control bits (`EOT`, `LastRT`), and source/destination register rules.
- **Risks:** High complexity in descriptor fields; indirect vs immediate descriptor paths can diverge; predicate/control flags are easy to misencode.
- **Study notes:** Group by message family first, then inspect how descriptor immediates map to the annotated `MsgDesc` text.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/send.expected`
- **Purpose:** Golden encodings for all `send.asm`/`sendc` cases.
- **Important symbols/configuration:** `31`-prefixed encodings for `send` and `32`-prefixed for `sendc` appear in this sample.
- **Dependencies:** Test harness byte-compare output.
- **Integration role:** Confirms exact packed instruction + descriptor words for each send variant.
- **Risks:** Descriptor bitfield layout changes cause widespread churn; failures can be noisy due to many tightly packed control bits.
- **Study notes:** Correlate each line index to `send.asm`; focus on desc/exdesc words at line end when validating message semantic changes.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/swsb.asm`
- **Purpose:** Tests SWSB (software scoreboarding) and dependency token encoding over ALU, math, and predicated instructions.
- **Important symbols/configuration:** Extensive use of `@n` (distance) and `$n`/`$n.dst` tokens, mixed exec sizes (`1Q/2Q/1H/2H/4Q`), scalar/vector ops, and math op variants (`cos/exp/sqrt/intdiv/intmod/inv/log/rsq/sin`).
- **Dependencies:** Depends on Gen12 SWSB-capable encoding paths in assembler/disassembler and hazard-annotation support.
- **Integration role:** Ensures scoreboard fields survive parse/encode/decode across diverse opcodes and operand types.
- **Risks:** SWSB semantics are subtle; token/distance mispack may still assemble but schedule incorrectly on hardware.
- **Study notes:** Partition file into three blocks (basic ALU, `math`, then `$n.dst` block) to isolate which bytes represent SWSB fields vs opcode fields.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/swsb.expected`
- **Purpose:** Golden bytes for `swsb.asm`, including dependency-control encodings.
- **Important symbols/configuration:** Dense instruction set with many near-neighbor variants; expected bytes encode both operation and SWSB state.
- **Dependencies:** Byte-for-byte comparison in test harness.
- **Integration role:** Regression net for scheduler-related encoding bits, especially across math and predicated instructions.
- **Risks:** Hard to debug by eye because opcode and SWSB changes are interleaved; false assumptions about token placement can mislead fixes.
- **Study notes:** Use paired diff against `swsb.asm` annotations (`@`, `$`) to build a local map of SWSB bit positions.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/sync.asm`
- **Purpose:** Focused tests for `sync` instruction forms (`nop`, `allwr`) and wait-distance encodings.
- **Important symbols/configuration:** Systematic sweep of `@1..@7` with `1N/3N/5N/7N`, plus larger exec-size forms (`nop(16)/(32)/(8)`) and `sync allwr(16)/(8)`.
- **Dependencies:** Gen12 sync opcode encoder and alignment/exec-size handling.
- **Integration role:** Verifies legal encodings for sync control and execution-size variants used by scheduler/barrier emission.
- **Risks:** Small field mistakes in wait-mode or distance bits can silently alter synchronization behavior.
- **Study notes:** This file is intentionally matrix-like; each row toggles one variable, making it ideal for bitfield mapping exercises.

## FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12/sync.expected`
- **Purpose:** Golden encodings for sync/wait-control cases from `sync.asm`.
- **Important symbols/configuration:** Repetitive patterns show stable opcode with selective byte changes for `@n`, N-mode (`1N/3N/5N/7N`), and `allwr`.
- **Dependencies:** Test harness comparison against assembler output.
- **Integration role:** Locks down synchronization encoding correctness for Gen12 backend.
- **Risks:** Because patterns are repetitive, copy/edit mistakes in expected data are easy to introduce and hard to notice without automated checks.
- **Study notes:** Track byte deltas across the four N-mode blocks first, then inspect final `allwr` lines for control-bit differences.

