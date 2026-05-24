# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/break.expected

Source group: `group-021510-f0370755b2df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/add.asm`
- **Purpose:** Coverage for `add` encoding across integer/float/UD/UW types, saturate, predication, negate, regioning, vector swizzles, and `a0` addressing.
- **Important symbols/config:** `add.sat`, `(+f0.0)` predicates, `align1`/`align16`, `NoDDClr/NoDDChk`, mixed immediate forms (`VF`, scalar, signed/unsigned).
- **Dependencies/integration/risks:** Paired with `add.expected`; line order must match exactly. High risk of subtle regressions in source modifiers, datatype coercion, and alignment control bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/add.expected`
- **Purpose:** Golden GEN7 machine-code bytes for every `add.asm` instruction.
- **Important symbols/config:** Byte stream encodes opcode/control fields (exec size, predicate, saturate, align mode, src/dst regions/immediates).
- **Dependencies/integration/risks:** Consumed by assembler tests as exact oracle; any instruction reorder/edit in `.asm` requires synchronized updates.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/and.asm`
- **Purpose:** Tests `and` bitwise encoding, including flag-setting (`.z/.nz`) forms and null destination compare-style usage.
- **Important symbols/config:** Scalar/vector exec sizes (1/2/8/16), masks (`0x1`, `0x3`, `0x1fff`, `0x7ff`), `a0` masking, align1/align16.
- **Dependencies/integration/risks:** Validates both boolean-result and flag-only semantics; catches predicate/condition-code encoding mistakes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/and.expected`
- **Purpose:** Expected encoded bytes for `and.asm`.
- **Dependencies/integration/risks:** Strict line-by-line oracle; protects condition modifier and null-dst encoding stability.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/asr.asm`
- **Purpose:** Arithmetic shift-right coverage, including immediate and register shift counts plus flag-setting variants.
- **Important symbols/config:** `asr.nz.f0.0`, negative source (`-g0...W`), exec size 8/16, align1/align16.
- **Dependencies/integration/risks:** Sensitive to signedness and sign-extension behavior in encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/asr.expected`
- **Purpose:** Golden bytes for `asr.asm`.
- **Dependencies/integration/risks:** Ensures `asr` opcode/control and condition modifiers stay correct.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfe.asm`
- **Purpose:** Tests `bfe` (bitfield extract) three-source instruction encoding.
- **Important symbols/config:** Mixed signed/unsigned destination typing, align16 1Q/2Q quarter control.
- **Dependencies/integration/risks:** 3-source packing is error-prone; catches operand slot/swizzle mis-encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfe.expected`
- **Purpose:** Expected machine encoding for `bfe.asm`.
- **Dependencies/integration/risks:** Guards 3-source instruction format correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfi1.asm`
- **Purpose:** Tests `bfi1` (bitfield insert helper op) in align16 and align1 forms.
- **Important symbols/config:** Exec size 8/16, D-typed sources to UD destination.
- **Dependencies/integration/risks:** Verifies opcode-specific source interpretation and widening.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfi1.expected`
- **Purpose:** Golden bytes for `bfi1.asm`.
- **Dependencies/integration/risks:** Detects regressions in special function opcode encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfi2.asm`
- **Purpose:** Tests `bfi2` 3-source bitfield composition encoding.
- **Important symbols/config:** Align16 quarter controls and UD typing.
- **Dependencies/integration/risks:** Catches 3-source field-order bugs.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfi2.expected`
- **Purpose:** Byte oracle for `bfi2.asm`.
- **Dependencies/integration/risks:** Must remain synchronized with source instruction order.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfrev.asm`
- **Purpose:** Tests bit-reverse operation (`bfrev`) across align1/align16 and exec widths.
- **Important symbols/config:** 8/16-wide moves, scalarized align16 source form.
- **Dependencies/integration/risks:** Ensures unary integer opcode emission remains stable.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/bfrev.expected`
- **Purpose:** Golden encodings for `bfrev`.
- **Dependencies/integration/risks:** Protects opcode identity and region bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/break.asm`
- **Purpose:** Control-flow encoding coverage for `break` with labels and predicates.
- **Important symbols/config:** `JIP/UIP` patch targets, align1/align16, `(+f0.0)` and component predicates.
- **Dependencies/integration/risks:** Label-distance fixups are brittle; catches branch offset and predicate control regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/break.expected`
- **Purpose:** Expected encoded control-flow instructions for `break.asm`.
- **Dependencies/integration/risks:** Verifies resolved relative offsets and branch control fields.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/cbit.asm`
- **Purpose:** Tests bit-count (`cbit`) unary operation encoding.
- **Important symbols/config:** Align1/align16, 8/16-wide forms.
- **Dependencies/integration/risks:** Ensures unary integer functional op maps to correct opcode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/cbit.expected`
- **Purpose:** Golden bytes for `cbit`.
- **Dependencies/integration/risks:** Detects accidental opcode/region regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/cmp.asm`
- **Purpose:** Broad `cmp` coverage: all condition codes, type mixes, predicates, abs/negate, immediates, null vs register dst, and flag register variants (`f0.0`, `f0.1`, `f1.0`).
- **Important symbols/config:** `cmp.{z,nz,g,ge,l,le}`, `switch`, align1/align16, scalar/vector and swizzle-heavy operands.
- **Dependencies/integration/risks:** Core semantic encoding testbed; high risk area for condition modifier, flag-subregister, and datatype coercion regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/cmp.expected`
- **Purpose:** Large golden byte corpus corresponding to `cmp.asm`.
- **Dependencies/integration/risks:** Serves as main oracle for compare instruction emission; any generator change must preserve intended line mapping.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp2.asm`
- **Purpose:** Dot-product-2 (`dp2`) math instruction encoding tests.
- **Important symbols/config:** Swizzled vector operands, `NoDDClr/NoDDChk` hazard-control flags.
- **Dependencies/integration/risks:** Verifies align16 math opcode and destination channel placement.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp2.expected`
- **Purpose:** Expected encodings for `dp2` test lines.
- **Dependencies/integration/risks:** Catches swizzle/control-bit mis-emission.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp3.asm`
- **Purpose:** `dp3` coverage including predicate condition (`.le`) and saturate forms.
- **Important symbols/config:** `dp3.le.f0.0`, `dp3.sat`, align16, swizzle/channel writes.
- **Dependencies/integration/risks:** Ensures condition+math opcode interaction correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp3.expected`
- **Purpose:** Golden bytes for `dp3.asm`.
- **Dependencies/integration/risks:** Protects conditional/saturate bit packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp4.asm`
- **Purpose:** `dp4` and `dp4.sat` encoding across varied source layouts.
- **Important symbols/config:** Immediate float source (`1F`), align16 channels.
- **Dependencies/integration/risks:** Confirms 4-component dot product op controls.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dp4.expected`
- **Purpose:** Expected machine bytes for `dp4` tests.
- **Dependencies/integration/risks:** Regression check for dot4 opcode and saturation.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dph.asm`
- **Purpose:** `dph` (homogeneous dot) encoding coverage, including saturate and hazard flags.
- **Important symbols/config:** `.xyzx` source swizzle and channelized destination writes.
- **Dependencies/integration/risks:** Validates specialized dot-product variant emission.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/dph.expected`
- **Purpose:** Byte oracle for `dph.asm`.
- **Dependencies/integration/risks:** Detects math-function opcode/control regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/else.asm`
- **Purpose:** Control-flow `else` encoding with different align modes/exec sizes.
- **Important symbols/config:** `JIP` label fixup only (no `UIP` field in syntax here).
- **Dependencies/integration/risks:** Confirms branch offset computation for structured if/else.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/else.expected`
- **Purpose:** Expected bytes for `else` instructions.
- **Dependencies/integration/risks:** Guards label-distance correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/endif.asm`
- **Purpose:** Tests `endif` encoding in align1/align16 contexts.
- **Important symbols/config:** Multiple labels to exercise different backpatch distances.
- **Dependencies/integration/risks:** Prevents control-flow terminator offset regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/endif.expected`
- **Purpose:** Golden encodings for `endif`.
- **Dependencies/integration/risks:** Strict branch target oracle.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/f16to32.asm`
- **Purpose:** Conversion instruction coverage from packed half (`UW`) to float (`F`).
- **Important symbols/config:** Exec sizes 8 and 16, stride `<16,8,2>` packed-half access.
- **Dependencies/integration/risks:** Catches conversion opcode/region setup bugs.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/f16to32.expected`
- **Purpose:** Expected bytes for `f16to32`.
- **Dependencies/integration/risks:** Ensures conversion op mapping correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/f32to16.asm`
- **Purpose:** Float-to-half conversion (`f32to16`) tests.
- **Important symbols/config:** `<2>W` packed-half destination, 8/16 execution widths.
- **Dependencies/integration/risks:** Sensitive to destination stride/type bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/f32to16.expected`
- **Purpose:** Golden bytes for `f32to16`.
- **Dependencies/integration/risks:** Guards conversion encoding stability.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/fbh.asm`
- **Purpose:** First-bit-high (`fbh`) instruction encoding.
- **Important symbols/config:** align16 and align1 variants, signed destination.
- **Dependencies/integration/risks:** Ensures integer bit-scan opcode behavior.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/fbh.expected`
- **Purpose:** Expected encodings for `fbh`.
- **Dependencies/integration/risks:** Tracks unary opcode and execution control bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/fbl.asm`
- **Purpose:** First-bit-low (`fbl`) coverage, including flag-register sources (`f1` byte/word extraction).
- **Important symbols/config:** align1/align16 plus scalar `WE_all` forms.
- **Dependencies/integration/risks:** Tests special register-file source handling.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/fbl.expected`
- **Purpose:** Golden bytes for `fbl` tests.
- **Dependencies/integration/risks:** Verifies ARF/flag source selector encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/frc.asm`
- **Purpose:** Fractional-part (`frc`) instruction tests, including abs and sat forms.
- **Important symbols/config:** `(abs)` source modifier, align1/align16 widths.
- **Dependencies/integration/risks:** Catches float unary modifier encoding errors.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/frc.expected`
- **Purpose:** Expected bytes for `frc`.
- **Dependencies/integration/risks:** Checks abs/sat control fields.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/halt.asm`
- **Purpose:** `halt` control instruction coverage with predicates and exec widths.
- **Important symbols/config:** `(-f0.1.any4h)` predicate form, `JIP/UIP` labels.
- **Dependencies/integration/risks:** Important for thread termination semantics and branch patching.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/halt.expected`
- **Purpose:** Golden halt encodings.
- **Dependencies/integration/risks:** Verifies predicate control + EOT-like termination bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/if.asm`
- **Purpose:** Structured `if` encoding tests across align modes, polarity, predicates, and label distances.
- **Important symbols/config:** `(+f0.0.x)`, `(-f0.0)`, `JIP/UIP` combinations.
- **Dependencies/integration/risks:** High-value for control-flow patching correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/if.expected`
- **Purpose:** Expected bytes for `if` instructions.
- **Dependencies/integration/risks:** Ensures proper encoding of both jump targets and predicate controls.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/lrp.asm`
- **Purpose:** `lrp` (linear interpolation) 3-source math opcode coverage.
- **Important symbols/config:** `lrp.sat`, align16 1Q/2Q, scalar-vs-vector source forms.
- **Dependencies/integration/risks:** 3-source control format is fragile; catches field-order and sat-bit regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/lrp.expected`
- **Purpose:** Golden bytes for `lrp` tests.
- **Dependencies/integration/risks:** Validates correct 3-src message packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/lzd.asm`
- **Purpose:** Leading-zero-detect (`lzd`) instruction encoding.
- **Important symbols/config:** align16 subregister source and align1 forms.
- **Dependencies/integration/risks:** Catches unary integer op selection/region issues.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/lzd.expected`
- **Purpose:** Expected bytes for `lzd`.
- **Dependencies/integration/risks:** Byte-for-byte guard of opcode/control fields.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mach.asm`
- **Purpose:** `mach` high-part multiply/accumulator-write coverage.
- **Important symbols/config:** `AccWrEnable`, signed/unsigned constants (`0xaaaaaaab`, `1431655766`), null destination and vector channel forms.
- **Dependencies/integration/risks:** Sensitive to accumulator semantics and signedness encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mach.expected`
- **Purpose:** Golden encodings for `mach`.
- **Dependencies/integration/risks:** Verifies `AccWrEnable` bit and immediate/sign handling.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mad.asm`
- **Purpose:** Extensive `mad` 3-source FMA-style coverage with predicates, condition codes, sat, abs/negate, swizzles, and hazard flags.
- **Important symbols/config:** `mad.{le,ge,l,nz}.f0.0`, `mad.sat`, `NoDDClr/NoDDChk`, mixed scalar/vector operands.
- **Dependencies/integration/risks:** Major stress file for 3-source encoding and modifier interactions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mad.expected`
- **Purpose:** Large byte oracle for `mad.asm`.
- **Dependencies/integration/risks:** Prevents regressions in 3-src field layout, condition code, and source modifier packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/math.asm`
- **Purpose:** Tests `math` functional ops (`inv`, `sqrt`, `pow`, `log`, `sin`, `cos`, `exp`, `rsq`, `intdiv`, `intmod`) including sat and abs forms.
- **Important symbols/config:** `math.sat`, align1/align16, null second source for unary ops, vector-channel math forms.
- **Dependencies/integration/risks:** Critical for function-control subopcode encoding and src-count conventions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/math.expected`
- **Purpose:** Golden machine bytes for all math function variants.
- **Dependencies/integration/risks:** Ensures function selector bits and execution controls remain correct.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mov.asm`
- **Purpose:** Very broad `mov` coverage: type reinterpretation, saturate, predicates/flag writes, immediate vectors/scalars, ARF/flag/a0 access, sign/abs, swizzle, and regioning.
- **Important symbols/config:** `mov.sat`, `mov.{z,nz}.f*`, `WE_all`, `a0`, `f0/f1`, many immediate encodings (`VF`, scalar ints/floats).
- **Dependencies/integration/risks:** Foundational for register-file and type-conversion semantics; highly sensitive to tiny encoder changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mov.expected`
- **Purpose:** Massive golden byte corpus for `mov` cases.
- **Dependencies/integration/risks:** Core regression oracle for copy/typecast/predicate behavior and ARF interactions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mul.asm`
- **Purpose:** `mul` coverage across float/int, low-part (`mul.l`), saturate, accumulator destinations, immediates, swizzles, and mixed signedness.
- **Important symbols/config:** `mul.sat`, `mul.l.f0.0`, `acc0` destination, align1/align16 with complex regions.
- **Dependencies/integration/risks:** High risk around low/high-part semantics, accumulator routing, and immediate typing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/mul.expected`
- **Purpose:** Expected encodings for `mul.asm`.
- **Dependencies/integration/risks:** Guards opcode/subop and accumulator control stability.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/not.asm`
- **Purpose:** Unary bitwise NOT encoding with flag-setting null-dst case.
- **Important symbols/config:** `not.nz.f0.0`, align16 and align1 forms.
- **Dependencies/integration/risks:** Validates unary op + condition modifier interaction.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/not.expected`
- **Purpose:** Golden bytes for `not`.
- **Dependencies/integration/risks:** Detects unary opcode/control regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/or.asm`
- **Purpose:** Bitwise OR tests with predicates, flag-setting, scalar `a0` composition, and immediate masks.
- **Important symbols/config:** `or.nz.f0.0`, `(+f0.0)` predication, align1/align16, sub-byte destination write (`g113.21<1>UB`).
- **Dependencies/integration/risks:** Exercises mixed-width register-region encoding and ARF/address operations.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/or.expected`
- **Purpose:** Expected machine bytes for `or` suite.
- **Dependencies/integration/risks:** Confirms flag-result and subregister packing correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/pln.asm`
- **Purpose:** Plane interpolation (`pln`) encoding for 8/16-wide align1 forms.
- **Important symbols/config:** Scalar coefficient source + vector coordinate source patterns.
- **Dependencies/integration/risks:** Checks special interpolation opcode control bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/pln.expected`
- **Purpose:** Golden bytes for `pln`.
- **Dependencies/integration/risks:** Ensures interpolation instruction remains byte-stable.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rndd.asm`
- **Purpose:** Round-down (`rndd`) tests with negate, sat, and flag-setting variants.
- **Important symbols/config:** `rndd.z.f0.0`, `rndd.sat`, align1/align16, channelized destination.
- **Dependencies/integration/risks:** Sensitive to unary float rounding mode selector and condition bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rndd.expected`
- **Purpose:** Expected encodings for `rndd`.
- **Dependencies/integration/risks:** Protects rounding op mode/control emission.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rnde.asm`
- **Purpose:** Round-to-nearest-even (`rnde`) encoding.
- **Important symbols/config:** 8/16-wide align1 plus align16 vector-channel case.
- **Dependencies/integration/risks:** Ensures distinct rounding opcode from `rndd/rndz`.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rnde.expected`
- **Purpose:** Golden bytes for `rnde`.
- **Dependencies/integration/risks:** Byte-level opcode discriminator check.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rndz.asm`
- **Purpose:** Round-toward-zero (`rndz`) encoding tests.
- **Important symbols/config:** align16 swizzle case and align1 8/16 widths.
- **Dependencies/integration/risks:** Verifies correct rounding-mode subopcode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/rndz.expected`
- **Purpose:** Expected bytes for `rndz`.
- **Dependencies/integration/risks:** Prevents opcode confusion with other round ops.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/sel.asm`
- **Purpose:** Extensive `sel` coverage with predicate controls, condition flavors (`l/ge`), sat, abs/negate, immediates, and integer/float types.
- **Important symbols/config:** `sel.{l,ge}`, `sel.sat.{l,ge}`, predicate forms `(+/-f0.0[.x/.any4h/.all4h])`, align1/align16.
- **Dependencies/integration/risks:** Key for conditional move semantics and predicate/condition encoding interaction.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/sel.expected`
- **Purpose:** Golden bytes for the large `sel` matrix.
- **Dependencies/integration/risks:** Oracle for predicated compare-select field encoding and sat behavior.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/send.asm`
- **Purpose:** Massive message-send coverage (`send`) for URB, sampler, data port, render, gateway, atomics, constants, and indirect descriptors.
- **Important symbols/config:** Explicit message descriptors (`MsgDesc` comments), many op families (`sample`, `ld`, `gather4`, `resinfo`, typed/untyped atomics), `EOT`, `mlen/rlen`, align1/align16, predicate-gated sends.
- **Dependencies/integration/risks:** Critical integration test between assembler syntax and message descriptor packing; high regression risk in descriptor bits, binding/sampler IDs, response lengths, and channel mode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/send.expected`
- **Purpose:** Very large golden byte stream for all `send` variants.
- **Dependencies/integration/risks:** Core oracle for message target encoding; requires exact sync with `send.asm` order/comments.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/sendc.asm`
- **Purpose:** `sendc` (commit/control send) coverage, focused on render target write message variants and `LastRT`/`EOT` behavior.
- **Important symbols/config:** SIMD8/SIMD16 RT write modes, surface index sweep, dual-source RT writes, `mlen` variation.
- **Dependencies/integration/risks:** Ensures control-send opcode and render message descriptors are encoded correctly, especially final RT termination semantics.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/sendc.expected`
- **Purpose:** Golden encodings for all `sendc` RT-write forms.
- **Dependencies/integration/risks:** Protects descriptor-bit correctness for RT write pipelines.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/shl.asm`
- **Purpose:** Shift-left tests for scalar/vector, immediate/register shift counts, and address register manipulation.
- **Important symbols/config:** `a0` shifts, align1/align16, `WE_all`, mixed type destinations.
- **Dependencies/integration/risks:** Catches shift-count source interpretation and address-register encoding issues.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/shl.expected`
- **Purpose:** Golden bytes for `shl`.
- **Dependencies/integration/risks:** Verifies immediate/register shift-control packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/shr.asm`
- **Purpose:** Logical shift-right coverage with immediate and register counts plus scalar `WE_all` form.
- **Important symbols/config:** align1/align16, mixed source widths, immediate `5D` and `0x1`.
- **Dependencies/integration/risks:** Guards unsigned right-shift opcode/typing behavior.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/shr.expected`
- **Purpose:** Expected machine bytes for `shr`.
- **Dependencies/integration/risks:** Detects opcode/type mismatches for right shifts.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/wait.asm`
- **Purpose:** Tests `wait` on notification register channels `n0.x/y/z`.
- **Important symbols/config:** `align16 WE_all 1N` ARF wait forms.
- **Dependencies/integration/risks:** Validates special ARF operand encoding for synchronization primitive.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/wait.expected`
- **Purpose:** Golden bytes for `wait`.
- **Dependencies/integration/risks:** Ensures ARF selector/subregister encoding stays stable.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/while.asm`
- **Purpose:** Loop back-edge `while` control-flow encoding with predicates and align modes.
- **Important symbols/config:** Backward `JIP` to `LABEL0`, negative offsets, `(-f0.0)` forms.
- **Dependencies/integration/risks:** Important for signed branch-offset patching and predicate gating on loop continuation.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/while.expected`
- **Purpose:** Expected bytes for `while`.
- **Dependencies/integration/risks:** Confirms backward relative offsets encode correctly across exec widths.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/xor.asm`
- **Purpose:** Bitwise XOR coverage for register-register and immediate-mask forms.
- **Important symbols/config:** align16 channelized dst, align1 8/16-wide, immediate `0x3ff`.
- **Dependencies/integration/risks:** Validates bitwise opcode and immediate packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen7/xor.expected`
- **Purpose:** Golden bytes for `xor`.
- **Dependencies/integration/risks:** Final byte-level oracle for XOR encoding correctness.

