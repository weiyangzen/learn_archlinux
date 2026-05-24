# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/break.expected

Source group: `group-021507-a46cbea5242e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/add.asm`
- **Purpose/role:** Broad Gen4.5 `add` coverage for integer/float, vector swizzles, predicates, saturation, negation, immediates, address register writes, and message-register destinations.
- **Key symbols/config:** `align1`/`align16`, `compr`/`compr4`/`sechalf`, condition modifiers (`le`, `ge`), flag writes (`f0.0`), channel masks (`.xyzw`), `NoDDClr`/`NoDDChk`, mixed-type operands (`UW/D/F/UD`).
- **Dependencies/risks/study notes:** Depends on ELK parser + Gen4.5 encoder rules (regions, types, predication). High risk of regressions in mixed-region encodings and partial-channel writes. Study by mapping each source line to one expected line and checking execution-size/modifier bit changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/add.expected`
- **Purpose/role:** Golden byte encodings for each `add.asm` instruction; validates exact binary emission.
- **Key symbols/config:** One 16-byte instruction per line; opcode pattern corresponds to `add` with variant bits for predicate/sat/align/region/immediates.
- **Dependencies/risks/study notes:** Must stay line-synchronized with `add.asm`. Main risk is silent drift when instruction ordering changes. Study by spot-decoding predicated/sat lines and checking changed control bits only.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/and.asm`
- **Purpose/role:** Tests `and` across scalar/vector forms, immediate masks, null destinations, and flag-setting (`and.nz`).
- **Key symbols/config:** Predicate/condition outputs, `f0` read/write, `nomask`, `align1` vs `align16`, signed/unsigned forms.
- **Dependencies/risks/study notes:** Depends on boolean-op type coercion rules. Risk in `null` + condition-modifier semantics and flag register extraction. Verify `and`-with-`1` cases against expected flag behavior bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/and.expected`
- **Purpose/role:** Binary oracle for `and.asm`.
- **Key symbols/config:** Encodes opcode/control differences for `and`, `and.nz`, and operand class changes.
- **Dependencies/risks/study notes:** Any parser/type-change can invalidate many lines. Compare lines where only condition modifier changes to ensure minimal byte deltas.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/asr.asm`
- **Purpose/role:** Arithmetic shift-right coverage including negated source, flag-setting form, immediate and register shift counts.
- **Key symbols/config:** `asr`, `asr.nz`, `align1`/`align16`, scalar immediate `31`, unsigned shift-count source.
- **Dependencies/risks/study notes:** Depends on signedness handling in right-shift lowering. Risk: wrong sign-extension or shift-count type bits. Validate immediate vs register-count encodings separately.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/asr.expected`
- **Purpose/role:** Golden machine code for `asr` variants.
- **Key symbols/config:** Distinguishes flag-write/null-dst and immediate/register shift forms.
- **Dependencies/risks/study notes:** Sensitive to condition-code bit placement. Spot-check first-byte opcode consistency and predicate/control bytes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/break.asm`
- **Purpose/role:** Flow-control `break` tests for predicate polarity, jump offsets, pop counts, SIMD8/16.
- **Key symbols/config:** `Jump`, `Pop`, `(+/-f0.0)` and `(+f0.0.x)`, `align1`/`align16`.
- **Dependencies/risks/study notes:** Depends on control-flow encoding layout. Risk: wrong relative offset sign/units or pop-field placement. Verify each offset/pop pair against expected immediate words.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/break.expected`
- **Purpose/role:** Encoded reference for `break` instructions.
- **Key symbols/config:** Captures branch control opcode plus jump/pop immediates.
- **Dependencies/risks/study notes:** Very sensitive to any branch-field packing change. Study by decoding last dwords as jump/pop payload.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/cmp.asm`
- **Purpose/role:** Exhaustive compare matrix (`z/nz/ge/l/le/g`) across int/float, immediate/register, abs/negate, dst/null, flag predicates and swizzles.
- **Key symbols/config:** Heavy use of condition modifiers, `f0.0`/`f0.1`, predicated compare, scalar/vf immediates, align modes, channel masks.
- **Dependencies/risks/study notes:** Core dependency for condition-code encoder correctness. Highest regression risk area (many modifiers interact). Study in clusters: compare-opcode variant, source kind changes, and destination null/non-null forms.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/cmp.expected`
- **Purpose/role:** Golden encodings for the large compare matrix.
- **Key symbols/config:** Dense set of opcode/control permutations proving condition-modifier and predicate bitfields.
- **Dependencies/risks/study notes:** Line-order coupling is critical. Use representative triplets (same operands, different compare op) to confirm only condition bits change.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/cont.asm`
- **Purpose/role:** `cont` branch encoding checks for SIMD16 and SIMD8.
- **Key symbols/config:** `Jump`, `Pop`, align mode differences.
- **Dependencies/risks/study notes:** Depends on loop-control opcode formats. Risk in SIMD8 control-field differences. Confirm same logical jump/pop encoded differently by align mode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/cont.expected`
- **Purpose/role:** Expected binaries for `cont`.
- **Key symbols/config:** Two lines isolate align1 vs align16 control encoding.
- **Dependencies/risks/study notes:** Good canary for branch-control packing regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/do.asm`
- **Purpose/role:** Minimal loop-begin (`do`) encoding tests for SIMD16 and SIMD8.
- **Key symbols/config:** No operands; pure control op with align variant.
- **Dependencies/risks/study notes:** Depends on instruction header defaults when operands absent. Risk in default execution control bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/do.expected`
- **Purpose/role:** Golden `do` op encodings.
- **Key symbols/config:** Confirms distinct align1/align16 binary headers.
- **Dependencies/risks/study notes:** Useful baseline when debugging control-flow parser changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp2.asm`
- **Purpose/role:** Dot-product-2 instruction coverage with channel masks, swizzles, and dependency-control flags.
- **Key symbols/config:** `dp2`, destination subchannels `.x/.yz/.w`, `NoDDClr`/`NoDDChk`, mixed source access patterns.
- **Dependencies/risks/study notes:** Depends on vector-region/swizzle encoder paths. Risk in channel-enable masks and implied source replication.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp2.expected`
- **Purpose/role:** Golden bytes for `dp2` forms.
- **Key symbols/config:** Encodes channel-specific destination writes and dependency flags.
- **Dependencies/risks/study notes:** Compare lines differing only in `NoDD*` flags to validate control-bit placement.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp3.asm`
- **Purpose/role:** `dp3` coverage including predicate (`dp3.le`) and saturation.
- **Key symbols/config:** `.xyzz` vector swizzles, channel-select destinations, `NoDD*`, conditional and `.sat` variants.
- **Dependencies/risks/study notes:** Depends on extended math op encoding and cond-mod coexistence. Risk in packing sat + cond modifier combinations.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp3.expected`
- **Purpose/role:** Golden encoding set for `dp3`.
- **Key symbols/config:** Distinguishes plain, conditional, and saturated forms by control byte differences.
- **Dependencies/risks/study notes:** Spot-check last two lines (`le`, `sat`) for modifier-bit correctness.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp4.asm`
- **Purpose/role:** `dp4` instruction tests with channel destinations and dependency-control variants.
- **Key symbols/config:** Full-vector source operands, `.x/.y/.w` destinations, `NoDDClr`/`NoDDChk`.
- **Dependencies/risks/study notes:** Depends on 4-component vector math encode path. Risk in destination writemask interpretation.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dp4.expected`
- **Purpose/role:** Binary oracle for `dp4` cases.
- **Key symbols/config:** Shows precise changes for destination channel and DD flags.
- **Dependencies/risks/study notes:** Good for verifying control-word mutation without opcode drift.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dph.asm`
- **Purpose/role:** Homogeneous dot-product (`dph`) coverage, including saturation and channel variants.
- **Key symbols/config:** `.xyzx` source pattern, `.sat`, `NoDD*`, message-register destinations.
- **Dependencies/risks/study notes:** Depends on special source swizzle handling (`w=1` semantics at ISA level). Risk in incorrect source region/swizzle packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/dph.expected`
- **Purpose/role:** Expected encodings for `dph`.
- **Key symbols/config:** Differentiates sat/non-sat and channel writes.
- **Dependencies/risks/study notes:** Decode one sat line to ensure saturation bit is in instruction control, not message bits.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/else.asm`
- **Purpose/role:** `else` control-flow encoding tests with `switch` control and jump/pop fields.
- **Key symbols/config:** `switch`, `Jump`, `Pop`, align1/align16.
- **Dependencies/risks/study notes:** Depends on IF/ELSE/ENDIF structural encoding. Risk in jump distance interpretation.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/else.expected`
- **Purpose/role:** Golden bytes for `else`.
- **Key symbols/config:** Encoded jump/pop immediates with switch-bit set.
- **Dependencies/risks/study notes:** Cross-check against `if.expected` and `endif.expected` for coherent control-op family encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/endif.asm`
- **Purpose/role:** End-of-if control instruction checks.
- **Key symbols/config:** `Pop` count, `switch`, SIMD8/16 variants.
- **Dependencies/risks/study notes:** Depends on structured control-flow emission. Risk in pop-field and align-bit packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/endif.expected`
- **Purpose/role:** Expected machine code for `endif`.
- **Key symbols/config:** Minimal-operand control op with pop encoded in trailing fields.
- **Dependencies/risks/study notes:** Useful for validating structural-control opcodes after parser refactors.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/frc.asm`
- **Purpose/role:** Fractional-part (`frc`) instruction tests, with saturation, abs source, and align/compression variants.
- **Key symbols/config:** `frc`, `frc.sat`, `(abs)` modifier, `compr4`.
- **Dependencies/risks/study notes:** Depends on unary float op path and source-modifier bits. Risk: abs bit placement and sat interaction.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/frc.expected`
- **Purpose/role:** Golden encodings for `frc` forms.
- **Key symbols/config:** Captures sat and abs differences while keeping opcode stable.
- **Dependencies/risks/study notes:** Compare line 1 vs 2 to isolate sat vs abs toggles.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/if.asm`
- **Purpose/role:** `if` instruction encoding with predicates for SIMD16/8.
- **Key symbols/config:** `(+f0.0)` and `(+f0.0.x)`, `Jump`, `switch`.
- **Dependencies/risks/study notes:** Depends on predicate-control and branch target packing. Risk in channel-specific predicate select.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/if.expected`
- **Purpose/role:** Binary reference for `if`.
- **Key symbols/config:** Shows predicate + switch + jump encoding fields.
- **Dependencies/risks/study notes:** Pairwise check with `else/endif` to verify structured control-flow family consistency.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/iff.asm`
- **Purpose/role:** `iff` variant tests with positive/negative predicates and mixed SIMD widths.
- **Key symbols/config:** `(-f0.0)`, `(+f0.0.x)`, `switch`, jump immediates.
- **Dependencies/risks/study notes:** Depends on legacy/alternate IF-form support. Risk in predicate polarity bit.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/iff.expected`
- **Purpose/role:** Golden encodings for `iff`.
- **Key symbols/config:** Verifies polarity and width differences in control bytes.
- **Dependencies/risks/study notes:** Compare first and third lines to isolate polarity changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/jmpi.asm`
- **Purpose/role:** Minimal unconditional/conditional jump-immediate instruction coverage (`jmpi` with predicate and `nomask`).
- **Key symbols/config:** Execution size 1, immediate offset, align1.
- **Dependencies/risks/study notes:** Depends on scalar control-op encoding path. Risk in immediate interpretation (instruction units vs bytes).

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/jmpi.expected`
- **Purpose/role:** Golden bytes for single `jmpi` case.
- **Key symbols/config:** Compact control encoding with explicit immediate.
- **Dependencies/risks/study notes:** Good sentinel test for branch-encoding regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mach.asm`
- **Purpose/role:** Tests `mach` opcode emission with null destination and two scalar integer sources.
- **Key symbols/config:** `mach(8)`, `null` dst, align16 scalar components.
- **Dependencies/risks/study notes:** Depends on less-common arithmetic opcode table entry. Risk of opcode aliasing with other multiply-family ops.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mach.expected`
- **Purpose/role:** Golden machine encoding for `mach`.
- **Key symbols/config:** Single-line expected opcode/control.
- **Dependencies/risks/study notes:** Acts as opcode regression guard for rare instruction.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mov.asm`
- **Purpose/role:** Very broad `mov` coverage: type reinterpretation, immediates, predication, saturation, abs/neg, indirect `g[a0]`, flag/register transfers, writemasks, align/compression modes.
- **Key symbols/config:** `mov`/`mov.nz`, `.sat`, `(+f0.*)` predicates, `nomask`, vector immediates (`VF`), `NoDD*`, mixed dst/src types (`D/F/UW/UD`), message regs (`m*`), flag reg (`f0.1`), acc reads.
- **Dependencies/risks/study notes:** Central dependency for register-region/type conversion encoding. Highest risk: cross-file parser/encoder changes breaking many corner cases. Study by grouping cases: immediate encodes, predicate variants, indirect addressing, and flag-transfer semantics.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mov.expected`
- **Purpose/role:** Large golden corpus for `mov` encoding across many edge cases.
- **Key symbols/config:** Encodes exhaustive control/type/region combinations and immediate payload layouts.
- **Dependencies/risks/study notes:** Extremely sensitive to any field-packing change; line-sync must remain exact. Use targeted diffing when updating assembler to localize which class regressed.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mul.asm`
- **Purpose/role:** `mul` coverage for float/int, sat, condition modifiers (`g/l/nz`), immediate scales, vector immediates/swizzles, accumulator destination, and mixed align modes.
- **Key symbols/config:** `mul`, `mul.sat`, `mul.g/l/nz.f0.0`, `.xyz/.w` channel writes, `NoDD*`, scalar/vector immediates, `compr4`.
- **Dependencies/risks/study notes:** Depends on arithmetic opcode + condition-modifier interaction and type/region handling. Risks in integer-vs-float multiply encoding and sat+cond combinations. Study by comparing plain/sat/cond variants with same operands.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/mul.expected`
- **Purpose/role:** Golden encodings for all `mul` variants.
- **Key symbols/config:** Demonstrates opcode stability with control-bit variation for sat/flags and operand forms.
- **Dependencies/risks/study notes:** Validate immediates (e.g., 16F, 0.5F, VF patterns) appear in correct trailing dwords.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/not.asm`
- **Purpose/role:** Bitwise NOT coverage for align1/align16 and unary source modifier forms.
- **Key symbols/config:** `not`, signed destination, negated-source syntax usage in test input.
- **Dependencies/risks/study notes:** Depends on unary logic opcode mapping and source-modifier interpretation. Risk that parser normalizes source modifier incorrectly for `not`.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/not.expected`
- **Purpose/role:** Expected bytes for `not` cases.
- **Key symbols/config:** Three concise encodings isolate width/alignment/source-form differences.
- **Dependencies/risks/study notes:** Useful micro-test for unary logic control fields.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/or.asm`
- **Purpose/role:** `or` opcode tests with register/immediate sources, predication, align modes, and message-reg destination.
- **Key symbols/config:** `(+f0.0)` predicated forms, `UD` types, immediate `0x3f800000UD`.
- **Dependencies/risks/study notes:** Depends on logic-op immediate handling and predicate bits. Risk in `.x/.w` subregister destination packing.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/or.expected`
- **Purpose/role:** Golden binaries for `or`.
- **Key symbols/config:** Shows non-predicated vs predicated encodings and align1/16 deltas.
- **Dependencies/risks/study notes:** Cross-check against `xor.expected`/`and.expected` for consistent logic-family encoding style.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/pln.asm`
- **Purpose/role:** `pln` (plane) interpolation instruction coverage for SIMD8/16 and compr4 destination.
- **Key symbols/config:** Scalar coefficient source (`g*.4`) plus vector source, `align1`, `compr/compr4`.
- **Dependencies/risks/study notes:** Depends on interpolation opcode encoding and source-role ordering. Risk in swapped source encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/pln.expected`
- **Purpose/role:** Expected machine code for `pln`.
- **Key symbols/config:** Three lines isolate width and destination-class differences.
- **Dependencies/risks/study notes:** Good reference for `pln` opcode and operand-order verification.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/rndd.asm`
- **Purpose/role:** Round-down (`rndd`) tests with SIMD16, scalar-channel operations, abs modifier, and dependency-control flags.
- **Key symbols/config:** `rndd`, `(abs)` source, `.x/.y` dst channels, `NoDD*`.
- **Dependencies/risks/study notes:** Depends on unary math opcode and source modifier bits. Risk in channel selector + NoDD flag interactions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/rndd.expected`
- **Purpose/role:** Golden bytes for `rndd` variants.
- **Key symbols/config:** Encodes abs and channel/write-control differences.
- **Dependencies/risks/study notes:** Compare 2nd/3rd lines to isolate abs-bit effect.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/sel.asm`
- **Purpose/role:** Extensive `sel` coverage with predicate modes (`any4h/all4h`, channel predicates), signed/unsigned/float forms, sat, abs/neg modifiers, immediates, and scalar/vector lanes.
- **Key symbols/config:** `(+/-f0.0[.x/.y/.z])`, `sel.sat`, `align1/16`, `compr4`, `NoDD*`, null/immediate interplay.
- **Dependencies/risks/study notes:** Depends on predication model + conditional select opcode encoding. High risk around predicate-control nibble and sign/abs modifier combinations. Study by grouping by predicate flavor and checking expected control-byte mutations.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/sel.expected`
- **Purpose/role:** Golden encoding set for large `sel` matrix.
- **Key symbols/config:** Captures many predicate-control combinations and sat/modifier interactions.
- **Dependencies/risks/study notes:** Line mapping is critical; failures often indicate predicate-control packing regressions first.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/send.asm`
- **Purpose/role:** Comprehensive `send` message test corpus across math/sampler/urb/render target read-write descriptors, varying `mlen/rlen`, surface IDs, EOT, SIMD8/16, scalar/vector math functions.
- **Key symbols/config:** `send(exec) SFID dst src msg_desc`, descriptor comments (math op codes, sampler tuples, RT/URB controls), `EOT`, `nomask`, `compr`, channel-specific dsts.
- **Dependencies/risks/study notes:** Depends on message descriptor encoder, SFID routing, and control-word assembly. This is a major integration point between ISA assembler and fixed-function pipeline protocols. Highest risk: descriptor bitfield packing and EOT semantics; study by decoding descriptor dwords against inline comments.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/send.expected`
- **Purpose/role:** Large golden byte reference for `send` descriptors and control fields.
- **Key symbols/config:** Encodes SFID/opcode header plus descriptor immediates; comments in `.asm` are the semantic key.
- **Dependencies/risks/study notes:** Most fragile file for protocol changes; even small descriptor schema updates produce broad diffs. Validate with targeted descriptor decoding rather than raw byte diff alone.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/shl.asm`
- **Purpose/role:** Left-shift instruction tests for immediate and register shift counts, align1/16, scalar and vector-ish forms.
- **Key symbols/config:** `shl`, immediate `4`, mixed signed/unsigned destinations, compr variants.
- **Dependencies/risks/study notes:** Depends on shift opcode and shift-count source typing. Risk with immediate-vs-register count encode path.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/shl.expected`
- **Purpose/role:** Golden bytes for `shl`.
- **Key symbols/config:** Distinguishes operand-source mode and align differences.
- **Dependencies/risks/study notes:** Compare last line (register count) to immediate lines to confirm source-kind field use.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/shr.asm`
- **Purpose/role:** Minimal logical shift-right test (`shr`) on subregister with immediate count and `nomask`.
- **Key symbols/config:** Single-lane exec, subregister destination (`g10.4`), immediate `4`.
- **Dependencies/risks/study notes:** Depends on subregister addressing and scalar control defaults. Risk of off-by-subreg encoding bugs.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/shr.expected`
- **Purpose/role:** Single golden encoding for `shr` case.
- **Key symbols/config:** Compact baseline for scalar subregister shift encode.
- **Dependencies/risks/study notes:** Useful sanity check for lane-1 instruction format.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/while.asm`
- **Purpose/role:** Loop-back `while` encoding with negative jumps and predicate variants for SIMD16/8.
- **Key symbols/config:** Signed negative `Jump` values, `(-f0.0)` and `(-f0.0.x)`.
- **Dependencies/risks/study notes:** Depends on relative-branch sign handling and predicate-control. Risk in two’s-complement jump encoding.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/while.expected`
- **Purpose/role:** Golden bytes for `while` branch-back forms.
- **Key symbols/config:** Trailing words encode negative offsets (`ff..` patterns).
- **Dependencies/risks/study notes:** Confirm jump sign and magnitude decoding first when failures occur.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/xor.asm`
- **Purpose/role:** `xor` logic-op checks for align1 and align16 with scalar/subchannel forms.
- **Key symbols/config:** Unsigned integer types, two-source register forms, `compr`.
- **Dependencies/risks/study notes:** Depends on logic opcode table and region encoding. Risk is low but useful for opcode-family consistency checks.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4.5/xor.expected`
- **Purpose/role:** Golden binary outputs for `xor` cases.
- **Key symbols/config:** Two concise lines validating align and operand addressing variants.
- **Dependencies/risks/study notes:** Cross-compare with `or.expected`/`and.expected` when debugging logic opcode regressions.

