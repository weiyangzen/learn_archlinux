# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sends.expected

Source group: `group-021489-21f2ef0b3a7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/add.asm`
- Purpose: source-side coverage for `add` on Gen9 across scalar/vector widths, int/uint/float/double, immediates, regioning, predicates, saturation, and flag writes.
- Important symbols/config: `add.sat`, `add.z`, `add.le`, `(+f0.0)`, `align1/align16`, `1Q/1H/2Q/2H`, `WE_all`, null/a0/f0 destinations, subregister addressing.
- Integration/risks/study: assembled and checked against `add.expected`; high regression value for encoding + flag semantics, but brittle to intentional encoding/layout changes.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/add.expected`
- Purpose: golden machine-code bytes for `add.asm`.
- Important symbols/config: each 16-byte row is one encoded instruction; captures opcode/control bits for exec size, predicate, condition modifier, type, and immediate layout.
- Integration/risks/study: acts as strict oracle in test harness; main risk is stale goldens after legitimate backend changes.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/and.asm`
- Purpose: validates `and` encoding/semantics for masks, bit tests, complements, and flag side effects (`.z/.nz`).
- Important symbols/config: includes scalar and SIMD forms, `null` destination compare-style usage, `~` source modifier, immediate masks (`0x1f`, `0xff`, etc.), and Q/UQ variants.
- Integration/risks/study: paired with `and.expected`; good for studying predicate generation from logical ops and typed regioning.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/and.expected`
- Purpose: golden encodings for `and.asm`.
- Important symbols/config: rows preserve exact control + operand encoding for complemented sources and conditional writes.
- Integration/risks/study: byte-level regression oracle; easy to break with descriptor/packing refactors.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/asr.asm`
- Purpose: checks arithmetic right shift (`asr`) encoding with immediates and flag updates.
- Important symbols/config: signed `D` behavior, negated `W` source, `.nz.f0.0` with `null` destination, SIMD8 and SIMD16.
- Integration/risks/study: validates sign-propagating shift semantics and condition code generation.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/asr.expected`
- Purpose: binary oracle for `asr.asm`.
- Important symbols/config: captures opcode/control deltas between plain and conditional (`.nz`) variants.
- Integration/risks/study: protects assembler bit packing for shift-immediate and source negation.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfe.asm`
- Purpose: tests bit-field extract (`bfe`) for signed/unsigned and SIMD8/16.
- Important symbols/config: align16 ternary form (width/offset/src), both `UD` and `D`.
- Integration/risks/study: important for ternary operand encoding correctness.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfe.expected`
- Purpose: golden bytes for `bfe`.
- Important symbols/config: verifies compact align16 ternary encoding and type bits.
- Integration/risks/study: catches operand-order or type-field regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfi1.asm`
- Purpose: validates `bfi1` (bitfield insert helper op) encoding.
- Important symbols/config: SIMD8/16 align1 forms with signed inputs, unsigned destination.
- Integration/risks/study: paired oracle ensures opcode selection and operand typing stay stable.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfi1.expected`
- Purpose: encoded outputs for `bfi1.asm`.
- Important symbols/config: confirms execution-size-specific control bits.
- Integration/risks/study: strict binary baseline.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfi2.asm`
- Purpose: validates `bfi2` 4-source align16 variant.
- Important symbols/config: SIMD8 and SIMD16 with `UD` sources/destination.
- Integration/risks/study: ensures multi-source operand packing for this opcode.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfi2.expected`
- Purpose: golden encoding for `bfi2`.
- Important symbols/config: rows reflect align16 4-source form.
- Integration/risks/study: useful for catching rare-path encoder bugs.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfrev.asm`
- Purpose: tests bit-reverse instruction encoding.
- Important symbols/config: SIMD8 and SIMD16, unary `UD` op.
- Integration/risks/study: simple sanity check for unary integer ALU path.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/bfrev.expected`
- Purpose: golden bytes for `bfrev`.
- Important symbols/config: verifies opcode and exec-size fields.
- Integration/risks/study: low-complexity but high-signal regression guard.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/break.asm`
- Purpose: checks control-flow `break` branch encoding and label resolution.
- Important symbols/config: JIP/UIP targets, predicated and unpredicated forms, SIMD8/16.
- Integration/risks/study: validates relative offset fixups in assembler.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/break.expected`
- Purpose: expected branch encodings for `break`.
- Important symbols/config: immediate offsets encode resolved control-flow distances.
- Integration/risks/study: catches CFG patching and predicate-bit regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cbit.asm`
- Purpose: validates bit-count (`cbit`) unary op.
- Important symbols/config: SIMD8/16 `UD` forms.
- Integration/risks/study: straightforward opcode/type coverage.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cbit.expected`
- Purpose: golden encoding for `cbit`.
- Important symbols/config: confirms unary op encoding across exec widths.
- Integration/risks/study: sanity guard for integer special functions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cmp.asm`
- Purpose: broad comparator test matrix covering int/uint/float/double/qword predicates and destination forms.
- Important symbols/config: condition variants (`z/nz/l/le/ge/g`), absolute/negate modifiers, immediate constants, predicate control (`+f0.1`), null vs register destinations, saturate interactions in surrounding patterns.
- Integration/risks/study: major integration test for flag semantics + typed compare encoding; high brittleness but high value when touching compare lowering/encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cmp.expected`
- Purpose: exhaustive golden byte stream for `cmp.asm`.
- Important symbols/config: encodes condition modifier fields, predicate bits, type combinations, immediate packing, and exec-size controls.
- Integration/risks/study: primary oracle for compare regressions; difficult manual review due to size.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cont.asm`
- Purpose: tests `cont` loop-control instruction encoding with labels.
- Important symbols/config: JIP/UIP style control-flow fields for SIMD8/16.
- Integration/risks/study: verifies backward/forward branch fixups in loop constructs.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cont.expected`
- Purpose: expected encoded branches for `cont`.
- Important symbols/config: relative offsets reflect label placement.
- Integration/risks/study: catches control-flow distance miscalculation.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cr0.asm`
- Purpose: validates special-register (`cr0`) bit manipulation via `and`/`or` in switch mode.
- Important symbols/config: `cr0` destination/source, immediate masks, `switch` instruction option, scalar `1N`.
- Integration/risks/study: important privileged/control path; errors can be subtle and hardware-sensitive.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/cr0.expected`
- Purpose: golden control-register encodings.
- Important symbols/config: confirms special-reg addressing and option-bit encoding.
- Integration/risks/study: protects non-GRF operand encoding paths.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/csel.asm`
- Purpose: tests conditional select (`csel`) with float data and condition variants.
- Important symbols/config: `csel.nz/le/l/g`, `sat`, abs/neg modifiers, align16 3-source format, SIMD8/16.
- Integration/risks/study: validates select-condition mapping distinct from `sel` predicate form.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/csel.expected`
- Purpose: binary oracle for `csel`.
- Important symbols/config: rows encode condition selector bits + saturate/predicate controls.
- Integration/risks/study: catches opcode/condmod mapping bugs.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/else.asm`
- Purpose: control-flow test for `else` instruction in SIMD8/16/32.
- Important symbols/config: JIP/UIP both pointing to label, mixed exec widths.
- Integration/risks/study: validates structured-if patching for different channel widths.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/else.expected`
- Purpose: expected encoded `else` instructions.
- Important symbols/config: relative offsets shrink with larger exec width sequence.
- Integration/risks/study: catches block-offset calculation regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/endif.asm`
- Purpose: tests `endif` control-flow termination encoding for multiple widths.
- Important symbols/config: JIP target only, SIMD8/16/32.
- Integration/risks/study: checks structured control restoration and label fixup.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/endif.expected`
- Purpose: golden bytes for `endif`.
- Important symbols/config: encoded JIP immediates differ by exec-size context.
- Integration/risks/study: protects assembler’s structured-CF offset logic.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/fbh.asm`
- Purpose: tests find-bit-high (`fbh`) unary integer op.
- Important symbols/config: signed `D`, SIMD8/16.
- Integration/risks/study: complements `fbl/lzd` tests for bit-scan family.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/fbh.expected`
- Purpose: expected encodings for `fbh`.
- Important symbols/config: verifies unary opcode and type mapping.
- Integration/risks/study: low-complexity regression check.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/fbl.asm`
- Purpose: tests find-bit-low (`fbl`) including `mask0` source.
- Important symbols/config: SIMD8/16 and scalar `1N` with ARF (`mask0`).
- Integration/risks/study: validates special-register source encoding + unary op path.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/fbl.expected`
- Purpose: golden bytes for `fbl`.
- Important symbols/config: includes distinct ARF operand encoding for `mask0`.
- Integration/risks/study: catches GRF/ARF source routing issues.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/frc.asm`
- Purpose: tests fractional-part operation (`frc`).
- Important symbols/config: SIMD8/16 float forms with direct and broadcast-like regioning.
- Integration/risks/study: verifies unary float math opcode path.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/frc.expected`
- Purpose: binary oracle for `frc`.
- Important symbols/config: confirms opcode and source-region encodings.
- Integration/risks/study: protects simple FP unary instruction packing.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/halt.asm`
- Purpose: validates `halt` control-flow encoding, including predicated negative flag form.
- Important symbols/config: `(-f0.1.any4h)` predicate control, JIP/UIP labels, SIMD8/16.
- Integration/risks/study: high impact for termination semantics; good for predicate-control bit coverage.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/halt.expected`
- Purpose: expected encoded `halt` instructions.
- Important symbols/config: captures predicate-control encoding differences and branch offsets.
- Integration/risks/study: protects special control op encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/if.asm`
- Purpose: tests `if` instruction encoding with positive/negative predicates and widths.
- Important symbols/config: `(+/-f0.0)` predicates, SIMD8/16/32, JIP/UIP label fixups.
- Integration/risks/study: central structured-control validation for frontend/backend consistency.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/if.expected`
- Purpose: expected bytes for `if`.
- Important symbols/config: verifies predicate polarity and exec-size-dependent branch metadata.
- Integration/risks/study: catches incorrect IF stack/offset encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/lrp.asm`
- Purpose: tests linear interpolation (`lrp`) ternary FP instruction.
- Important symbols/config: plain, `.z`, and `.sat` variants across SIMD8/16 align16.
- Integration/risks/study: validates ternary FP opcode with condition/saturation controls.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/lrp.expected`
- Purpose: golden encodings for `lrp`.
- Important symbols/config: rows reflect ternary operand packing and optional flags.
- Integration/risks/study: catches rare ternary-control bit regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/lzd.asm`
- Purpose: tests leading-zero detect (`lzd`) unary integer op.
- Important symbols/config: SIMD8/16 with subregister source (`g3.1`).
- Integration/risks/study: verifies unary integer special op and subreg addressing.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/lzd.expected`
- Purpose: binary oracle for `lzd`.
- Important symbols/config: checks opcode + subregister source encoding.
- Integration/risks/study: simple but useful for subreg path regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mach.asm`
- Purpose: validates multiply-accumulate high (`mach`) with accumulator write enable.
- Important symbols/config: `AccWrEnable`, signed/unsigned forms, immediates for reciprocal constants, 1Q/2Q.
- Integration/risks/study: important for legacy integer math paths using `acc0`.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mach.expected`
- Purpose: expected encoding for `mach`.
- Important symbols/config: captures `AccWrEnable` and immediate packing details.
- Integration/risks/study: catches accumulator-control and opcode encoding issues.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mad.asm`
- Purpose: extensive fused multiply-add (`mad`) coverage for F/DF, predicates, saturate, abs/negate, and condition modifiers.
- Important symbols/config: align16 3-source forms, `.le/.ge/.l/.z/.nz`, `sat`, mixed immediate/register sources, many regioning patterns.
- Integration/risks/study: high-value stress test for ternary FP/DF encoding and flag behavior; very brittle but comprehensive.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mad.expected`
- Purpose: complete golden machine bytes for `mad.asm`.
- Important symbols/config: encodes ternary operand routing, modifier bits, condmods, saturation, and exec-size.
- Integration/risks/study: key regression oracle when modifying ternary instruction encoding/lowering.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/math.asm`
- Purpose: tests `math` message-style operations (`sqrt`, `inv`, `rsq`, `pow`, `log`, `sin`, `cos`, `exp`, `intdiv`, `intmod`) including `.sat`.
- Important symbols/config: SIMD8/16, immediate exponent constants, null secondary operands where required.
- Integration/risks/study: bridges ALU syntax and math-function opcode/function-selector encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/math.expected`
- Purpose: golden encodings for all `math` variants.
- Important symbols/config: function-selector bits plus saturate/width controls are preserved.
- Integration/risks/study: important for function code mapping regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mov.asm`
- Purpose: very broad `mov` coverage across types, immediates, flags, predicates, saturation, ARF access, regioning, and conversions.
- Important symbols/config: includes GRF/ARF (`f0/f1/a0/mask0/tm0`), scalar/vector, `mov.z/nz`, abs/neg, DF/Q/UQ/half/byte/word reinterpretations.
- Integration/risks/study: primary conversion/pack/unpack encoding stress test; high risk of silent regressions in type conversion paths.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mov.expected`
- Purpose: massive golden byte stream for `mov.asm`.
- Important symbols/config: captures conversion type fields, modifiers, ARF references, predicate controls, and immediate formats.
- Integration/risks/study: strongest binary oracle for move/conversion encoding, but hard to maintain manually due to size.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mul.asm`
- Purpose: tests multiply variants across FP/DF/int, accumulator usage, saturate, low-result condition flags, and wide integer types.
- Important symbols/config: `acc0` destinations, `mul.l`, `mul.sat`, `mul.z`, immediates, Q/UQ forms, mixed source types.
- Integration/risks/study: validates both ALU multiply and accumulator-interacting paths.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/mul.expected`
- Purpose: golden encodings for `mul.asm`.
- Important symbols/config: rows preserve differences between plain/sat/l-flag forms and acc writes.
- Integration/risks/study: catches opcode-field collisions and type-control regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/nop.asm`
- Purpose: canonical no-op instruction fixture.
- Important symbols/config: single `nop`.
- Integration/risks/study: sanity check for opcode emission baseline.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/nop.expected`
- Purpose: expected 16-byte encoding for `nop`.
- Important symbols/config: all-zero payload except opcode/control nibble for NOP.
- Integration/risks/study: quick smoke test for assembler output path.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/not.asm`
- Purpose: tests unary bitwise not (`not`) on SIMD8/16.
- Important symbols/config: signed `D`, subregister source form.
- Integration/risks/study: validates unary logical opcode path.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/not.expected`
- Purpose: golden bytes for `not`.
- Important symbols/config: opcode and exec-size deltas only.
- Integration/risks/study: low-noise regression guard.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/or.asm`
- Purpose: validates `or` with predicate effects, immediate masks, complements, scalar ARF interactions, and word/qword variants.
- Important symbols/config: `.nz/.z`, `~` modifiers, `(+f0.0)` predication, `a0` writes, `UW`/`UD`/`Q` forms.
- Integration/risks/study: important for logical op + flag semantics and mixed addressing modes.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/or.expected`
- Purpose: expected machine bytes for `or.asm`.
- Important symbols/config: captures predicate, condmod, immediate, and ARF addressing bits.
- Integration/risks/study: protects logical-op encoder against cross-type regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/pln.asm`
- Purpose: tests plane interpolation (`pln`) instruction and condition/saturate controls.
- Important symbols/config: `.sat`, `.g/.l/.nz` condition modifiers, SIMD8/16 float align1 forms.
- Integration/risks/study: validates special FP interpolation opcode and flag side effects.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/pln.expected`
- Purpose: golden bytes for `pln`.
- Important symbols/config: verifies same operand shape with varying cond/sat control fields.
- Integration/risks/study: catches condition-modifier mapping bugs for `pln`.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rndd.asm`
- Purpose: tests round-down instruction (`rndd`) including `.z` and `.sat`.
- Important symbols/config: SIMD8/16 float unary forms, null destination for flag-only path.
- Integration/risks/study: validates rounding opcode controls and flag write behavior.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rndd.expected`
- Purpose: expected encodings for `rndd`.
- Important symbols/config: cond/sat variants encoded in control bits.
- Integration/risks/study: protects rounding instruction encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rnde.asm`
- Purpose: tests round-to-nearest-even (`rnde`) encoding.
- Important symbols/config: SIMD8/16 unary float.
- Integration/risks/study: simple rounding opcode coverage.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rnde.expected`
- Purpose: golden bytes for `rnde`.
- Important symbols/config: verifies opcode and width controls.
- Integration/risks/study: baseline check for rounding family.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rndz.asm`
- Purpose: tests round-toward-zero (`rndz`) encoding.
- Important symbols/config: SIMD8/16 unary float with mixed regioning.
- Integration/risks/study: complements rounding-family coverage.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/rndz.expected`
- Purpose: expected machine bytes for `rndz`.
- Important symbols/config: opcode differs from `rndd/rnde`; width-dependent controls.
- Integration/risks/study: catches wrong function-selector or opcode reuse errors.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sel.asm`
- Purpose: broad test of `sel` (predicate/condmod select) for ints/floats/DF/UQ with sat and predication.
- Important symbols/config: `(+/-f0.0)`, `sel.l/sel.ge`, `sel.sat`, abs/neg modifiers, scalar and vector widths.
- Integration/risks/study: critical for conditional move semantics and typed compare/select encoding differences versus `csel`.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sel.expected`
- Purpose: golden encodings for `sel.asm`.
- Important symbols/config: captures interactions of predicate polarity, condmod, saturate, and operand typing.
- Integration/risks/study: strong oracle for select-path regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.expected`
- Purpose: golden outputs for many `send` message encodings (companion `send.asm` not included here).
- Important symbols/config: opcode `31`, dense descriptor/immediate coverage for sampler/render/DC message forms, varying mlen/rlen and exec sizes.
- Integration/risks/study: core backend oracle for message descriptor packing; high maintenance cost due to dataset size.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sendc.asm`
- Purpose: exhaustive `sendc` (commit send) message-encoding source for render/sampler/HDC operations and EOT behavior.
- Important symbols/config: explicit message descriptors (`MsgDesc`) in comments, `EOT`, surface/sampler IDs, SIMD8/16 modes, direct and indirect desc, RT write/read variants.
- Integration/risks/study: high-value integration test for descriptor construction and encoding; easy to desync if descriptor semantics change.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sendc.expected`
- Purpose: golden machine bytes for `sendc.asm`.
- Important symbols/config: opcode `32` rows encode both desc and ex_desc, including predicate/EOT/control bits.
- Integration/risks/study: authoritative binary oracle for `sendc` lowering; regressions here often indicate descriptor field mistakes.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sends.asm`
- Purpose: tests `sends` dual-payload message form for HDC typed/untyped writes and atomics, with SIMD8/16 and predication.
- Important symbols/config: two payload GRFs + desc/ex_desc immediates, many atomic ops (`add/or/and/xor/umin/umax/imin/mov/cmpwr`), surface variations including `254`.
- Integration/risks/study: verifies complex message encoding path (mlen + ex_mlen + rlen) and descriptor correctness.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/sends.expected`
- Purpose: golden bytes for `sends.asm`.
- Important symbols/config: opcode `33`, dual-source payload routing and descriptor fields encoded per variant.
- Integration/risks/study: critical regression net for HDC message emission and atomic op selector bits.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/shl.asm`
- Purpose: validates left-shift (`shl`) across int/uint/word/qword and immediate/register shift counts.
- Important symbols/config: scalar/packed forms, ARF `a0` destination, `WE_all`, regioning with `UW` and `Q`.
- Integration/risks/study: checks shift-count typing and cross-width packing.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/shl.expected`
- Purpose: expected encodings for `shl`.
- Important symbols/config: captures immediate vs register shift source encoding and ARF write.
- Integration/risks/study: catches common shift operand-order/type bugs.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/shr.asm`
- Purpose: tests logical right shift (`shr`) with immediate/vector counts and `.z` flag variants.
- Important symbols/config: `UD`/`UW`, packed byte-vector immediate (`V`), null-dst flag-only compares.
- Integration/risks/study: complements `shl/asr` and validates logical (non-sign) shift encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/shr.expected`
- Purpose: golden bytes for `shr`.
- Important symbols/config: verifies immediate vector literal packing and `.z` condition writes.
- Integration/risks/study: regression guard for shift family control bits.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/wait.asm`
- Purpose: tests `wait` synchronization instruction for notification register lanes.
- Important symbols/config: `n0`, `n0.1`, `n0.2` with scalar `1N` `WE_all`.
- Integration/risks/study: validates ARF/subregister addressing for sync op.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/wait.expected`
- Purpose: expected encodings for `wait`.
- Important symbols/config: distinguishes notification subregister offsets in binary.
- Integration/risks/study: protects low-level sync instruction encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/while.asm`
- Purpose: loop-back control-flow test for `while` with predicated and unpredicated forms.
- Important symbols/config: label at top, negative predicate forms (`-f0.0`), SIMD8/16.
- Integration/risks/study: verifies backward branch offset patching and predicate controls.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/while.expected`
- Purpose: golden branch encodings for `while`.
- Important symbols/config: negative relative offsets (`ff...`) show backward jumps.
- Integration/risks/study: catches loop-end offset and predicate-bit regressions.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/xor.asm`
- Purpose: tests `xor` on `UD` with register and complemented source combinations.
- Important symbols/config: SIMD16 with subregister pair, SIMD8 with `~` source modifier.
- Integration/risks/study: simple logical-op coverage for complement semantics.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/xor.expected`
- Purpose: expected machine bytes for `xor`.
- Important symbols/config: confirms type + complement modifier encoding.
- Integration/risks/study: low-complexity binary regression checkpoint.

