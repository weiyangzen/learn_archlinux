# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfrev.expected

Source group: `group-021511-923b93f17988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/add.asm`
- **Purpose:** Exhaustive `add` opcode coverage on Gen7.5 across scalar/vector, integer/float/DF, saturate, predicates, condition modifiers (`.l/.nz`), negation, swizzles, immediates, and `a0` addressing updates.
- **Key symbols/config:** `g*`, `a0`, `f0.0`; `align1/align16`, `1Q/1H/1N`; `NoDDClr/NoDDChk`, `WE_all`.
- **Integration/risks/study:** Feeds assembler encode tests; high sensitivity to regioning, type reinterpretation, and flag-write semantics (easy regression point).

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/add.expected`
- **Purpose:** Golden machine-code bytes for every `add.asm` case.
- **Dependency/integration:** Compared byte-for-byte by test harness against assembler output.
- **Risks/study:** Any encoder field change (exec size, predicate, swizzle, immediate packing) invalidates lines; useful for opcode-diff debugging.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/and.asm`
- **Purpose:** `and` bitwise coverage for UD/UW/D operands, mask constants, null dest flag-only forms, and `.z/.nz` condition updates.
- **Key symbols/config:** `null`, `a0`, `f0.0`, mixed alignments, subregister ops.
- **Integration/risks/study:** Validates boolean/bitmask encoding and compare-like flag behavior from logical ops.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/and.expected`
- **Purpose:** Golden encodings for all `and` variants.
- **Integration:** Ground truth for assembler regression tests.
- **Risk/study:** Immediate-width/type mismatches (UW vs UD) are common failure modes.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/asr.asm`
- **Purpose:** Arithmetic shift-right (`asr`) coverage with immediate and register shift counts, signed behavior, and predicate-based flag setting.
- **Key symbols/config:** negative source modifiers, `.nz`, `null` destination tests, align1/align16.
- **Integration/risks/study:** Ensures signed shift semantics are encoded correctly (especially with W sources and negation).

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/asr.expected`
- **Purpose:** Expected bytes for `asr` test cases.
- **Integration:** Verifies opcode/control bits for shift and condition forms.
- **Risk/study:** Predicate/control-bit regressions are easy to miss without this golden map.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfe.asm`
- **Purpose:** Bitfield extract (`bfe`) coverage for signed/unsigned and SIMD8/SIMD16 align16 forms.
- **Key symbols/config:** 3-source instruction with varying destination types.
- **Integration/risks/study:** Validates complex 3-source operand packing and signedness handling.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfe.expected`
- **Purpose:** Golden encodings for `bfe`.
- **Integration:** Confirms 3-source layout and exec-size bits.
- **Risk/study:** 3-source instruction encoding is brittle; useful as a strict reference.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfi1.asm`
- **Purpose:** `bfi1` coverage in align16 and align1 forms.
- **Key symbols/config:** register and subregister sourcing, SIMD8 quarter selection.
- **Integration/risks/study:** Tests single-variant bitfield insert path and region interpretation.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfi1.expected`
- **Purpose:** Expected bytes for `bfi1` cases.
- **Integration:** Golden output for opcode/form selection.
- **Risk/study:** Quarter-control (`1Q/2Q`) encoding errors show up here.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfi2.asm`
- **Purpose:** `bfi2` (3-source) coverage with two quarter variants.
- **Key symbols/config:** align16 3-source operand swizzles and register groups.
- **Integration/risks/study:** Confirms second bitfield insert opcode path.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfi2.expected`
- **Purpose:** Golden `bfi2` encoding lines.
- **Integration:** Byte-level reference for 3-source emission.
- **Risk/study:** Source-slot ordering regressions are caught here.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfrev.asm`
- **Purpose:** Bit-reverse instruction coverage across align1/align16 and SIMD8/16.
- **Key symbols/config:** pure unary op on UD data.
- **Integration/risks/study:** Verifies unary integer functional op encoding.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/bfrev.expected`
- **Purpose:** Golden encodings for `bfrev`.
- **Integration:** Keeps unary-op opcode mapping stable.
- **Risk/study:** Useful for distinguishing from nearby integer unary ops.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/break.asm`
- **Purpose:** Control-flow `break` coverage with JIP/UIP labels, predicates, and align1/align16 forms.
- **Key symbols/config:** `LABEL*`, `(+f0.0)` and component predicate `.x`.
- **Integration/risks/study:** Validates branch target patching and IF/loop-flow control encoding.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/break.expected`
- **Purpose:** Expected branch encodings with resolved relative offsets.
- **Integration:** Confirms assembler label resolution and control fields.
- **Risk/study:** Off-by-one offset bugs surface immediately.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cbit.asm`
- **Purpose:** Count-bits (`cbit`) unary integer op coverage in align1/align16.
- **Key symbols/config:** SIMD8/16 and source layout differences.
- **Integration/risks/study:** Checks correct opcode selection for population-count-like op.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cbit.expected`
- **Purpose:** Golden bytes for `cbit`.
- **Integration:** Ensures stable emission across align modes.
- **Risk/study:** Helps separate from nearby unary opcodes (`fbl`, `lzd`, etc.).

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cmp.asm`
- **Purpose:** Very broad `cmp` matrix across condition codes (`z/nz/g/ge/l/le`), types (D/UD/F/DF), predicates, abs/neg modifiers, scalar/vector regions, and null/real destinations.
- **Key symbols/config:** heavy use of `f0.0/f0.1`, switch flag, immediate constants, swizzles, align1/align16.
- **Integration/risks/study:** Core correctness test for compare lowering; high regression risk due to condition-code and type interactions.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cmp.expected`
- **Purpose:** Large golden map for every compare variant in `cmp.asm`.
- **Integration:** Primary reference for condition-modifier and predicate encoding correctness.
- **Risk/study:** Any refactor in compare encode/flag plumbing will churn many lines; good for bisecting specific condition-code bugs.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cont.asm`
- **Purpose:** `cont` (continue) control-flow instruction coverage with label targets in align1/align16.
- **Key symbols/config:** JIP/UIP label patching.
- **Integration/risks/study:** Ensures loop-control continuation encoding and target resolution.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/cont.expected`
- **Purpose:** Expected encoded `cont` instructions with concrete offsets.
- **Integration:** Verifies relative branch math.
- **Risk/study:** Shared risk model with `break/if/else/endif`.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dim.asm`
- **Purpose:** Double-precision immediate move-like op (`dim`) coverage for DF constants in align16/align1.
- **Key symbols/config:** 64-bit immediates (`1F`, `6F`) and execution widths (`4`, `1`).
- **Integration/risks/study:** Checks 64-bit immediate packing and DF typing in encoder.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dim.expected`
- **Purpose:** Golden DF immediate encodings.
- **Integration:** Confirms 64-bit literal endianness/placement.
- **Risk/study:** DF immediate packing errors are subtle; this is a direct guardrail.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp2.asm`
- **Purpose:** Dot-product-2 coverage with channel masks and dependency-control flags.
- **Key symbols/config:** `.x/.yz/.w` destinations, swizzles, `NoDDClr/NoDDChk`.
- **Integration/risks/study:** Validates vector ALU 2-source math op with channel control bits.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp2.expected`
- **Purpose:** Expected bytes for `dp2` variants.
- **Integration:** Locks opcode/function-control and swizzle fields.
- **Risk/study:** Channel mask encoding mistakes show quickly.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp3.asm`
- **Purpose:** `dp3` coverage including saturate and conditional form (`dp3.le`).
- **Key symbols/config:** multi-channel swizzles and align16 register-region syntax.
- **Integration/risks/study:** Tests 3-component dot-product semantics and condition-modifier support.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp3.expected`
- **Purpose:** Golden encodings for `dp3`.
- **Integration:** Verifies function-control for `sat` and compare-modified versions.
- **Risk/study:** Mixed modifier combinations are common breakpoints.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp4.asm`
- **Purpose:** `dp4` coverage with swizzled sources, saturate, and immediate source variant.
- **Key symbols/config:** varying destination channels and NoDD flags.
- **Integration/risks/study:** Ensures 4-component dot-product opcode path stays correct.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dp4.expected`
- **Purpose:** Expected machine bytes for `dp4`.
- **Integration:** Golden output for channel/mask and sat flag mapping.
- **Risk/study:** Immediate-vs-register source form can regress silently.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dph.asm`
- **Purpose:** Homogeneous dot-product (`dph`) coverage including `.sat`.
- **Key symbols/config:** `.xyzx` source swizzles and channel destinations.
- **Integration/risks/study:** Validates special dph source interpretation and encoding.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/dph.expected`
- **Purpose:** Golden bytes for `dph`.
- **Integration:** Confirms dph-specific function selector and modifiers.
- **Risk/study:** Close to `dp4` forms; selector confusion is a risk.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/else.asm`
- **Purpose:** `else` control-flow opcode coverage for align16 and align1/SIMD8/16.
- **Key symbols/config:** JIP target label only.
- **Integration/risks/study:** Checks IF/ELSE block patching behavior.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/else.expected`
- **Purpose:** Resolved encodings for `else` offsets.
- **Integration:** Guards control-flow offset calculation.
- **Risk/study:** Offset or alignment-specific branch encoding regressions.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/endif.asm`
- **Purpose:** `endif` coverage with align1 and align16 forms.
- **Key symbols/config:** JIP label patching.
- **Integration/risks/study:** Validates structured control-flow closure encoding.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/endif.expected`
- **Purpose:** Golden `endif` bytes.
- **Integration:** Ensures consistent label resolution.
- **Risk/study:** Offsets depend on surrounding sequence; fragile to assembler logic changes.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/f16to32.asm`
- **Purpose:** Half-float to float conversion coverage for SIMD8/16.
- **Key symbols/config:** UW source regioning (`<16,8,2>`) and F destination.
- **Integration/risks/study:** Tests conversion opcode and packed half unpacking interpretation.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/f16to32.expected`
- **Purpose:** Expected bytes for `f16to32`.
- **Integration:** Validates conversion functional opcode and exec size.
- **Risk/study:** Regioning/stride misencode can corrupt conversion lane mapping.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/f32to16.asm`
- **Purpose:** Float-to-half conversion coverage (`f32to16`) for SIMD8/16.
- **Key symbols/config:** W destination with stride `<2>`.
- **Integration/risks/study:** Ensures down-conversion opcode and destination packing rules.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/f32to16.expected`
- **Purpose:** Golden output bytes for `f32to16`.
- **Integration:** Assembler verification for conversion lowering.
- **Risk/study:** Destination type/stride fields are frequent source of subtle errors.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/fbh.asm`
- **Purpose:** Find-bit-high (`fbh`) coverage across align16 and align1 widths.
- **Key symbols/config:** signed integer unary op.
- **Integration/risks/study:** Validates opcode mapping distinct from `fbl/lzd/cbit`.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/fbh.expected`
- **Purpose:** Expected bytes for `fbh`.
- **Integration:** Regression guard for integer unary op emission.
- **Risk/study:** Easy to regress by opcode table shifts.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/fbl.asm`
- **Purpose:** Find-bit-low (`fbl`) coverage for GRF and flag register (`f1`) sources of UB/UW.
- **Key symbols/config:** scalar WE_all forms, align1/align16.
- **Integration/risks/study:** Confirms non-GRF source class handling plus normal GRF forms.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/fbl.expected`
- **Purpose:** Golden encodings for all `fbl` variants.
- **Integration:** Verifies source-file/flag register encoding paths.
- **Risk/study:** Special source register class encoding is fragile.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/frc.asm`
- **Purpose:** Fraction (`frc`) op coverage with sat, scalar-channel, align1/align16 forms.
- **Key symbols/config:** NoDD flags and mixed region syntax.
- **Integration/risks/study:** Checks float unary math emission and modifier bits.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/frc.expected`
- **Purpose:** Expected bytes for `frc` cases.
- **Integration:** Golden for sat/non-sat and channel forms.
- **Risk/study:** Dependency-control flag encoding must match exactly.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/halt.asm`
- **Purpose:** `halt` control instruction coverage with predication (`-f0.1.any4h`) and SIMD8/16.
- **Key symbols/config:** JIP/UIP same-label usage.
- **Integration/risks/study:** Validates termination control-flow encoding and predicate mode bits.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/halt.expected`
- **Purpose:** Golden `halt` bytes including predicate-control variants.
- **Integration:** Ensures special control instruction encoding stability.
- **Risk/study:** Predicate control nibble errors are high impact.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/if.asm`
- **Purpose:** `if` control-flow coverage for positive/negative predicates, component predicates, align1/align16, SIMD8/16, and varied JIP/UIP.
- **Key symbols/config:** `f0.0` tests, nested labels.
- **Integration/risks/study:** Critical for structured CF lowering and branch fixups.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/if.expected`
- **Purpose:** Expected encodings with resolved branch offsets for `if` forms.
- **Integration:** Baseline for predicate and target encoding.
- **Risk/study:** Offset and predicate polarity regressions are common.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/lrp.asm`
- **Purpose:** Linear interpolation (`lrp`) 3-source op coverage with sat and SIMD8/16.
- **Key symbols/config:** align16 3-source format and register regioning.
- **Integration/risks/study:** Ensures proper 3-source arithmetic opcode emission.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/lrp.expected`
- **Purpose:** Golden `lrp` encodings.
- **Integration:** Verifies 3-source packing and sat modifier.
- **Risk/study:** Field placement errors in 3-source instructions are hard to debug without this.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/lzd.asm`
- **Purpose:** Leading-zero detect (`lzd`) coverage for align16 and align1 SIMD8/16.
- **Key symbols/config:** subregister read forms (`g2.4`, `g3.1`).
- **Integration/risks/study:** Tests integer unary-function opcode and subregister selection.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/lzd.expected`
- **Purpose:** Expected bytes for `lzd`.
- **Integration:** Golden for unary integer op with subregister addressing.
- **Risk/study:** Subregister field encoding mistakes are common.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mach.asm`
- **Purpose:** `mach` multiply-high/accumulator-write coverage with signed/unsigned, immediates, register pairs, align1/align16, and explicit `AccWrEnable`.
- **Key symbols/config:** `acc0`, `null`, immediate constants (`0xaaaaaaab`, `1431655766`), quarter controls.
- **Integration/risks/study:** Validates accumulator side effects and special execution-control bit handling.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mach.expected`
- **Purpose:** Golden encodings for `mach` including `AccWrEnable`.
- **Integration:** Confirms accumulator destination class and control-bit emission.
- **Risk/study:** Accumulator-path regressions impact integer division/magic multiply sequences.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mad.asm`
- **Purpose:** Extensive `mad` 3-source arithmetic matrix: sat, condition modifiers (`le/ge/l/nz`), neg/abs combos, swizzle/channel masks, align16 SIMD8/16.
- **Key symbols/config:** heavy 3-source regioning and dependency controls.
- **Integration/risks/study:** Core stress test for 3-source encoding and modifier interaction.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mad.expected`
- **Purpose:** Large golden byte table for `mad` variants.
- **Integration:** Reference for verifying complex 3-source encoding logic.
- **Risk/study:** Small encoder refactors can create wide churn; this file is a high-value regression detector.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/math.asm`
- **Purpose:** SEND-like math-function instruction coverage (`sqrt/inv/intmod/pow/log/cos/sin/exp/intdiv/rsq`) with sat and align1/align16 modes.
- **Key symbols/config:** function selector via `math` mnemonic, null secondary source for unary ops, predicates/abs where applicable.
- **Integration/risks/study:** Tests special math opcode/function-control encoding and operand conventions.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/math.expected`
- **Purpose:** Golden encodings for all math-function forms.
- **Integration:** Guards function selector bits, sat bits, and operand-mode fields.
- **Risk/study:** Unary/binary math selector mix-ups are common regression vectors.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mov.asm`
- **Purpose:** Very broad `mov` matrix covering immediate/register/indirect moves, type reinterpretation, predicates, sat, flag register moves, vector swizzles, DF/UD/F/D/W/B/UB/UW forms.
- **Key symbols/config:** `g*`, `a0`, `f0/f1`, `acc0`, `null`, align1/align16, `NoDD*`, `WE_all`, regioning corner cases.
- **Integration/risks/study:** Foundational encoder validation file; highest chance to catch type/region/predicate bugs.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mov.expected`
- **Purpose:** Massive golden byte corpus for all `mov` permutations.
- **Integration:** Primary byte-level oracle for move/type conversion and control-bit behavior.
- **Risk/study:** Any generic operand encoding change will likely surface here first.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mul.asm`
- **Purpose:** `mul` coverage across float/int, accumulator destinations, sat/l condition forms, mixed immediate types, vector swizzles, and align1/align16 widths.
- **Key symbols/config:** `acc0`, `null`, `.l/.nz/.sat`, constants (`0.5`, `0.25`, magic integers), NoDD flags.
- **Integration/risks/study:** Validates multiply opcode family including low/high behavior and flag updates.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/mul.expected`
- **Purpose:** Golden encodings for all multiply variants.
- **Integration:** Ensures consistent integer/float mul encoding and modifier bits.
- **Risk/study:** Immediate typing and accumulator destination encoding are high-risk areas.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/not.asm`
- **Purpose:** Bitwise `not` unary coverage with align1/align16 and `.nz` flag update.
- **Key symbols/config:** abs-modified source in align16 case, null destination flag-only form.
- **Integration/risks/study:** Confirms unary logical inversion encoding and condition write.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/not.expected`
- **Purpose:** Expected bytes for `not`.
- **Integration:** Regression reference for opcode and flag-modifier bits.
- **Risk/study:** Modifier compatibility (e.g., abs) is a useful edge-case check.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/or.asm`
- **Purpose:** `or` logical op coverage including immediate masks, register-register forms, predicated execution, flag writes, and sub-byte/word operations.
- **Key symbols/config:** `a0`, `f0.0`, `null`, mixed UD/UW/UB typing and align modes.
- **Integration/risks/study:** Verifies OR-specific encoding and condition-modifier behavior.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/or.expected`
- **Purpose:** Golden machine bytes for OR cases.
- **Integration:** Ensures predicate and immediate encodings remain stable.
- **Risk/study:** Byte/word lane ops are easy to misencode.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/pln.asm`
- **Purpose:** Plane equation instruction (`pln`) coverage with sat and compare-modified forms (`g/l/nz`) across SIMD8/16.
- **Key symbols/config:** align1-only tests with scalar coeff source + vector coord source.
- **Integration/risks/study:** Validates special ALU function-control for pln and condition flags.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/pln.expected`
- **Purpose:** Expected bytes for `pln` variants.
- **Integration:** Golden for sat/condition modifiers on this opcode.
- **Risk/study:** Condition-modifier mapping on non-cmp ops can regress.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rndd.asm`
- **Purpose:** Round-down (`rndd`) coverage with sat and `.z` flag forms in align1/align16.
- **Key symbols/config:** channel-targeted writes, null flag-only ops.
- **Integration/risks/study:** Tests unary float rounding opcode and condition behavior.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rndd.expected`
- **Purpose:** Golden encodings for `rndd`.
- **Integration:** Verifies round-mode selector and sat/flag bits.
- **Risk/study:** Round op family often shares encoder paths; this isolates `rndd`.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rnde.asm`
- **Purpose:** Round-even (`rnde`) coverage for align1/align16.
- **Key symbols/config:** SIMD8/16 and vector-channel destination.
- **Integration/risks/study:** Confirms rnde function selector distinct from rndd/rndz.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rnde.expected`
- **Purpose:** Expected bytes for `rnde`.
- **Integration:** Golden check for round-even encoding.
- **Risk/study:** Useful for decoder/encoder cross-check of round opcode IDs.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rndz.asm`
- **Purpose:** Round-toward-zero (`rndz`) coverage in align16 and align1 SIMD8/16.
- **Key symbols/config:** scalar and packed-source forms.
- **Integration/risks/study:** Completes round-function family coverage.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/rndz.expected`
- **Purpose:** Golden bytes for `rndz`.
- **Integration:** Validates function selector and control bits.
- **Risk/study:** Prevents accidental opcode aliasing with other round modes.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/sel.asm`
- **Purpose:** Extensive `sel` coverage: predicated/unpredicated, compare modes (`l/ge`), sat, abs/neg, scalar/vector swizzles, immediate selections, SIMD8/16.
- **Key symbols/config:** `f0/f1` predicate variants (`any4h/all4h/.x/.y/.z`), mixed types UD/D/F.
- **Integration/risks/study:** High-value test for predication + compare-control interactions on select operations.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/sel.expected`
- **Purpose:** Golden byte table for all `sel` forms.
- **Integration:** Ensures predicate control, condition selection, and source modifiers encode correctly.
- **Risk/study:** Predicate-mode bitfields are dense; this file catches subtle control regressions.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/send.asm`
- **Purpose:** Extremely broad `send` message descriptor coverage for Gen7.5 across URB, sampler, data port, gateway/barrier, pixel interp, const, typed/untyped reads/writes, atomic ops, and EOT forms.
- **Key symbols/config:** explicit immediate descriptors (and indirect via `a0`), `mlen/rlen`, surface/sampler IDs, SIMD8/16 and SIMD4x2 forms, predicates (`+f1.0`), JIT-like descriptor variants.
- **Integration/risks/study:** Central integration test for message descriptor encoding/decoding; highest complexity and most fragile area due to many sub-protocols.

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7.5/send.expected`
- **Purpose:** Massive golden corpus of encoded `send` instructions matching each descriptor comment in `send.asm`.
- **Integration:** Canonical byte-level oracle for message descriptor packing, exec-size coupling, predicate bits, and EOT handling.
- **Risk/study:** Any descriptor-field layout change will cause wide fallout; best file for targeted study of protocol-specific bitfields (sampler vs URB vs dataport vs atomics).

