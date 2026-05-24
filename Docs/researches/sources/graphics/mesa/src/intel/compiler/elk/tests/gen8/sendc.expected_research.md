# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/sendc.expected

Source group: `group-021513-19d1484bcf8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `add.asm`
- **Purpose:** Exercises Gen8 `add` encoding across widths (1/8/16/32), types (`D/UD/F/DF/UW/Q`), modifiers (`sat`, condition codes, predicates), and addressing (`a0`, swizzles, negation).
- **Important symbols/config:** `align1/align16`, `WE_all`, quarter controls (`1Q/2Q/1H/2H/1N`), flag writes (`f0.0`), null destination checks.
- **Dependencies/integration:** Input to ELK assembler test path; paired with `add.expected` to lock binary output.
- **Risks/study notes:** Very broad surface; easy to regress on mixed type coercion, predicate+sat interactions, and regioning/swizzle edge cases.

### `add.expected`
- **Purpose:** Golden machine-code bytes for every `add.asm` case.
- **Important symbols/config:** Per-instruction 16-byte encoding blocks; opcode/control bits vary with exec size, condition modifiers, and operand forms.
- **Dependencies/integration:** Used by regression test compare (assembler output vs expected bytes).
- **Risks/study notes:** Any backend bitfield change will fail many lines; useful as a byte-level diff map for pinpointing encoder regressions.

### `and.asm`
- **Purpose:** Covers bitwise `and` on scalar/vector, immediate masks, complements, flag-setting (`z/nz`) forms, and integer widths incl. `UQ`.
- **Important symbols/config:** `~` source modifier, null destination for compare-style flag updates, `WE_all` scalar forms.
- **Dependencies/integration:** Source fixture for `and.expected`.
- **Risks/study notes:** Complement + flag semantics are common regression points; also tests mixed regioning (`g32.1<8,4,2>`).

### `and.expected`
- **Purpose:** Golden encodings for `and` instruction variants.
- **Important symbols/config:** Encodes predicate/condition bits and immediate mask forms used by control-flow lowering.
- **Dependencies/integration:** Byte-compare oracle for assembler correctness.
- **Risks/study notes:** Good reference for how `and` doubles as bit-test (`null` dest + condition modifier).

### `asr.asm`
- **Purpose:** Arithmetic shift-right coverage for immediate shifts, signed source forms, and flag-writing variants.
- **Important symbols/config:** `asr.nz.f0.0`, negated word source (`-g0...W`), exec sizes 8/16.
- **Dependencies/integration:** Paired with `asr.expected`.
- **Risks/study notes:** Signed-extension behavior and source type (`W`→`D`) handling are key checks.

### `asr.expected`
- **Purpose:** Golden bytes for `asr` cases.
- **Important symbols/config:** Encodes condition-modifier variants and immediate shift amount (`15/31` etc.).
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Small file; high signal for ASR opcode/control-field regressions.

### `bfe.asm`
- **Purpose:** Tests `bfe` (bit-field extract) in align16 for `UD` and `D`, SIMD8/16.
- **Important symbols/config:** 3-source align16 syntax with packed 4-wide regions.
- **Dependencies/integration:** Paired with `bfe.expected`.
- **Risks/study notes:** 3-source align16 encodings are fragile and generation-specific.

### `bfe.expected`
- **Purpose:** Golden bytes for `bfe`.
- **Important symbols/config:** Distinct opcode/control pattern for 3-source align16 instructions.
- **Dependencies/integration:** Encoder regression guard.
- **Risks/study notes:** Useful for validating source slot ordering in 3-source instructions.

### `bfi1.asm`
- **Purpose:** Tests `bfi1` (bitfield insert helper form) in align1 SIMD8/16.
- **Important symbols/config:** Two explicit sources in syntax; typed as integer.
- **Dependencies/integration:** Paired with `bfi1.expected`.
- **Risks/study notes:** Distinguishes from `bfi2`; opcode/form confusion is a common pitfall.

### `bfi1.expected`
- **Purpose:** Golden bytes for `bfi1`.
- **Important symbols/config:** Confirms opcode/control difference from related bitfield ops.
- **Dependencies/integration:** Assembler byte-compare.
- **Risks/study notes:** Small targeted sanity check.

### `bfi2.asm`
- **Purpose:** Tests `bfi2` align16 3-source form (SIMD8/16).
- **Important symbols/config:** Packed 4x regioning in align16.
- **Dependencies/integration:** Paired with `bfi2.expected`.
- **Risks/study notes:** Another high-risk 3-source encoding path.

### `bfi2.expected`
- **Purpose:** Golden bytes for `bfi2`.
- **Important symbols/config:** 3-source message-like packed encoding fields.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Good comparator against `bfe`/`csel`/`mad` align16 3-src encodings.

### `bfrev.asm`
- **Purpose:** Covers bit-reverse instruction `bfrev` for SIMD8/16.
- **Important symbols/config:** Unary integer op in align1.
- **Dependencies/integration:** Paired with `bfrev.expected`.
- **Risks/study notes:** Simple opcode smoke test.

### `bfrev.expected`
- **Purpose:** Golden bytes for `bfrev`.
- **Important symbols/config:** Minimal unary encoding baseline.
- **Dependencies/integration:** Byte oracle.
- **Risks/study notes:** Helps detect accidental opcode remaps.

### `break.asm`
- **Purpose:** Validates structured control-flow `break` encoding and JIP/UIP patching with predicates.
- **Important symbols/config:** Labels, relative targets, predicate `(+f0.0)`.
- **Dependencies/integration:** Paired with `break.expected`.
- **Risks/study notes:** Branch distance calculation and predicate bit placement are core risks.

### `break.expected`
- **Purpose:** Golden branch encodings for `break`.
- **Important symbols/config:** Encodes JIP/UIP immediates with different exec sizes.
- **Dependencies/integration:** Control-flow assembler regression test.
- **Risks/study notes:** Useful to verify label resolution math.

### `cbit.asm`
- **Purpose:** Tests `cbit` (population count) for SIMD8/16.
- **Important symbols/config:** Unary `UD` operation.
- **Dependencies/integration:** Paired with `cbit.expected`.
- **Risks/study notes:** Basic opcode coverage.

### `cbit.expected`
- **Purpose:** Golden bytes for `cbit`.
- **Important symbols/config:** Unary opcode with exec-size control differences.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Quick check for integer-unary instruction table stability.

### `cmp.asm`
- **Purpose:** Extensive compare coverage across types (`D/UD/F/DF/Q/UQ/UW`), relations (`z/nz/l/le/g/ge`), predicates, abs/neg, immediates, null/non-null destinations.
- **Important symbols/config:** Heavy use of condition modifiers and flag registers (`f0.0`, `f0.1`), align1/align16, mixed regioning and scalar-source forms.
- **Dependencies/integration:** Core source fixture paired with massive `cmp.expected`.
- **Risks/study notes:** Highest regression surface in ALU compare path; great study corpus for condition-code encoding.

### `cmp.expected`
- **Purpose:** Golden byte matrix for all `cmp.asm` forms.
- **Important symbols/config:** Encodes many combinations of relation opcode bits, predicate control, type controls, and immediate payloads.
- **Dependencies/integration:** Major assembler correctness gate.
- **Risks/study notes:** Byte diffs are diagnostic but noisy; best analyzed by narrowing to changed instruction form.

### `cont.asm`
- **Purpose:** Tests `cont` control-flow instruction with label patching for SIMD8/16.
- **Important symbols/config:** JIP/UIP label semantics.
- **Dependencies/integration:** Paired with `cont.expected`.
- **Risks/study notes:** Verifies continue target computation.

### `cont.expected`
- **Purpose:** Golden bytes for `cont`.
- **Important symbols/config:** Branch offsets per exec size.
- **Dependencies/integration:** Control-flow encoding oracle.
- **Risks/study notes:** Small but important for loop lowering.

### `cr0.asm`
- **Purpose:** Tests direct `cr0` bit masking/or-ing with `switch` control to toggle mode bits.
- **Important symbols/config:** Scalar `and/or` on control register, many immediate masks.
- **Dependencies/integration:** Paired with `cr0.expected`; validates special-register access encoding.
- **Risks/study notes:** Sensitive to reserved/control-bit mapping; high architectural coupling.

### `cr0.expected`
- **Purpose:** Golden bytes for `cr0` register manipulation.
- **Important symbols/config:** Encodes `switch` and control-register addressing fields.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Good reference for non-GRF register encoding.

### `csel.asm`
- **Purpose:** Tests conditional-select (`csel`) align16 forms, multiple relations, saturation, and source modifiers.
- **Important symbols/config:** 3-source align16 style with relation suffixes (`nz/le/l/g`), abs/neg.
- **Dependencies/integration:** Paired with `csel.expected`.
- **Risks/study notes:** Predicate/relation encoding and source-slot ordering are common failures.

### `csel.expected`
- **Purpose:** Golden bytes for `csel`.
- **Important symbols/config:** Captures relation/sat/control bits for 3-source align16 op.
- **Dependencies/integration:** Assembler regression lock.
- **Risks/study notes:** Useful compare point with `mad`/`lrp` encodings.

### `else.asm`
- **Purpose:** Tests `else` instruction with JIP/UIP for SIMD8/16/32.
- **Important symbols/config:** Single label target in structured CF.
- **Dependencies/integration:** Paired with `else.expected`.
- **Risks/study notes:** Offset scaling with exec size is key.

### `else.expected`
- **Purpose:** Golden bytes for `else`.
- **Important symbols/config:** Encoded branch distances shrink as instruction moves closer to label.
- **Dependencies/integration:** CF regression oracle.
- **Risks/study notes:** Good sanity check of label patch pass.

### `endif.asm`
- **Purpose:** Tests `endif` with JIP targets for SIMD8/16/32.
- **Important symbols/config:** Structured CF closure.
- **Dependencies/integration:** Paired with `endif.expected`.
- **Risks/study notes:** Ensures proper end-if patching.

### `endif.expected`
- **Purpose:** Golden bytes for `endif`.
- **Important symbols/config:** Encodes JIP relative offsets per exec size.
- **Dependencies/integration:** Control-flow byte baseline.
- **Risks/study notes:** Complements `if/else` tests.

### `fbh.asm`
- **Purpose:** Tests `fbh` (find bit high) for SIMD8/16 signed integer.
- **Important symbols/config:** Unary op on `D`.
- **Dependencies/integration:** Paired with `fbh.expected`.
- **Risks/study notes:** Simple opcode coverage.

### `fbh.expected`
- **Purpose:** Golden bytes for `fbh`.
- **Important symbols/config:** Unary integer encoding.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Validates ALU unary opcode map.

### `fbl.asm`
- **Purpose:** Tests `fbl` (find bit low), including scalar `mask0` source form.
- **Important symbols/config:** `mask0` special register and SIMD8/16 GRF forms.
- **Dependencies/integration:** Paired with `fbl.expected`.
- **Risks/study notes:** Special-register sourcing path is an important edge case.

### `fbl.expected`
- **Purpose:** Golden bytes for `fbl`.
- **Important symbols/config:** Includes one encoding for `mask0` source.
- **Dependencies/integration:** Byte-compare oracle.
- **Risks/study notes:** Good for checking special-register decode/encode.

### `frc.asm`
- **Purpose:** Tests `frc` (fractional part) for SIMD8/16 float.
- **Important symbols/config:** Unary float op.
- **Dependencies/integration:** Paired with `frc.expected`.
- **Risks/study notes:** Straightforward floating unary coverage.

### `frc.expected`
- **Purpose:** Golden bytes for `frc`.
- **Important symbols/config:** Encodes float unary operation with exec-size variants.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Baseline check for math-lite float opcodes.

### `halt.asm`
- **Purpose:** Validates `halt` encoding, predicates, and JIP/UIP handling.
- **Important symbols/config:** `(-f0.1.any4h)` predicate variant and unconditional forms.
- **Dependencies/integration:** Paired with `halt.expected`.
- **Risks/study notes:** Predicate control on termination instruction is sensitive.

### `halt.expected`
- **Purpose:** Golden bytes for `halt`.
- **Important symbols/config:** Captures predicate-control bits and relative targets.
- **Dependencies/integration:** Control-flow termination regression guard.
- **Risks/study notes:** Mis-encoding can be catastrophic at runtime; valuable low-level check.

### `if.asm`
- **Purpose:** Tests `if` with positive/negative predicates across SIMD8/16/32 and label patching.
- **Important symbols/config:** `(+/-f0.0)` and JIP/UIP.
- **Dependencies/integration:** Paired with `if.expected`.
- **Risks/study notes:** Ensures predicate inversion and offset math correctness.

### `if.expected`
- **Purpose:** Golden bytes for `if`.
- **Important symbols/config:** Encodes predicate polarity and exec-size-dependent control bits.
- **Dependencies/integration:** Core CF regression oracle.
- **Risks/study notes:** Use with `else/endif` to debug structured CF failures end-to-end.

### `lrp.asm`
- **Purpose:** Tests `lrp` (linear interpolate) align16, including `sat` and flag-writing variant.
- **Important symbols/config:** 3-source float op, condition modifier `.z`.
- **Dependencies/integration:** Paired with `lrp.expected`.
- **Risks/study notes:** 3-source float encoding with sat/flags is high-value coverage.

### `lrp.expected`
- **Purpose:** Golden bytes for `lrp`.
- **Important symbols/config:** Encodes 3-source align16 with sat and condition modifier toggles.
- **Dependencies/integration:** Assembler regression oracle.
- **Risks/study notes:** Useful cross-check with `mad` 3-source float behavior.

### `lzd.asm`
- **Purpose:** Tests `lzd` (leading zero detect) for SIMD8/16.
- **Important symbols/config:** Unary `UD` op.
- **Dependencies/integration:** Paired with `lzd.expected`.
- **Risks/study notes:** Minimal opcode sanity coverage.

### `lzd.expected`
- **Purpose:** Golden bytes for `lzd`.
- **Important symbols/config:** Encodes unary integer op for two exec sizes.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Small but catches opcode-table drift.

### `mach.asm`
- **Purpose:** Tests `mach` high multiply behavior with `AccWrEnable`, signed/unsigned immediates, and both quarters.
- **Important symbols/config:** Explicit accumulator side effects.
- **Dependencies/integration:** Paired with `mach.expected`.
- **Risks/study notes:** Accumulator write control is specialized and easy to break.

### `mach.expected`
- **Purpose:** Golden bytes for `mach`.
- **Important symbols/config:** Includes control-bit for `AccWrEnable` and immediate constants.
- **Dependencies/integration:** Byte oracle.
- **Risks/study notes:** Critical for validating MUL/MACH split semantics.

### `mad.asm`
- **Purpose:** Very broad `mad` 3-source coverage across `F/DF`, sat, predicates, condition modifiers, abs/neg combos, align16 variants.
- **Important symbols/config:** Extensive modifier matrix, including scalar swizzled sources and relational flag forms.
- **Dependencies/integration:** Paired with large `mad.expected`.
- **Risks/study notes:** One of the densest 3-source encoders; prime regression hotspot.

### `mad.expected`
- **Purpose:** Golden byte matrix for all `mad` forms.
- **Important symbols/config:** Captures source slot placement, modifier bits, sat/cond/predicate controls.
- **Dependencies/integration:** Major assembler regression fixture.
- **Risks/study notes:** Byte diffs need form-by-form narrowing; very high churn sensitivity.

### `math.asm`
- **Purpose:** Tests `math` op family (`sqrt/inv/intmod/rsq/pow/log/cos/intdiv/sin/exp`) with sat and mixed exec sizes.
- **Important symbols/config:** Function selector encoded in instruction/message fields, mixed null/GRF second source forms.
- **Dependencies/integration:** Paired with `math.expected`.
- **Risks/study notes:** Function sub-op selector and immediate operand forms are key failure points.

### `math.expected`
- **Purpose:** Golden bytes for `math` instruction family.
- **Important symbols/config:** Encodes per-function sub-op IDs and sat/predicate state.
- **Dependencies/integration:** Math pipeline encoder regression oracle.
- **Risks/study notes:** Excellent reference when validating per-function selector encoding.

### `mov.asm`
- **Purpose:** Massive `mov` coverage: types/conversions (`B/W/UW/UD/D/F/DF/HF/Q/UQ`), flags, predication, sat, immediates, special regs (`f0/f1/a0/cr-like`, `tm0`, `mask0`), regioning.
- **Important symbols/config:** Nearly every destination/source class and control modifier used by backend lowering.
- **Dependencies/integration:** Paired with huge `mov.expected`.
- **Risks/study notes:** Highest breadth single-op test; catches many generic encoder bugs beyond `mov`.

### `mov.expected`
- **Purpose:** Golden byte corpus for all `mov` variants.
- **Important symbols/config:** Encodes conversion controls, flag/predicate bits, special register addressing, immediate payloads.
- **Dependencies/integration:** Foundational byte-level regression oracle.
- **Risks/study notes:** Very noisy on changes; best debug by isolating one failing line and decoding fields incrementally.

### `mul.asm`
- **Purpose:** Covers `mul` across float/int/DF/UQ/Q, accumulator destination, sat, condition flags, immediate scale factors, mixed exec sizes.
- **Important symbols/config:** `acc0` destinations, `.l/.z/.nz/.sat` variants, scalar and vector forms.
- **Dependencies/integration:** Paired with `mul.expected`.
- **Risks/study notes:** Accumulator and mixed-width integer multiply semantics are common bug sources.

### `mul.expected`
- **Purpose:** Golden bytes for multiply variants.
- **Important symbols/config:** Encodes control for accumulator writes, condition modifiers, and immediate constants.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Good place to verify integer-vs-float opcode submodes.

### `nop.asm`
- **Purpose:** Minimal single `nop` fixture.
- **Important symbols/config:** No operands.
- **Dependencies/integration:** Paired with `nop.expected`.
- **Risks/study notes:** Ensures canonical no-op encoding is stable.

### `nop.expected`
- **Purpose:** Golden bytes for `nop`.
- **Important symbols/config:** Single 16-byte all-zero-like canonical pattern.
- **Dependencies/integration:** Baseline sanity check.
- **Risks/study notes:** Useful as a control case when parser/encoder scaffolding is suspect.

### `not.asm`
- **Purpose:** Tests bitwise `not` for SIMD8/16.
- **Important symbols/config:** Unary `D` forms with direct and regioned source.
- **Dependencies/integration:** Paired with `not.expected`.
- **Risks/study notes:** Simple unary integer opcode check.

### `not.expected`
- **Purpose:** Golden bytes for `not`.
- **Important symbols/config:** Distinguishes exec-size controls.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Small targeted coverage.

### `or.asm`
- **Purpose:** Tests `or` with flags, immediate constants, predicates, scalar `a0` writes, and complement-source cases.
- **Important symbols/config:** `or.nz.f0.0`, `(+f0.0)` predication, mixed widths (`UD/UW`), `~` source modifier.
- **Dependencies/integration:** Paired with `or.expected`.
- **Risks/study notes:** Important for control-register/message-descriptor construction patterns.

### `or.expected`
- **Purpose:** Golden bytes for `or` forms.
- **Important symbols/config:** Encodes immediate and predication paths used in backend setup code.
- **Dependencies/integration:** Byte-compare oracle.
- **Risks/study notes:** Useful reference for `a0` immediate OR encodings.

### `pln.asm`
- **Purpose:** Tests plane interpolation instruction `pln` with sat and condition modifiers across SIMD8/16.
- **Important symbols/config:** Float src0 scalar + src1 vector form, `.g/.l/.nz` and `.sat`.
- **Dependencies/integration:** Paired with `pln.expected`.
- **Risks/study notes:** Specialized graphics opcode; flags+sat combinations are high-value coverage.

### `pln.expected`
- **Purpose:** Golden bytes for `pln` variants.
- **Important symbols/config:** Captures condition-modifier and sat bit toggles on same opcode.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Helps verify interpolation path encoding on Gen8.

### `rndd.asm`
- **Purpose:** Tests round-down instruction `rndd` with sat and `.z` flag variant.
- **Important symbols/config:** Unary float op with null destination check.
- **Dependencies/integration:** Paired with `rndd.expected`.
- **Risks/study notes:** Condition modifier handling on unary float op is key.

### `rndd.expected`
- **Purpose:** Golden bytes for `rndd`.
- **Important symbols/config:** Encodes sat and flag-write forms.
- **Dependencies/integration:** Byte oracle.
- **Risks/study notes:** Good to compare against `rnde/rndz` opcode family.

### `rnde.asm`
- **Purpose:** Tests round-to-nearest-even instruction `rnde`.
- **Important symbols/config:** SIMD8/16 float unary.
- **Dependencies/integration:** Paired with `rnde.expected`.
- **Risks/study notes:** Basic math-unary opcode coverage.

### `rnde.expected`
- **Purpose:** Golden bytes for `rnde`.
- **Important symbols/config:** Unary float opcode with exec-size variations.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Family consistency check with `rndd/rndz`.

### `rndz.asm`
- **Purpose:** Tests round-toward-zero instruction `rndz`.
- **Important symbols/config:** SIMD8/16 float unary, one scalar-source style.
- **Dependencies/integration:** Paired with `rndz.expected`.
- **Risks/study notes:** Confirms source-region handling for unary rounding ops.

### `rndz.expected`
- **Purpose:** Golden bytes for `rndz`.
- **Important symbols/config:** Encodes exec-size and source addressing differences.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Helps isolate opcode-subfunction mapping bugs.

### `sel.asm`
- **Purpose:** Broad `sel` coverage over signed/unsigned/float/double/64-bit compares, sat variants, predicates, abs/neg modifiers, and condition relations.
- **Important symbols/config:** `sel.l/ge`, `sel.sat.l`, predicate polarity, mixed align1 quarters.
- **Dependencies/integration:** Paired with `sel.expected`.
- **Risks/study notes:** High interaction surface between compare relation bits and source modifiers.

### `sel.expected`
- **Purpose:** Golden bytes for all `sel` variants.
- **Important symbols/config:** Encodes relation/sat/predicate bits and mixed-type operand controls.
- **Dependencies/integration:** Assembler regression fixture.
- **Risks/study notes:** Useful for debugging conditional-move lowering correctness.

### `send.expected`
- **Purpose:** Large golden corpus for `send` message encodings (source `.asm` not in this work item).
- **Important symbols/config:** Many descriptor patterns, message lengths (`mlen/rlen`), send variants, and execution controls.
- **Dependencies/integration:** Acts as byte oracle for message-encoding path in ELK backend tests.
- **Risks/study notes:** Without matching source file in this chunk, interpret as downstream expected-output anchor; high sensitivity to descriptor bitfield changes.

### `sendc.asm`
- **Purpose:** Extensive `sendc` coverage for render-target writes: SIMD8/16, LastRT/EOT, dual-source low/high, varying surfaces and message lengths.
- **Important symbols/config:** Explicit immediate descriptors (e.g., `0x8c0b140X`, `0x940b100X`), predicate on sendc, EOT flag.
- **Dependencies/integration:** Paired with `sendc.expected`; validates message descriptor packing and control bits.
- **Risks/study notes:** Critical path for render backend; descriptor bit mistakes can silently corrupt RT writes.

### `sendc.expected`
- **Purpose:** Golden byte map for every `sendc.asm` descriptor case.
- **Important symbols/config:** Encodes SFID/message-desc/control-state combinations and EOT/predicate bits.
- **Dependencies/integration:** Primary regression oracle for `sendc` encoder.
- **Risks/study notes:** High-volume but structured; grouping by descriptor suffix is effective for debugging.

### `shl.asm`
- **Purpose:** Tests logical left shift across scalar/vector, immediate and register shifts, integer widths, and `Q` forms.
- **Important symbols/config:** `a0` writes, `WE_all`, mixed source widths (`UW/UD/D/Q`), quarter controls.
- **Dependencies/integration:** Paired with `shl.expected`.
- **Risks/study notes:** Shift-count source typing and regioning are common edge cases.

### `shl.expected`
- **Purpose:** Golden bytes for `shl` variants.
- **Important symbols/config:** Encodes immediate vs register-count forms and scalar special-register destination.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Good counterpart to `shr` for shift family validation.

### `shr.asm`
- **Purpose:** Tests logical right shift with immediates, vector immediates (`V`), flag-write variant, and mixed packing (`UW` destinations with `UB` source).
- **Important symbols/config:** `.z.f0.0`, regioned packed byte extraction patterns.
- **Dependencies/integration:** Paired with `shr.expected`.
- **Risks/study notes:** Packed-region + shift immediate vector forms are easy to mis-encode.

### `shr.expected`
- **Purpose:** Golden bytes for `shr`.
- **Important symbols/config:** Captures `.z` condition modifier and packed `V` immediate encoding.
- **Dependencies/integration:** Byte-compare oracle.
- **Risks/study notes:** Useful for verifying packed lane extraction transforms.

### `wait.asm`
- **Purpose:** Tests scoreboard notification waits (`wait` on `n0`, `n0.1`, `n0.2`).
- **Important symbols/config:** Special notification register addressing in scalar form.
- **Dependencies/integration:** Paired with `wait.expected`.
- **Risks/study notes:** Specialized encoding path for synchronization instructions.

### `wait.expected`
- **Purpose:** Golden bytes for `wait`.
- **Important symbols/config:** Distinguishes subregister offset encoding (`n0`, `.1`, `.2`).
- **Dependencies/integration:** Synchronization encoding oracle.
- **Risks/study notes:** Small but critical for correctness of low-level dependency waits.

### `while.asm`
- **Purpose:** Tests loop-back `while` with/without predicate and SIMD8/16 offsets.
- **Important symbols/config:** Backward label jumps, `(-f0.0)` predicate forms.
- **Dependencies/integration:** Paired with `while.expected`.
- **Risks/study notes:** Backward relative offset calculation and predicate bit placement are key checks.

### `while.expected`
- **Purpose:** Golden bytes for `while`.
- **Important symbols/config:** Negative relative offsets (`ff...`) for loop back-edges.
- **Dependencies/integration:** Control-flow regression oracle.
- **Risks/study notes:** Complements `break/cont/if/else/endif` for full structured-loop encoding coverage.

### `xor.asm`
- **Purpose:** Tests `xor` for vector and complement-source case.
- **Important symbols/config:** Mixed direct and `~` modified source forms.
- **Dependencies/integration:** Paired with `xor.expected`.
- **Risks/study notes:** Simple but verifies source modifier encoding on bitwise op.

### `xor.expected`
- **Purpose:** Golden bytes for `xor`.
- **Important symbols/config:** Encodes vector-width and complemented source controls.
- **Dependencies/integration:** Regression oracle.
- **Risks/study notes:** Good minimal check for logical-op table stability.

