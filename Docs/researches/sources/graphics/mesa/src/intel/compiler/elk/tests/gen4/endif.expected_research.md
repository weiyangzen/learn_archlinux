# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/endif.expected

Source group: `group-021506-12bc492be29e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/add.asm`
- **Purpose:** Exhaustive Gen4 `add` instruction syntax coverage across scalar/vector, integer/float/unsigned types, align1 vs align16, predicates, and saturation.
- **Important symbols/config:** Uses `add`, `add.sat`, conditional forms (`add.le.f0.0`, `add.ge.f0.0`), swizzles/masks (`.xyzz`, `.x`), immediates (scalar and packed VF), negation, message regs (`m*`), addr reg (`a0`), and scheduling flags (`NoDDClr`, `NoDDChk`, `compr`, `sechalf`).
- **Dependencies/integration role:** Source-side input for assembler/encoder tests; each line maps 1:1 to `add.expected` bytes as a golden contract.
- **Risks/study notes:** High risk around regioning/swizzle encoding, mixed-type coercion (`UW`→`F`), and predicate/flag bit placement.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/add.expected`
- **Purpose:** Golden machine-code encodings for all `add.asm` cases.
- **Important symbols/config:** One 16-byte hex record per instruction; opcode/control fields reflect saturation, condition modifiers, execution size, and addressing mode.
- **Dependencies/integration role:** Compared by test harness against current encoder output; detects regressions in binary emission.
- **Risks/study notes:** Any line-order drift or textual test edits without byte updates causes false failures; endianness/field packing mistakes surface here first.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/and.asm`
- **Purpose:** Validates Gen4 bitwise `and` behavior including flag-setting (`and.nz.f0.0`) and null-destination compare-style usage.
- **Important symbols/config:** Mixes align1/align16, immediates (`1D`, `0x80000000UD`), predicate writes to `f0.0`, scalar and vector forms, and `nomask` single-lane case.
- **Dependencies/integration role:** Front-end parser/encoder coverage for logic op semantics and condition-code side effects.
- **Risks/study notes:** Sensitive to signed vs unsigned operand interpretation and correct `nz` condition modifier encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/and.expected`
- **Purpose:** Golden binary encodings for `and.asm`.
- **Important symbols/config:** Captures opcode `and`, exec-size bits, dest null/register writes, and condition-modifier encodings.
- **Dependencies/integration role:** Regression oracle for ELK backend binary emission.
- **Risks/study notes:** Flag-register write semantics are easy to break silently if compare/logical encoding tables change.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/asr.asm`
- **Purpose:** Tests arithmetic right shift (`asr`) including immediate and register shift counts, plus `nz` flag update form.
- **Important symbols/config:** Covers negated sources, `31D` sign-propagation edge, align1 compr and align16 vector syntax.
- **Dependencies/integration role:** Verifies ALU shift encoding and sign-extension semantics in assembler output.
- **Risks/study notes:** Critical edge is arithmetic vs logical shift selection; shift-count source type (`UD`) matters.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/asr.expected`
- **Purpose:** Golden bytes for `asr` variants.
- **Important symbols/config:** Distinguishes opcode/control bits for `nz` vs plain `asr` and immediate/register count forms.
- **Dependencies/integration role:** Used by test harness to ensure exact binary compatibility.
- **Risks/study notes:** Small control-bit regressions can alter sign behavior without obvious source-level differences.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/break.asm`
- **Purpose:** Control-flow `break` encoding coverage for loop-stack manipulation.
- **Important symbols/config:** Tests predicate polarity, jump offsets, pop counts, and align1/align16 forms.
- **Dependencies/integration role:** Ensures structured-control instructions are encoded with correct branch metadata fields.
- **Risks/study notes:** Jump/pop fields are compact and easy to mispack; predicate channel (`f0.0` vs `.x`) must map correctly.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/break.expected`
- **Purpose:** Expected binary for `break` cases.
- **Important symbols/config:** Encodes JIP-like displacement and pop depth values per line.
- **Dependencies/integration role:** Control-flow encoder regression sentinel.
- **Risks/study notes:** Off-by-one or unit mismatch in displacement encoding causes runtime misbranching.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/cmp.asm`
- **Purpose:** Broad `cmp` matrix covering most condition modifiers and operand forms.
- **Important symbols/config:** Uses `.l/.le/.g/.ge/.z/.nz`, float/int/uint compares, immediates (including VF packed), predicates, abs/neg modifiers, null or register destinations, flag subregister `f0.1`, align1/16.
- **Dependencies/integration role:** Core verification for compare encoding, flag writes, predication controls, and type-specific compare behavior.
- **Risks/study notes:** Highest-risk file for subtle regressions: condition code mapping, type domain mismatches, predicate control bits, and source regioning.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/cmp.expected`
- **Purpose:** Golden machine encodings for the full `cmp` matrix.
- **Important symbols/config:** Dense coverage of condition-modifier field variants and predication/flag-control bits.
- **Dependencies/integration role:** Primary oracle for compare path in assembler/encoder.
- **Risks/study notes:** Any encoder table refactor can break many lines; keep strict 1:1 ordering with `cmp.asm`.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/cont.asm`
- **Purpose:** Tests loop `cont` (continue) encoding.
- **Important symbols/config:** Includes align1 and align16 with jump/pop operands.
- **Dependencies/integration role:** Part of structured-flow instruction validation set.
- **Risks/study notes:** Same displacement/pop packing concerns as `break`.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/cont.expected`
- **Purpose:** Golden bytes for `cont` instructions.
- **Important symbols/config:** Verifies correct opcode and metadata field values.
- **Dependencies/integration role:** Confirms binary stability for continue control flow.
- **Risks/study notes:** Incorrect alignment-mode bit can change decode path.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/do.asm`
- **Purpose:** Tests loop-begin `do` instruction encoding.
- **Important symbols/config:** Minimal forms for align1 and align16.
- **Dependencies/integration role:** Baseline for structured loop control in test suite.
- **Risks/study notes:** Even no-operand control ops still depend on correct thread-control/control-word defaults.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/do.expected`
- **Purpose:** Golden encodings for `do`.
- **Important symbols/config:** Opcode/control-only records with mode-specific bits.
- **Dependencies/integration role:** Ensures parser and encoder agree on default fields.
- **Risks/study notes:** Subtle defaults can shift if shared instruction builder changes.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp2.asm`
- **Purpose:** Validates 2-component dot-product (`dp2`) forms and channel writes.
- **Important symbols/config:** Tests masked destinations (`.x/.yz/.w`), swizzles, and dependency-control flags.
- **Dependencies/integration role:** Confirms vector math instruction formatting and swizzle/chan-mask encoding.
- **Risks/study notes:** Destination writemask and source swizzle packing are primary failure points.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp2.expected`
- **Purpose:** Golden bytes for `dp2` cases.
- **Important symbols/config:** Encodes opcode + writemask/swizzle and NoDD* control bits.
- **Dependencies/integration role:** Regression check for vector-math encode path.
- **Risks/study notes:** Mis-encoding channel controls may still pass superficial execution tests.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp3.asm`
- **Purpose:** Exercises 3-component dot-product (`dp3`) including sat and conditional variant.
- **Important symbols/config:** Covers `.le.f0.0`, `.sat`, mixed source bases (`g3`, `g3.4`, `g4.4`) and masked destinations.
- **Dependencies/integration role:** Tests interplay of vector math opcode, condition modifiers, and saturation.
- **Risks/study notes:** Combined sat+condition and subregister source addressing is easy to regress.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp3.expected`
- **Purpose:** Expected encodings for `dp3.asm`.
- **Important symbols/config:** Records opcode permutations for plain/conditional/sat forms.
- **Dependencies/integration role:** Golden verification for `dp3` encoding tables.
- **Risks/study notes:** Condition modifier field collisions with saturate bit are a common encoder bug class.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp4.asm`
- **Purpose:** Covers 4-component dot-product (`dp4`) variants with dependency flags and saturation.
- **Important symbols/config:** Uses full-vector operands, subregister-based sources, and `.sat` form.
- **Dependencies/integration role:** Verifies encode support for higher-arity vector dot op.
- **Risks/study notes:** Packed source-region controls differ from dp2/dp3 and can drift in shared logic.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dp4.expected`
- **Purpose:** Golden binary output for `dp4` variants.
- **Important symbols/config:** Confirms mode bits for NoDD* and sat are preserved.
- **Dependencies/integration role:** Regression oracle for dp4 assembly emission.
- **Risks/study notes:** Channel-mask and source-region mismatch bugs often appear as single-byte deltas here.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dph.asm`
- **Purpose:** Tests homogeneous dot-product (`dph`) including saturation.
- **Important symbols/config:** Uses `.xyzx` swizzle pattern and mixed source widths, with NoDD controls.
- **Dependencies/integration role:** Validates specialized vector opcode semantics distinct from dp4.
- **Risks/study notes:** `.xyzx` swizzle and implied homogeneous term handling can be encoded incorrectly.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/dph.expected`
- **Purpose:** Golden encodings for `dph`.
- **Important symbols/config:** Captures `dph` opcode variants and control modifiers.
- **Dependencies/integration role:** Ensures stable binary representation for homogeneous dot operations.
- **Risks/study notes:** Easy to confuse with `dp4` in opcode dispatch/refactors.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/else.asm`
- **Purpose:** Structured `else` control-flow encoding tests.
- **Important symbols/config:** Align1/align16 forms with `Jump` and `Pop`, both with `switch` option.
- **Dependencies/integration role:** Works with `if/endif` tests to validate branch stack control.
- **Risks/study notes:** `switch` control-bit handling must stay consistent across all IF-family opcodes.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/else.expected`
- **Purpose:** Golden bytes for `else`.
- **Important symbols/config:** Encodes switch-mode and jump/pop fields.
- **Dependencies/integration role:** Detects regressions in structured branch emission.
- **Risks/study notes:** Mode-bit misplacement can decode as wrong control instruction class.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/endif.asm`
- **Purpose:** Tests `endif` emission for align1/align16 switch forms.
- **Important symbols/config:** Pop-count encoding only; no explicit jump literal in source.
- **Dependencies/integration role:** Completes IF/ELSE/ENDIF structured control-flow coverage.
- **Risks/study notes:** Pop semantics are critical for control-stack integrity.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/endif.expected`
- **Purpose:** Golden encodings for `endif`.
- **Important symbols/config:** Verifies opcode and pop field under both alignment modes.
- **Dependencies/integration role:** Control-flow regression check in encoder tests.
- **Risks/study notes:** Default operand fields can shift if generic instruction init changes.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/frc.asm`
- **Purpose:** Tests fractional extraction (`frc`) including abs source and sat variant.
- **Important symbols/config:** Align16 and align1 compr forms with float sources.
- **Dependencies/integration role:** Validates unary float ALU opcode handling and source modifiers.
- **Risks/study notes:** Abs modifier and sat bit interactions need exact control-field packing.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/frc.expected`
- **Purpose:** Golden bytes for `frc` instructions.
- **Important symbols/config:** Distinguishes sat/non-sat and abs source encoding.
- **Dependencies/integration role:** Regression target for unary float instruction encode path.
- **Risks/study notes:** Unary op defaults are often shared; unrelated refactors can perturb them.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/if.asm`
- **Purpose:** Validates `if` encoding with positive predicate in align1/align16 switch modes.
- **Important symbols/config:** Predication forms `(+f0.0)` and `(+f0.0.x)` with explicit jump distances.
- **Dependencies/integration role:** Entry point of structured branch control test set.
- **Risks/study notes:** Predicate-channel selection and jump displacement units are common pitfalls.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/if.expected`
- **Purpose:** Golden encodings for `if`.
- **Important symbols/config:** Captures switch flag, predicate controls, and jump literal.
- **Dependencies/integration role:** Ensures source annotations produce exact binary control words.
- **Risks/study notes:** Similar opcodes across IF-family increase risk of accidental aliasing.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/iff.asm`
- **Purpose:** Tests `iff` forms with positive/negative predicates and mixed alignments.
- **Important symbols/config:** Includes `(-f0.0)`, `(+f0.0.x)`, `(+f0.0)` with jump values.
- **Dependencies/integration role:** Complements `if` to verify alternate flow-control opcode behavior.
- **Risks/study notes:** Predicate polarity bit correctness is critical and easy to invert.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/iff.expected`
- **Purpose:** Expected bytes for `iff`.
- **Important symbols/config:** Encodes polarity and subflag differences.
- **Dependencies/integration role:** Golden check for `iff` branch-control emission.
- **Risks/study notes:** Wrong predicate encoding may still assemble but branch incorrectly at runtime.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/jmpi.asm`
- **Purpose:** Minimal unconditional/conditional jump-immediate test (`jmpi`).
- **Important symbols/config:** Single `nomask` lane with `(+f0.0)` and immediate displacement.
- **Dependencies/integration role:** Validates raw jump op independent of structured IF stack.
- **Risks/study notes:** Absolute vs relative interpretation and unit scaling are key.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/jmpi.expected`
- **Purpose:** Golden encoding for `jmpi`.
- **Important symbols/config:** Single line isolates opcode and immediate field packing.
- **Dependencies/integration role:** Fast sentinel for jump encoding regressions.
- **Risks/study notes:** Tiny test; high signal but limited coverage of predicate variants.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/line.asm`
- **Purpose:** Tests `line` instruction forms with null destination.
- **Important symbols/config:** Two align1 forms (one `compr`) using subregister float sources.
- **Dependencies/integration role:** Covers less-common fixed-function style ALU opcode emission.
- **Risks/study notes:** Rarely touched opcodes can break unnoticed without these tests.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/line.expected`
- **Purpose:** Golden bytes for `line`.
- **Important symbols/config:** Confirms opcode and source addressing for subregister operands.
- **Dependencies/integration role:** Regression anchor for specialized `line` encoding.
- **Risks/study notes:** Sparse coverage; additional edge cases may still be untested.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mac.asm`
- **Purpose:** Tests multiply-accumulate (`mac`) instruction encoding.
- **Important symbols/config:** Mixes align1 compr and align1 non-compr, destination in GPR and message regs.
- **Dependencies/integration role:** Verifies legacy arithmetic op encoding distinct from `mul`.
- **Risks/study notes:** Subregister source (`g*.5`, `g*.1`) and accumulator-path semantics are sensitive.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mac.expected`
- **Purpose:** Golden machine code for `mac`.
- **Important symbols/config:** Encodes `mac` opcode with varied destination register classes.
- **Dependencies/integration role:** Ensures encoder handles `mac` operand formatting correctly.
- **Risks/study notes:** Small sample size; doesn’t cover all predicate/sat combinations.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mach.asm`
- **Purpose:** Single-case test for `mach` high-part multiply.
- **Important symbols/config:** `null` destination with align16 scalar component sources.
- **Dependencies/integration role:** Validates opcode routing for `mach` specifically.
- **Risks/study notes:** One-line test gives narrow confidence; useful as opcode sanity check only.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mach.expected`
- **Purpose:** Golden encoding for `mach`.
- **Important symbols/config:** Isolates one binary pattern for opcode/operand fields.
- **Dependencies/integration role:** Guards against accidental opcode table regressions.
- **Risks/study notes:** Limited behavioral coverage.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mov.asm`
- **Purpose:** Very broad `mov` coverage across types, predicates, saturate, abs/neg, immediates, swizzles, special regs (`acc0`, `f0`, `a0` indirect), and control flags.
- **Important symbols/config:** Includes vector immediates (`VF`), scalar immediates, null writes, `nomask`, `compr/sechalf`, regioning variants, flag register transfers, and indirect `g[a0]`.
- **Dependencies/integration role:** Core stress test for general data-move encoding pipeline and many shared operand-format paths.
- **Risks/study notes:** Highest regression surface after `send`/`cmp`; especially type reinterpretation, predicate controls, and indirect-address encoding.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mov.expected`
- **Purpose:** Large golden output corresponding to every `mov.asm` scenario.
- **Important symbols/config:** Captures numerous control-bit combinations and immediate encodings.
- **Dependencies/integration role:** Primary oracle for move/operand encoding correctness across register files and types.
- **Risks/study notes:** Line mapping must stay exact; any insertion/deletion in source requires full expected realignment.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mul.asm`
- **Purpose:** Tests multiply variants including sat, condition modifiers (`.g/.l/.nz`), vector immediates, integer/float modes, and `acc0` destination.
- **Important symbols/config:** Covers align1/align16, subregister addressing, broadcast/swizzle forms, and packed VF constants.
- **Dependencies/integration role:** Validates arithmetic binary op path with rich modifier combinations.
- **Risks/study notes:** Risk around domain crossing (int vs float multiply forms), condition-modifier bits, and special destination class handling.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/mul.expected`
- **Purpose:** Golden encodings for `mul` matrix.
- **Important symbols/config:** Distinguishes sat/condition/op-type combinations and immediate packing.
- **Dependencies/integration role:** Regression baseline for `mul` encode logic.
- **Risks/study notes:** Complex test means tiny encoder-table changes can fan out across many lines.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/not.asm`
- **Purpose:** Validates unary bitwise `not` in align1 and align16 forms.
- **Important symbols/config:** Includes negated source syntax and component write (`.x`).
- **Dependencies/integration role:** Ensures unary logical instruction selection and source modifier interpretation.
- **Risks/study notes:** Potential confusion between arithmetic negate and bitwise complement semantics in parser/backend.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/not.expected`
- **Purpose:** Golden bytes for `not`.
- **Important symbols/config:** Minimal set isolates opcode and mode differences.
- **Dependencies/integration role:** Quick regression signal for unary logical encoding.
- **Risks/study notes:** Sparse coverage; does not exercise predicates/saturation.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/or.asm`
- **Purpose:** Tests `or` with register/register and register/immediate forms, including predicated executions.
- **Important symbols/config:** Covers align1/align16, `compr`, and NoDDChk.
- **Dependencies/integration role:** Completes bitwise-logic family validation (`and/or/xor/not`).
- **Risks/study notes:** Predicate handling and immediate field encoding are primary drift points.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/or.expected`
- **Purpose:** Golden binary for `or` cases.
- **Important symbols/config:** Encodes predicate+logic combinations and operand modes.
- **Dependencies/integration role:** Logic-op encoder regression oracle.
- **Risks/study notes:** Easy to miss if only testing arithmetic opcodes elsewhere.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/rndd.asm`
- **Purpose:** Tests round-down (`rndd`) unary float op with abs source and sat variant.
- **Important symbols/config:** Align1 compr and align16 channel-targeted forms with NoDD controls.
- **Dependencies/integration role:** Verifies float rounding opcode emission and modifiers.
- **Risks/study notes:** Unary float opcodes often share code paths; sat/abs flags can be mishandled.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/rndd.expected`
- **Purpose:** Golden bytes for `rndd`.
- **Important symbols/config:** Confirms opcode, mode, and sat/abs bit combinations.
- **Dependencies/integration role:** Regression check for rounding instruction encoding.
- **Risks/study notes:** Small suite; combine with `frc` for broader unary-op confidence.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/sel.asm`
- **Purpose:** Rich `sel` (select) coverage with multiple predicate qualifiers (`any4h/all4h`, `.x/.y/.z`), sat, abs/neg, immediates, and type variants.
- **Important symbols/config:** Uses signed/unsigned/float operands, scalar/vector immediates, align1 compr and align16 channel writes.
- **Dependencies/integration role:** Validates conditional-move style encoding and predicate-control plumbing.
- **Risks/study notes:** Very sensitive to predicate control field encoding and source modifier ordering.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/sel.expected`
- **Purpose:** Golden machine encodings for `sel` permutations.
- **Important symbols/config:** Captures predicate mode bits, sat flag, and operand type/imm encodings.
- **Dependencies/integration role:** Main oracle for select/predicated ALU emission.
- **Risks/study notes:** Dense variant set means accidental line drift is easy when editing source tests.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/send.asm`
- **Purpose:** Comprehensive `send` message descriptor coverage for math, sampler, URB writes, RT writes, and memory reads.
- **Important symbols/config:** Exercises descriptor immediates (`MsgDesc`), `mlen/rlen`, `EOT`, SIMD8/SIMD16, surface/sampler IDs, scalar/vector math function IDs (inv, sqrt, rsq, pow, log, sin, cos, exp, intdiv), and align1/align16 forms.
- **Dependencies/integration role:** Critical integration test between instruction encoder and message-descriptor bitfield conventions for Gen4 dataport/sampler/math units.
- **Risks/study notes:** Highest integration risk file; descriptor bit packing, EOT control, and register payload sizing must remain exact.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/send.expected`
- **Purpose:** Large golden byte stream for all `send.asm` messages.
- **Important symbols/config:** Encodes opcode plus full descriptor immediates for many hardware message targets.
- **Dependencies/integration role:** Primary regression gate for Gen4 message send encoding correctness.
- **Risks/study notes:** Any descriptor schema change requires careful synchronized updates; failures can look like random hex deltas but indicate protocol-level breakage.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/shl.asm`
- **Purpose:** Tests shift-left (`shl`) with immediate and register count, align1/align16, and message-reg destination.
- **Important symbols/config:** Includes `4D` immediate and source from subregisters (`g2.4`, `g2`).
- **Dependencies/integration role:** Covers logical shift encoder behavior and operand typing.
- **Risks/study notes:** Count operand type/sign and align-mode selection can alter encoding fields.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/shl.expected`
- **Purpose:** Golden encodings for `shl`.
- **Important symbols/config:** Confirms opcode bits for align1/16 and destination class differences.
- **Dependencies/integration role:** Regression baseline for left-shift emission.
- **Risks/study notes:** Shared shift encode paths mean `asr/shr/shl` changes should be validated together.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/shr.asm`
- **Purpose:** Single-case logical right shift (`shr`) test.
- **Important symbols/config:** `nomask`, single-channel subregister write (`g12.4`) with immediate count.
- **Dependencies/integration role:** Minimal sanity check for `shr` opcode and subregister addressing.
- **Risks/study notes:** Narrow coverage but useful for detecting opcode misrouting.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/shr.expected`
- **Purpose:** Golden bytes for `shr` test case.
- **Important symbols/config:** Isolates encoding of single-lane `shr` immediate form.
- **Dependencies/integration role:** Simple regression sentinel for right-shift emission.
- **Risks/study notes:** Does not validate predicate or vectorized `shr` forms.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/while.asm`
- **Purpose:** Tests `while` loop-back encoding with positive and predicated-negative forms.
- **Important symbols/config:** Includes negative jumps (`-10`, `-16`, `-11`) and align1/align16 predicate variants.
- **Dependencies/integration role:** Completes loop-control instruction set validation (`do/break/cont/while`).
- **Risks/study notes:** Signed displacement encoding and predicate polarity/channel bits are key failure points.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/while.expected`
- **Purpose:** Golden binary for `while` cases.
- **Important symbols/config:** Shows two’s-complement negative jump fields and predicate control differences.
- **Dependencies/integration role:** Regression oracle for backward-branch encoding.
- **Risks/study notes:** Off-by-one in jump unit conversion can silently break loop structure.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/xor.asm`
- **Purpose:** Tests bitwise `xor` for align1 compr and align16 scalar-component forms.
- **Important symbols/config:** Uses register-register unsigned operands with subregister access.
- **Dependencies/integration role:** Completes logical opcode family coverage.
- **Risks/study notes:** Relatively small matrix; mainly validates opcode and operand format correctness.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen4/xor.expected`
- **Purpose:** Golden encodings for `xor`.
- **Important symbols/config:** Two lines directly map to the two source test cases.
- **Dependencies/integration role:** Final binary check for xor instruction path.
- **Risks/study notes:** Limited breadth; supplement with `and/or/not` for full logic-path confidence.

