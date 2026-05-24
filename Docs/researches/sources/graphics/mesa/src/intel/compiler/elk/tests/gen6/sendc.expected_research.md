# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen6/sendc.expected

Source group: `group-021509-ec7870ee8fda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `add.asm`
- **Purpose:** Exhaustive Gen6 `add` encoding coverage across integer/float/UD/UW types, vector swizzles, saturation, predicates, negation, immediates, and destination kinds (`g`, `m`, `a0`).
- **Key symbols/config:** Tests `align1`/`align16`, `1Q/2Q/1H/1N`, `NoDDClr/NoDDChk`, `WE_all`, flag write forms (`add.l.f0.0`), and mixed source regioning (`<0,1,0>`, `<8,8,1>`, packed vector immediates like `VF`).
- **Dependencies/integration/risk/study:** Depends on Gen6 operand typing/regioning rules and flag semantics in assembler+decoder; high drift risk when changing type coercion, swizzle parsing, or implicit conversions (e.g., D→F forms). Study with `add.expected` line-by-line as a canonical mapping table.

## `add.expected`
- **Purpose:** Golden machine-code bytes for each `add.asm` instruction.
- **Key symbols/config:** One 16-byte instruction encoding per source line; includes opcode/control, predicates, exec-size, operand descriptors, and immediates.
- **Dependencies/integration/risk/study:** Used by test harness to assert stable binary output; any assembler change must justify byte deltas. Best used for binary diff triage after parser/backend edits.

## `and.asm`
- **Purpose:** Validates Gen6 `and` bitwise instruction variants including plain result and flag-producing (`and.nz`, `and.z`) forms.
- **Key symbols/config:** Covers `null` destinations, immediates (`0x0000ffff`, `1`), unary negate source forms on integer types, and both `align1`/`align16`.
- **Dependencies/integration/risk/study:** Relies on correct conditional-modifier encoding and integer type handling; risk around `null` write + flag update semantics. Compare directly with `and.expected` for predicate/control bits.

## `and.expected`
- **Purpose:** Expected binary encodings for `and.asm`.
- **Key symbols/config:** Encodes opcode 0x05-family behavior, conditional modifier bits, and immediate packing.
- **Dependencies/integration/risk/study:** Regression oracle for bitwise op emit path; useful for spotting control-word changes from backend refactors.

## `asr.asm`
- **Purpose:** Tests arithmetic shift-right (`asr`) with immediate and register shift counts, including flag-writing `asr.nz`.
- **Key symbols/config:** Uses signed sources (`D`, `W`), negated operands (`-g0...W`), and both SIMD8/SIMD16 forms.
- **Dependencies/integration/risk/study:** Sensitive to signedness and sign-extension behavior; risk if operand-type lowering changes. Cross-check shift-count source encoding in `asr.expected`.

## `asr.expected`
- **Purpose:** Golden bytes for `asr.asm`.
- **Key symbols/config:** Captures conditional modifier encoding and signed-source operand descriptors.
- **Dependencies/integration/risk/study:** Required for verifying backend preserves arithmetic (not logical) shift semantics in emitted ISA.

## `break.asm`
- **Purpose:** Control-flow encoding coverage for `break` with labels/JIP/UIP offsets and predicate variants.
- **Key symbols/config:** Includes `(+f0.0)` and `(+f0.0.x)`, `align1`/`align16`, and different exec sizes.
- **Dependencies/integration/risk/study:** Depends on correct label resolution and branch-distance encoding; risk from CFG lowering or block-reordering changes.

## `break.expected`
- **Purpose:** Expected branch instruction encodings for `break.asm`.
- **Key symbols/config:** Encodes computed JIP/UIP relative offsets.
- **Dependencies/integration/risk/study:** Primary check for assembler label-fixup correctness.

## `cmp.asm`
- **Purpose:** Broad comparator matrix for Gen6 `cmp` (`l/ge/g/le/z/nz`) across float/int/uint, predicates, abs/neg modifiers, vector swizzles, and `null`/GRF destinations.
- **Key symbols/config:** Exercises flag registers (`f0.0`, `f0.1`), conditionally-executed cmp, saturated edge patterns (NaN/inf checks via `abs` vs `0x7f800000F`), immediate/vector immediate cases.
- **Dependencies/integration/risk/study:** High integration relevance: compare lowering, flag write/read, and type rules all intersect here. Highest risk area is predicate+condmod interaction and typed immediate interpretation.

## `cmp.expected`
- **Purpose:** Golden encoding set for the large `cmp.asm` matrix.
- **Key symbols/config:** Dense coverage of condmod bits, predication bits, operand modifiers, and execution controls.
- **Dependencies/integration/risk/study:** Critical regression baseline for comparison semantics; use targeted diffing by opcode/condmod when failures occur.

## `cont.asm`
- **Purpose:** Tests loop `cont` branch emission with label targets in mixed alignment modes.
- **Key symbols/config:** Verifies JIP/UIP handling in SIMD8/16 and align16 path.
- **Dependencies/integration/risk/study:** Coupled with CFG/loop lowering; off-by-one target bugs show up here first.

## `cont.expected`
- **Purpose:** Expected machine code for `cont.asm`.
- **Key symbols/config:** Branch words include relative offsets to `LABEL2`.
- **Dependencies/integration/risk/study:** Golden for continue-branch patching logic.

## `dp2.asm`
- **Purpose:** Tests `dp2` vector dot-product instruction encoding with channel masking/swizzles.
- **Key symbols/config:** Uses `.x/.yz/.w` destination components, `NoDDClr/NoDDChk`, and varied source swizzle patterns.
- **Dependencies/integration/risk/study:** Depends on align16 channel semantics and writemask encoding; risk around subregister swizzle parse/emission.

## `dp2.expected`
- **Purpose:** Golden bytes for `dp2.asm`.
- **Key symbols/config:** Encodes math opcode and per-channel write controls.
- **Dependencies/integration/risk/study:** Reference for vector ALU channel control correctness.

## `dp3.asm`
- **Purpose:** `dp3` coverage including predicate condition (`dp3.le.f0.0`) and saturation.
- **Key symbols/config:** Tests `.xyzz` swizzles, component writes to different channels, `NoDD*` flags.
- **Dependencies/integration/risk/study:** Integration point for vector ALU + condition code generation; risk if condmod support for non-scalar ops changes.

## `dp3.expected`
- **Purpose:** Expected encodings for `dp3.asm`.
- **Key symbols/config:** Contains normal and `.sat` encodings plus condmod variant.
- **Dependencies/integration/risk/study:** Baseline for dp3 opcode/control packing.

## `dp4.asm`
- **Purpose:** Tests 4-component dot-product (`dp4`) normal and saturated forms.
- **Key symbols/config:** Mixes mRF/GRF destinations, scalar/vector sources, immediate `1F`.
- **Dependencies/integration/risk/study:** Sensitive to align16 operand interpretation and writemask bits.

## `dp4.expected`
- **Purpose:** Golden encoding for `dp4.asm`.
- **Key symbols/config:** Captures opcode + source regioning for full vec4 dot.
- **Dependencies/integration/risk/study:** Verifies no regressions in vector dot instruction mapping.

## `dph.asm`
- **Purpose:** Covers homogeneous dot product (`dph`) with and without saturation.
- **Key symbols/config:** Uses `.xyzx` source swizzles and varied destination channels with NoDD flags.
- **Dependencies/integration/risk/study:** Depends on special `dph` source treatment (implicit W handling); risk in swizzle lowering.

## `dph.expected`
- **Purpose:** Expected binary output for `dph.asm`.
- **Key symbols/config:** Encodes `dph` opcode variants and sat bit.
- **Dependencies/integration/risk/study:** Golden for homogeneous dot-product emission.

## `else.asm`
- **Purpose:** Minimal `else` control-flow encoding checks.
- **Key symbols/config:** Covers `align1` SIMD8/SIMD16 and `align16` SIMD8.
- **Dependencies/integration/risk/study:** Ensures proper JIP patching for if/else structure.

## `else.expected`
- **Purpose:** Golden bytes for `else.asm`.
- **Key symbols/config:** Branch target immediates are compact and easy to audit.
- **Dependencies/integration/risk/study:** Detects regressions in structured control-flow offset computation.

## `endif.asm`
- **Purpose:** Tests `endif` encoding and label resolution sequence.
- **Key symbols/config:** Includes align16 and align1 forms.
- **Dependencies/integration/risk/study:** Validates closure of IF blocks; risks are incorrect depth tracking/offsets.

## `endif.expected`
- **Purpose:** Expected machine encodings for `endif.asm`.
- **Key symbols/config:** Short fixed encodings with JIP offsets.
- **Dependencies/integration/risk/study:** Needed for CFG branch-fixup verification.

## `frc.asm`
- **Purpose:** Fractional-part (`frc`) opcode coverage, including saturation and absolute source modifier.
- **Key symbols/config:** Mixes align16 and align1, SIMD8/SIMD16, GRF/mRF destinations.
- **Dependencies/integration/risk/study:** Sensitive to source modifier encoding and sat bit placement.

## `frc.expected`
- **Purpose:** Golden bytes for `frc.asm`.
- **Key symbols/config:** Shows opcode 0x43 variants by exec-size/alignment.
- **Dependencies/integration/risk/study:** Baseline for unary float op emission consistency.

## `halt.asm`
- **Purpose:** Tests `halt` control instruction under predicates and SIMD widths.
- **Key symbols/config:** Uses `-f0.1.any4h`, explicit JIP/UIP labels, `align1`.
- **Dependencies/integration/risk/study:** Relies on predicate-control encoding and correct branch target packing for termination.

## `halt.expected`
- **Purpose:** Expected binary encodings for `halt.asm`.
- **Key symbols/config:** Captures predicate-control bits unique to `any4h` forms.
- **Dependencies/integration/risk/study:** Critical for verifying thread-termination control paths.

## `if.asm`
- **Purpose:** IF instruction coverage for positive/negative predicate variants and flag channel selection.
- **Key symbols/config:** Includes `(+f0.0)`, `(+f0.0.x)`, `(-f0.0)` in align1/align16 and 8/16-wide.
- **Dependencies/integration/risk/study:** Tests predicate decode + JIP patching; risks in flag-subregister selection bits.

## `if.expected`
- **Purpose:** Golden bytes for `if.asm`.
- **Key symbols/config:** Encodes predicate polarities and offsets.
- **Dependencies/integration/risk/study:** Ensures front-end predicate syntax maps correctly to control bits.

## `lrp.asm`
- **Purpose:** Coverage for 3-source linear interpolation (`lrp`) including `.sat`.
- **Key symbols/config:** Uses align16 3-src operand packing and both GRF/mRF destinations.
- **Dependencies/integration/risk/study:** Depends on special 3-source instruction encoding path; risk of operand order/packing regressions.

## `lrp.expected`
- **Purpose:** Expected binary output for `lrp.asm`.
- **Key symbols/config:** Compact 3-source encodings (opcode `5c` family).
- **Dependencies/integration/risk/study:** Oracle for tri-source emission stability.

## `lzd.asm`
- **Purpose:** Tests leading-zero detect (`lzd`) across align16 and align1, SIMD8/16.
- **Key symbols/config:** Integer unsigned destination semantics.
- **Dependencies/integration/risk/study:** Sensitive to unary integer opcode selection and type constraints.

## `lzd.expected`
- **Purpose:** Golden bytes for `lzd.asm`.
- **Key symbols/config:** Encodes lzd opcode with proper execution controls.
- **Dependencies/integration/risk/study:** Verifies integer-special op table mapping.

## `mach.asm`
- **Purpose:** Validates high-part multiply (`mach`) forms, immediates, signed/unsigned variants, and accumulator-write behavior.
- **Key symbols/config:** Explicit `AccWrEnable`, `null` destinations, align1/align16, scalar and vector cases.
- **Dependencies/integration/risk/study:** Strong dependency on accumulator semantics and signedness handling; risk if acc write flags or immediate typing change.

## `mach.expected`
- **Purpose:** Expected encodings for `mach.asm`.
- **Key symbols/config:** Contains control bits for `AccWrEnable` and immediate constants.
- **Dependencies/integration/risk/study:** Key regression guard for multiply-high path.

## `mad.asm`
- **Purpose:** Extensive tri-source multiply-add (`mad`) coverage with sat, condmod (`mad.le`, `mad.nz`), neg/abs modifiers, swizzles, and channel writes.
- **Key symbols/config:** Heavy align16 3-source encoding stress; uses scalar component selectors and vector writemasks.
- **Dependencies/integration/risk/study:** High-risk area due to complex source modifier packing and tri-source ordering; primary integration test for 3-src backend correctness.

## `mad.expected`
- **Purpose:** Golden byte matrix for `mad.asm`.
- **Key symbols/config:** Captures 3-src opcode/control packing, sat bits, condmod/predicate variants.
- **Dependencies/integration/risk/study:** Essential for debugging tri-source encoding regressions and source modifier bit placement.

## `math.asm`
- **Purpose:** Tests `math` SEND-like ALU ops (`inv`, `pow`, `cos`, `sqrt`, `log`, `sin`, `exp`, `rsq`, `intmod`, `intdiv`) with sat variants.
- **Key symbols/config:** Covers SIMD8 1Q/2Q dispatch patterns, null second source where applicable, and float/int families.
- **Dependencies/integration/risk/study:** Depends on math-function selector encoding and message-style control fields; risk from function-id table updates.

## `math.expected`
- **Purpose:** Expected binary output for `math.asm`.
- **Key symbols/config:** Encodes per-function selector and sat behavior.
- **Dependencies/integration/risk/study:** Regression oracle for math opcode routing and payload conventions.

## `mov.asm`
- **Purpose:** Massive `mov` conformance suite spanning type conversion, saturation, predicates, abs/neg, packed immediates, flags (`mov.nz`, `mov.z`), addressing (`g[a0]`), and special regs (`f0`, `sr0`, `acc0`).
- **Key symbols/config:** Exercises nearly all operand forms: scalar/vector channels, regioning, subregisters, `WE_all`, `NoDD*`, align1/align16, SIMD4/8/16.
- **Dependencies/integration/risk/study:** Core integration file for parser/type system/register file rules. Highest risk is silent type reinterpretation changes; this file is the fastest broad smoke test after ISA-frontend edits.

## `mov.expected`
- **Purpose:** Golden encoding corpus for `mov.asm`.
- **Key symbols/config:** Very dense coverage of opcode 0x01 control permutations and immediate encodings.
- **Dependencies/integration/risk/study:** Primary byte-level oracle for move/typecast path; use narrowed diffs by source line when triaging.

## `mul.asm`
- **Purpose:** Broad multiply coverage: float/int/accumulator targets, sat, condmod (`mul.l`/`mul.nz`), immediate constants, vector-immediate forms, and mixed alignments.
- **Key symbols/config:** Includes `acc0` destination/use, signed/unsigned variations, swizzled component ops, and mask flags.
- **Dependencies/integration/risk/study:** Sensitive to low/high multiply semantics, acc interactions, and condmod packing. Important integration point between arithmetic lowering and register typing.

## `mul.expected`
- **Purpose:** Expected encodings for `mul.asm`.
- **Key symbols/config:** Contains acc-targeted and sat/condmod variants.
- **Dependencies/integration/risk/study:** Guards multiply opcode mapping and accumulator control bits.

## `not.asm`
- **Purpose:** Tests unary bitwise NOT including flag-writing form.
- **Key symbols/config:** `not.nz.f0.0` on `null`, align16 and align1 forms.
- **Dependencies/integration/risk/study:** Checks unary integer op path and conditional modifier behavior.

## `not.expected`
- **Purpose:** Golden bytes for `not.asm`.
- **Key symbols/config:** Encodes opcode and condmod for unary not.
- **Dependencies/integration/risk/study:** Simple but useful sanity test for unary bitwise emitter.

## `or.asm`
- **Purpose:** Bitwise OR coverage with immediates, register sources, predicate-controlled writes, and flag-setting forms.
- **Key symbols/config:** Uses `or.nz.f0.0`, `(+f0.0)` gating, align1/align16, scalar `.xUD` forms.
- **Dependencies/integration/risk/study:** Sensitive to condmod/predicate interplay and immediate typing (int vs uint).

## `or.expected`
- **Purpose:** Expected machine bytes for `or.asm`.
- **Key symbols/config:** Encodes OR opcode family with predicate bits and immediates.
- **Dependencies/integration/risk/study:** Regression oracle for bitwise logic emit stability.

## `pln.asm`
- **Purpose:** Tests planar interpolation (`pln`) including sat and compare-like condition variants (`pln.g`, `pln.l`, `pln.nz`).
- **Key symbols/config:** Align1 SIMD8/16, GRF and mRF destinations, predicate/condmod permutations.
- **Dependencies/integration/risk/study:** Depends on pln opcode + condmod support; risk if backend treats it as pure math op without flag behavior.

## `pln.expected`
- **Purpose:** Golden bytes for `pln.asm`.
- **Key symbols/config:** Shows condmod permutations on same base opcode.
- **Dependencies/integration/risk/study:** Useful for verifying condmod bit placement on specialized interpolation op.

## `rndd.asm`
- **Purpose:** Rounding-down (`rndd`) coverage with sat and flag-writing zero-test variants.
- **Key symbols/config:** Includes component destination write and `rndd.z.f0.0`.
- **Dependencies/integration/risk/study:** Checks unary float rounding opcode plus condmod behavior.

## `rndd.expected`
- **Purpose:** Expected encoding for `rndd.asm`.
- **Key symbols/config:** Contains sat and z-flag forms.
- **Dependencies/integration/risk/study:** Oracle for rounding opcode/flag emission correctness.

## `rnde.asm`
- **Purpose:** Minimal round-to-nearest-even (`rnde`) tests.
- **Key symbols/config:** SIMD8/SIMD16 align1.
- **Dependencies/integration/risk/study:** Sanity check for unary round opcode mapping.

## `rnde.expected`
- **Purpose:** Golden bytes for `rnde.asm`.
- **Key symbols/config:** Two canonical encodings (8/16-wide).
- **Dependencies/integration/risk/study:** Detects regressions in simple unary opcode table.

## `rndz.asm`
- **Purpose:** Round-toward-zero (`rndz`) tests with vector channel write and align1 forms.
- **Key symbols/config:** `.xyzF` destination in align16 plus SIMD8/16.
- **Dependencies/integration/risk/study:** Validates channel-writemask + rounding opcode combination.

## `rndz.expected`
- **Purpose:** Expected encoding for `rndz.asm`.
- **Key symbols/config:** Encodes vector and scalar form differences.
- **Dependencies/integration/risk/study:** Useful for channel-mask packing checks.

## `sel.asm`
- **Purpose:** Very broad `sel` coverage (ge/l, sat variants, predicated forms, abs sources, immediate/GRF mixes, channel-selective destinations).
- **Key symbols/config:** Exercises many predicate modes (`all4h`, `any4h`, component predicates), align1/align16, integer and float types.
- **Dependencies/integration/risk/study:** High-risk test area for predication + comparison semantics + destination masking; critical for backend correctness in branchless select lowering.

## `sel.expected`
- **Purpose:** Golden machine-code set for `sel.asm`.
- **Key symbols/config:** Dense condmod/predicate encodings with mixed source forms.
- **Dependencies/integration/risk/study:** Primary oracle when select/predicate lowering is touched.

## `send.asm`
- **Purpose:** Comprehensive message-send coverage across URB, sampler, render, const, and dp_sampler transactions with many message descriptor permutations.
- **Key symbols/config:** Validates `send` descriptor immediate fields (`mlen/rlen`, surface/sampler IDs, op variants like `ld`, `sample`, `sample_d`, `gather4`, `resinfo`, `lod`, `sample_b/_c`, RT writes, VB writes, EOT).
- **Dependencies/integration/risk/study:** Central integration test for message descriptor encoding and payload register conventions. Highest regression risk: descriptor bitfield packing, SIMD width-dependent mlen/rlen math, and EOT/control flags.

## `send.expected`
- **Purpose:** Large golden byte corpus for `send.asm`.
- **Key symbols/config:** Encodes opcode 0x31 send packets and descriptor immediates for many functional units.
- **Dependencies/integration/risk/study:** Critical byte-accurate oracle for message backend; investigate failures by descriptor class (sampler vs urb vs render) first.

## `sendc.asm`
- **Purpose:** Tests `sendc` (commit/send with response controls) focused on render target write message variants, including LastRT and dual-source modes.
- **Key symbols/config:** Descriptor matrix across SIMD8/16, surfaces 0..7, `LastRT`, EOT, and dual-source low/high controls.
- **Dependencies/integration/risk/study:** Depends on render message bit packing and end-of-thread semantics; risk from descriptor-layout changes or RT write policy updates.

## `sendc.expected`
- **Purpose:** Golden encodings for `sendc.asm`.
- **Key symbols/config:** Encodes opcode 0x32 message forms and render descriptor fields.
- **Dependencies/integration/risk/study:** Regression oracle for `sendc`-specific descriptor/control bits distinct from plain `send`.

## `shl.asm`
- **Purpose:** Left-shift instruction coverage with immediate and register shift counts, including scalar and SIMD forms.
- **Key symbols/config:** Align1/align16, 1N/1Q/1H, shift by immediate `4/16` and variable counts from registers.
- **Dependencies/integration/risk/study:** Sensitive to shift-count operand typing and signed/unsigned destination handling.

## `shl.expected`
- **Purpose:** Expected machine code for `shl.asm`.
- **Key symbols/config:** Includes branchless arithmetic op encodings and immediates.
- **Dependencies/integration/risk/study:** Oracle for logical shift-left emitter behavior.

## `shr.asm`
- **Purpose:** Logical shift-right coverage (`shr`) with immediate/register shift counts and special register source (`sr0`).
- **Key symbols/config:** Uses unsigned data paths, `WE_all` scalar form, and mixed alignment styles.
- **Dependencies/integration/risk/study:** High value for validating special-register operand handling and unsigned shift semantics.

## `shr.expected`
- **Purpose:** Golden bytes for `shr.asm`.
- **Key symbols/config:** Encodes immediate and register-count variants plus `sr0` source case.
- **Dependencies/integration/risk/study:** Detects regressions in special-source operand encoding.

## `while.asm`
- **Purpose:** Loop-back `while` branch encoding tests with positive/negative predicates and different align modes.
- **Key symbols/config:** Relative backward JIP offsets (negative displacements), predicate forms `-f0.0` and `-f0.0.x`.
- **Dependencies/integration/risk/study:** Validates backward label fixups and predicate control; common failure mode is offset sign/scale errors.

## `while.expected`
- **Purpose:** Expected binary encodings for `while.asm`.
- **Key symbols/config:** Shows progressively larger negative offsets (`fe ff`, `fc ff`, etc.).
- **Dependencies/integration/risk/study:** Good quick check for loop branch patching correctness.

## `xor.asm`
- **Purpose:** XOR coverage for register-register and register-immediate forms across SIMD8/16.
- **Key symbols/config:** Mixed align16 and align1 paths; immediate mask `0x3ff`.
- **Dependencies/integration/risk/study:** Simple sanity test for bitwise opcode family and immediate encoding.

## `xor.expected`
- **Purpose:** Golden bytes for `xor.asm`.
- **Key symbols/config:** Encodes XOR opcode/control plus immediates.
- **Dependencies/integration/risk/study:** Useful as low-noise validation after integer ALU emitter changes.

