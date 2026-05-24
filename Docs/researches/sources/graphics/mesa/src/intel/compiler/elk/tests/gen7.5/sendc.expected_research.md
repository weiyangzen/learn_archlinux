# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/sendc.expected

Source group: `group-021512-d3164b94a112`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/send.expected`
- Purpose: Golden machine-code output for a large `send` instruction test set on Gen7.5.
- Important symbols/configuration: Pure hex words (no inline annotations), with many repeated `31 ...` encodings indicating broad coverage of `send` forms, execution widths, predicates, and descriptor variants.
- Dependencies: Depends on the matching `send.asm` test input (not included here) and the Gen7.5 ELK assembler encoder rules.
- Integration role: Baseline used by test harness to detect any encoding regressions in complex message send paths.
- Risks: Very large/opaque golden data is hard to review; small descriptor-bit regressions can be hard to localize.
- Study notes: Useful as a byte-level oracle; pair with disassembly tooling or the source `.asm` test to understand which lines map to which semantic variant.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/sendc.asm`
- Purpose: Assembly-side test vectors for `sendc` (commit send) render-target writes on Gen7.5.
- Important symbols/configuration: Covers SIMD8/SIMD16, `LastRT`, `EOT`, predicates (`+f0.1`), dual-source (`DualSrcLow/High`), `Surface` indices (0..7), and varied `mlen` values (e.g., 4/5/6/7/8/9/10/11/12).
- Dependencies: Depends on ELK parser/encoder understanding of `sendc`, message descriptors (`MsgDesc`), register payload layout (`gN` sources), and Gen7.5 RT write encoding.
- Integration role: High-value semantic coverage for RT write descriptor bitfields and control flags.
- Risks: Descriptor literals are easy to miscompute; tests are sensitive to intended EOT/LastRT behavior and execution-size interactions.
- Study notes: The inline decoded comments are the key; they document intent and make this file the best entry point before reading `sendc.expected`.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/sendc.expected`
- Purpose: Golden encoded bytes for `sendc.asm`.
- Important symbols/configuration: Each line starts with opcode-class bytes for `sendc` (notably `32 ...`), matching the descriptor constants and flags in the `.asm`.
- Dependencies: One-to-one dependency on `sendc.asm` ordering; assembler output must match exactly.
- Integration role: Regression lock for binary encoding stability of `sendc` render messages.
- Risks: Reordering/editing `.asm` without regenerating expected output will cause noisy diffs.
- Study notes: Best read by diffing line-by-line with `sendc.asm` to learn field placement (exec size, predicate bits, descriptor immediate).

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/shl.asm`
- Purpose: Test vectors for `shl` instruction forms.
- Important symbols/configuration: Immediate and register shift counts; scalar/8/16 widths; `align1` and `align16`; mixed types (`D/UD/UW`); subregister/component addressing (`.x/.xy`); special regs (`a0`).
- Dependencies: ELK operand regioning/type rules and Gen7.5 shift encoding semantics.
- Integration role: Validates front-end parsing plus backend encoding for diverse shift-left operand forms.
- Risks: Regioning and type coercion in align16 forms are easy to break subtly.
- Study notes: Includes both typical vector shifts and edge-like control-register usage (`a0`) for coverage depth.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/shl.expected`
- Purpose: Golden bytes corresponding to `shl.asm`.
- Important symbols/configuration: Encodings begin with `09 ...`, consistent with `shl` opcode encoding in this ISA format.
- Dependencies: Strict positional mapping to `shl.asm`.
- Integration role: Detects regressions in shift-left opcode bits, region controls, and immediate/register source encoding.
- Risks: Hard to diagnose without decoding tools; minor regioning changes can alter many bits.
- Study notes: Useful to correlate align1 vs align16 lines and see exactly which bytes flip.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/shr.asm`
- Purpose: Test vectors for `shr` instruction forms.
- Important symbols/configuration: Immediate and register shift amounts; 1/8/16 exec sizes; align1/align16; flag/control modifiers (`NoDDChk`, `WE_all`); mixed destination strides/types including packed `UW`.
- Dependencies: ELK parser, regioning rules, type handling, and Gen7.5 right-shift semantics.
- Integration role: Complements `shl` coverage with right-shift-specific operand/modifier combinations.
- Risks: Packed halfword destinations (`<2>UW`) and mixed-type shift sources are common failure points.
- Study notes: Includes both scalar and vectorized forms with component swizzles, good for validating operand decoding logic.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/shr.expected`
- Purpose: Golden machine-code output for `shr.asm`.
- Important symbols/configuration: Encodings begin with `08 ...`, matching `shr` opcode family.
- Dependencies: One-to-one with `shr.asm` line order.
- Integration role: Binary-level guardrail for right-shift encoding behavior.
- Risks: Modifier bits (`NoDDChk`, predicates/control) can be easy to regress and difficult to spot manually.
- Study notes: Compare the two lines with same operands but different exec width (8 vs 16) to observe width bit placement.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/wait.asm`
- Purpose: Minimal tests for `wait` instruction on notification registers.
- Important symbols/configuration: Three `align16 WE_all 1N` waits on `n0.x`, `n0.y`, `n0.z`.
- Dependencies: Correct encoding of notify-register channel selection and wait opcode.
- Integration role: Sanity check for synchronization instruction emission.
- Risks: Small file with narrow coverage; does not test predicates or alternate widths.
- Study notes: Channel-switched triplet is useful for verifying subregister/channel encoding only.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/wait.expected`
- Purpose: Golden bytes for `wait.asm`.
- Important symbols/configuration: Three encodings starting with `30 ...`, each differing in channel-related fields.
- Dependencies: Must stay aligned with the 3 wait variants in `.asm`.
- Integration role: Guards wait opcode + channel encoding stability.
- Risks: Easy to overlook channel-bit regressions if only one variant is tested elsewhere.
- Study notes: Diffing the three lines isolates the channel selector bits.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/while.asm`
- Purpose: Test vectors for loop back-edge `while` instruction encoding.
- Important symbols/configuration: Includes align1/align16, exec 8/16, unconditional and predicated negative-flag forms (`-f0.0`, `-f0.0.x`), all targeting `LABEL0`.
- Dependencies: Branch target resolution (JIP displacement), predicate encoding, and align mode handling.
- Integration role: Validates control-flow encoding for loop constructs on Gen7.5.
- Risks: Relative offset calculation bugs are common, especially when instruction sizing/alignment changes.
- Study notes: Same label with multiple forms makes it easy to compare how only control bits and back-jump offsets differ.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/while.expected`
- Purpose: Golden bytes for `while.asm`.
- Important symbols/configuration: Encodings start with `27 ...`; trailing words show negative relative displacements (`fe ff`, `fc ff`, etc.) for backward jumps.
- Dependencies: Exact mapping to `while.asm` sequence and label resolution.
- Integration role: Regression detector for branch-distance and predicate-bit encoding.
- Risks: Any assembler change affecting instruction length can cascade into all branch offsets.
- Study notes: The progression of increasingly negative offsets reflects successive back-edges to the same label.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/xor.asm`
- Purpose: Test vectors for `xor` operation across align modes and widths.
- Important symbols/configuration: align16 component form, align1 vector/scalar forms, exec 8/16, register vs immediate (`0x3ff`) source variants.
- Dependencies: Integer ALU encoding, operand regioning, immediate encoding, and type rules.
- Integration role: Covers a core bitwise opcode with representative operand patterns.
- Risks: Immediate-vs-register source encoding and align16 swizzle/component handling are typical regression points.
- Study notes: Immediate mask cases (`0x3ff`) are useful canaries for literal encoding placement.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/xor.expected`
- Purpose: Golden machine-code output for `xor.asm`.
- Important symbols/configuration: Encodings begin with `07 ...`, consistent with `xor` opcode class.
- Dependencies: Line-by-line dependency on `xor.asm`.
- Integration role: Confirms stable binary encoding for bitwise XOR variants.
- Risks: Small set gives broad-but-not-exhaustive coverage; corner-region combinations may still be untested.
- Study notes: Comparing immediate vs register-source lines quickly reveals descriptor/immediate field differences.

