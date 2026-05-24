# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/endif.expected

Source group: `group-021508-0f576acef151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/add.asm`
Purpose: Gen5 assembler input coverage for `add` across integer/float, SIMD8/16, `align1`/`align16`, saturate, predicate-setting (`.le/.ge`), regioning, swizzles, negation, and message-register (`m*`) destinations.  
Important symbols/config: execution size flags (`compr`, `compr4`, `sechalf`), write masks (`.xy/.xyz/.w`), dependency controls (`NoDDClr/NoDDChk`), and immediate encodings (`1F`, `0.5F`, vector immediates).  
Dependencies/integration: consumed by ELK Gen5 assembler tests; paired with `add.expected` golden machine words.  
Risks/study notes: very broad surface makes it sensitive to any encoding rule tweak (predication bits, region controls, saturate behavior).

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/add.expected`
Purpose: Golden binary encoding for every `add.asm` line (16-byte instruction words).  
Important symbols/config: opcode/class bits plus packed control/immediate fields for `add`, flags, and align modes.  
Dependencies/integration: test harness byte-compares assembler output against this file.  
Risks/study notes: brittle by design; regenerate/update whenever legal encoding changes are intentional.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/and.asm`
Purpose: Gen5 `and` instruction coverage with scalar/vector forms, flag updates (`.nz`), null destination, and flag-register source (`f0`).  
Important symbols/config: immediate masks (`1D`, `0x80000000UD`, `0x0000000fUD`), `nomask`, and mixed typing (`D/UD/UW`).  
Dependencies/integration: validates logical-op encoding and condition-code side effects against `and.expected`.  
Risks/study notes: signed/unsigned typing and flag-write semantics are typical regression points.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/and.expected`
Purpose: Golden encodings for `and` cases including predicate-result updates and null writes.  
Important symbols/config: condition-modifier bits (`nz`) and operand-type encoding bytes.  
Dependencies/integration: assembler conformance oracle for `and.asm`.  
Risks/study notes: low-level bit drift can break many lines at once; review by instruction form.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/asr.asm`
Purpose: Arithmetic shift-right (`asr`) coverage for immediate and register shift forms, SIMD8/16, and `.nz` flag setting.  
Important symbols/config: negated source (`-g1.6`), immediate `31D` sign-propagating edge case, align variants.  
Dependencies/integration: verifies arithmetic-shift encoding path versus `asr.expected`.  
Risks/study notes: sign-extension behavior and immediate-width handling are key correctness checks.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/asr.expected`
Purpose: Golden Gen5 machine encoding for `asr.asm`.  
Important symbols/config: opcode/control bits for `asr` and conditional flag update.  
Dependencies/integration: byte-level comparator target in test pipeline.  
Risks/study notes: compact file but covers critical signed-shift semantics.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/break.asm`
Purpose: Control-flow encoding tests for `break` with predicate forms and explicit `Jump`/`Pop` metadata.  
Important symbols/config: `(+f0.0)` and `(+f0.0.x)`, `align1` vs `align16`.  
Dependencies/integration: validates structured CF instruction encoding with `break.expected`.  
Risks/study notes: jump-distance field packing is fragile when ISA rules or parser logic changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/break.expected`
Purpose: Golden bytes for Gen5 `break` control-flow instructions.  
Important symbols/config: encoded jump offsets and pop count fields.  
Dependencies/integration: reference for assembler CF emission correctness.  
Risks/study notes: small offset mis-encoding causes immediate mismatch.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/cmp.asm`
Purpose: Extensive `cmp` coverage across condition codes (`z/nz/l/le/g/ge`), data types, abs/negate modifiers, predication, scalar-broadcast sources, SIMD8/16, and align modes.  
Important symbols/config: null/non-null destinations, flag subregister usage (`f0.0`, `f0.1`), swizzles/writemasks, many immediate constants (including denorm-like thresholds).  
Dependencies/integration: stress test for compare encoding + flag behavior; paired with `cmp.expected`.  
Risks/study notes: highest regression surface in this group; condition modifier and source modifier interactions are critical.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/cmp.expected`
Purpose: Large golden encoding set corresponding line-for-line to `cmp.asm`.  
Important symbols/config: condition-code bits, predicate-control bits, type/modifier encoding, immediate packing.  
Dependencies/integration: canonical oracle for compare instruction emission.  
Risks/study notes: difficult manual review; best diff by clustered instruction families.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/do.asm`
Purpose: Minimal loop-open (`do`) instruction coverage for SIMD8/16 and align variants.  
Important symbols/config: no explicit operands, control-token instruction encoding only.  
Dependencies/integration: validates CF opcode emission against `do.expected`.  
Risks/study notes: useful sentinel for control-token default field changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/do.expected`
Purpose: Golden machine words for `do` control instructions.  
Important symbols/config: execution-size and align encoding differences only.  
Dependencies/integration: CF regression checker.  
Risks/study notes: tiny file; high signal for unexpected default-bit drift.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dp3.asm`
Purpose: `dp3` vector dot-product coverage with channel destinations, saturation, conditional variant (`.le.f0.0`), and dependency-control flags.  
Important symbols/config: `.xyzz` swizzles, message vs GRF destinations, align16 forms.  
Dependencies/integration: validates 3-component dot-product lowering/encoding to `dp3.expected`.  
Risks/study notes: swizzle encoding and saturate/predicate coexistence can regress independently.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dp3.expected`
Purpose: Golden bytes for all `dp3` forms in `dp3.asm`.  
Important symbols/config: opcode with destination mask and source swizzle fields.  
Dependencies/integration: assembler emission oracle.  
Risks/study notes: vector-region bit mistakes are common failure mode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dp4.asm`
Purpose: `dp4` four-component dot-product tests with channel masks and saturation.  
Important symbols/config: mix of GRF/message destinations, `NoDDClr/NoDDChk`, align16 only.  
Dependencies/integration: checks `dp4` encoding against `dp4.expected`.  
Risks/study notes: validates W component participation and mask handling.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dp4.expected`
Purpose: Golden Gen5 encodings for `dp4.asm`.  
Important symbols/config: packed control and swizzle/mask fields.  
Dependencies/integration: byte-compare test target.  
Risks/study notes: concise but semantically dense vector opcode coverage.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dph.asm`
Purpose: `dph` (dot product with homogeneous component) tests including saturated variant and channelized destinations.  
Important symbols/config: `.xyzx` source swizzle is central to DPH semantics.  
Dependencies/integration: validates DPH-specific source-region encoding via `dph.expected`.  
Risks/study notes: easy to confuse with `dp4`; swizzle correctness is key.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/dph.expected`
Purpose: Golden encoding for `dph` instruction forms.  
Important symbols/config: opcode and `.xyzx` swizzle/mask bits.  
Dependencies/integration: expected-output side of DPH assembler tests.  
Risks/study notes: sensitive to any swizzle-encoding refactor.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/else.asm`
Purpose: Structured control-flow `else` encoding with jump/pop and `switch` control.  
Important symbols/config: explicit `Jump`, `Pop: 1`, align1/align16.  
Dependencies/integration: paired with `else.expected` for CF assembler verification.  
Risks/study notes: jump patching logic often affects these instructions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/else.expected`
Purpose: Golden bytes for `else` control instructions.  
Important symbols/config: encoded jump target delta + pop count.  
Dependencies/integration: control-flow encoding oracle.  
Risks/study notes: offset-field interpretation must match assembler conventions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/endif.asm`
Purpose: End-of-if control-token tests (`endif`) with pop count and align variants.  
Important symbols/config: `switch` flag, `Pop: 1`, no source operands.  
Dependencies/integration: validates close-branch encoding against `endif.expected`.  
Risks/study notes: default control bits can change silently without this guard.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/endif.expected`
Purpose: Golden encodings for `endif` forms.  
Important symbols/config: control opcode and pop metadata fields.  
Dependencies/integration: compared directly in assembler test harness.  
Risks/study notes: tiny but critical for structured CF integrity.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/frc.asm`
Purpose: Fractional (`frc`) instruction coverage including saturate and absolute-source modifier.  
Important symbols/config: align1 and align16 variants, channelized destination.  
Dependencies/integration: verifies unary float op encoding to `frc.expected`.  
Risks/study notes: source-modifier bit placement (abs) is a recurring risk.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/frc.expected`
Purpose: Golden machine words for `frc` test cases.  
Important symbols/config: unary opcode plus sat/abs flags.  
Dependencies/integration: assembler output validator.  
Risks/study notes: low volume, good canary for unary-op control field regressions.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/if.asm`
Purpose: Structured `if` instruction encoding under predicate control.  
Important symbols/config: `(+f0.0)` and `(+f0.0.x)`, `switch`, jump distances.  
Dependencies/integration: tests branch-open encoding versus `if.expected`.  
Risks/study notes: predicate-control subtype and jump field encoding must align with hardware spec.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/if.expected`
Purpose: Golden bytes for `if` control-flow forms.  
Important symbols/config: predicate and jump-offset bits.  
Dependencies/integration: assembler control-flow regression oracle.  
Risks/study notes: high sensitivity to parser defaults for align16 predicates.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/iff.asm`
Purpose: `iff` (if false / legacy flow-control form) encoding coverage under predicates.  
Important symbols/config: align16 and align1 variants with `switch` and jump fields.  
Dependencies/integration: matched with `iff.expected` for opcode/control encoding checks.  
Risks/study notes: less common opcode, so regressions may surface here first.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/iff.expected`
Purpose: Golden encodings for `iff` instructions.  
Important symbols/config: distinct opcode and jump control words from `if`.  
Dependencies/integration: byte-level expected output.  
Risks/study notes: easy confusion between `if`/`iff` opcode mapping.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/jmpi.asm`
Purpose: Direct jump-immediate (`jmpi`) encoding check in minimal scalar/nomask form.  
Important symbols/config: predicate, immediate offset `0x4`, execution size 1.  
Dependencies/integration: tested against `jmpi.expected`.  
Risks/study notes: immediate-relative addressing interpretation must stay consistent.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/jmpi.expected`
Purpose: Golden 16-byte encoding for one `jmpi` case.  
Important symbols/config: opcode and immediate jump field.  
Dependencies/integration: simple oracle for jump-immediate path.  
Risks/study notes: single-case file; expand if branch-model changes.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mach.asm`
Purpose: High-part multiply (`mach`) tests with signed/unsigned immediates and SIMD8/16.  
Important symbols/config: constants `0xaaaaaaab` / `1431655766`, `compr` forms.  
Dependencies/integration: validates integer multiply-high encoding with `mach.expected`.  
Risks/study notes: signedness and immediate representation are easy to mis-handle.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mach.expected`
Purpose: Golden bytes for `mach` instruction cases.  
Important symbols/config: opcode/class fields showing signed/unsigned variants.  
Dependencies/integration: expected output for assembler regression tests.  
Risks/study notes: immediate-literal endianness mistakes are detectable here.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mov.asm`
Purpose: Very broad `mov` coverage across types, predicates, saturate, abs/negate, flag register moves, constants (scalar/vector), masks/swizzles, and control flags.  
Important symbols/config: `nomask`, `sechalf`, `compr/compr4`, `NoDD*`, `mov.nz.f0.0`, `(+f0.0)` predicated overwrite patterns, and many message-register writes.  
Dependencies/integration: core assembler stress test; mapped to large `mov.expected`.  
Risks/study notes: largest single-op surface; type-conversion and predicate/flag interactions are prime regression zones.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mov.expected`
Purpose: Large golden binary map for every `mov.asm` variant.  
Important symbols/config: conversion mode bits, predicate controls, dependency-control bits, immediate packing (including vector immediates).  
Dependencies/integration: canonical oracle for move/conversion codegen emission.  
Risks/study notes: failures often cluster; debug by grouping lines by modifier/type family.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mul.asm`
Purpose: `mul` coverage for float/int, sat/non-sat, accumulator destinations (`acc0`), scalar/vector immediates, SIMD8/16, and align modes.  
Important symbols/config: integer multiply forms with `UD/D`, saturating variants, message destinations, swizzle-heavy align16 forms.  
Dependencies/integration: paired with `mul.expected` to validate arithmetic op encoding breadth.  
Risks/study notes: accumulator-path encoding and signedness are critical correctness points.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/mul.expected`
Purpose: Golden machine words corresponding to `mul.asm`.  
Important symbols/config: opcode control for sat/compr/acc0 plus mixed immediate formats.  
Dependencies/integration: assembler output comparator.  
Risks/study notes: dense mix of numeric modes makes this a high-value regression detector.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/not.asm`
Purpose: Unary bitwise `not` tests in SIMD8/16 with negated source syntax.  
Important symbols/config: `-g*` source modifier usage in logical inversion context.  
Dependencies/integration: checked against `not.expected`.  
Risks/study notes: modifier semantics for unary logical ops can be parser-sensitive.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/not.expected`
Purpose: Golden encoding for `not` forms.  
Important symbols/config: unary opcode and source modifier bits.  
Dependencies/integration: simple assembler conformance check.  
Risks/study notes: tiny but catches unary-op encoding regressions quickly.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/or.asm`
Purpose: Logical `or` coverage with GRF/message destinations, predicate-guarded execution, and immediate OR masks.  
Important symbols/config: `(+f0.0)` predicates, SIMD8/16, align1/align16 combinations.  
Dependencies/integration: validates OR encoding path with `or.expected`.  
Risks/study notes: predicate controls plus immediate typing can mis-encode.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/or.expected`
Purpose: Golden encodings for `or.asm` lines.  
Important symbols/config: predicate bit variants and immediate-literal packing.  
Dependencies/integration: byte-compare oracle in Gen5 tests.  
Risks/study notes: useful cross-check against `and` behavior symmetry.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/pln.asm`
Purpose: Plane interpolation (`pln`) tests for register and message destinations in SIMD8/16.  
Important symbols/config: scalar plane-coefficient source (`g*.4<0,1,0>F`) and `compr4` message forms.  
Dependencies/integration: verifies interpolation opcode emission using `pln.expected`.  
Risks/study notes: special operand-region requirements make this instruction easy to regress.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/pln.expected`
Purpose: Golden bytes for `pln` instruction cases.  
Important symbols/config: opcode and region fields for scalar+vector source pattern.  
Dependencies/integration: expected output for interpolation encoding tests.  
Risks/study notes: subtle region-control bit changes surface here.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/rndd.asm`
Purpose: Round-down (`rndd`) unary float operation coverage including abs modifier and saturate output.  
Important symbols/config: channel destinations, `NoDDClr/NoDDChk`, align1/align16 forms.  
Dependencies/integration: assembler validation against `rndd.expected`.  
Risks/study notes: modifier placement and sat flag interaction are key checks.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/rndd.expected`
Purpose: Golden machine words for `rndd` forms.  
Important symbols/config: unary rounding opcode with abs/sat control bits.  
Dependencies/integration: byte-level oracle.  
Risks/study notes: compact but covers both normal and modified unary flows.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/sel.asm`
Purpose: Extensive `sel` coverage under positive/negative predicates, flag channel controls (`x/z/any4h/all4h`), sat forms, signed/unsigned types, abs/negate sources, immediate and register alternatives.  
Important symbols/config: execution predicates `(+f0.0)`/`(-f0.0)` variants, `compr/compr4`, align1/align16, and mixed destination classes (`g*`, `m*`).  
Dependencies/integration: major conditional-dataflow encoding test tied to `sel.expected`.  
Risks/study notes: predicate-control encoding and source modifier precedence are main failure points.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/sel.expected`
Purpose: Golden binary set for all `sel` instruction permutations in `sel.asm`.  
Important symbols/config: execution predicate bits, condition inversion, sat and type-encoding fields.  
Dependencies/integration: oracle for conditional select lowering/assembly correctness.  
Risks/study notes: many predicate submodes; debug by grouping per predicate form.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/send.asm`
Purpose: Comprehensive `send` message-encoding matrix for Gen5: math, sampler, URB, RT write/read, OWord block ops, SIMD4x2/8/16, EOT, varying surfaces/samplers/mlen/rlen/function IDs.  
Important symbols/config: explicit descriptor immediates (`0x...`) and decoded comments (`MsgDesc`), SFID variations (`1`, `2`, `13`, `14`), predicate and align variants.  
Dependencies/integration: central integration test for message-descriptor packing and send instruction fields; matched by very large `send.expected`.  
Risks/study notes: highest integration risk file; descriptor bitfields are easy to break during refactors of message builders.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/send.expected`
Purpose: Golden machine encodings for the full `send.asm` matrix.  
Important symbols/config: packed send header, SFID, descriptor low/high bits, EOT and execution controls.  
Dependencies/integration: definitive byte oracle for Gen5 send path correctness across subsystems.  
Risks/study notes: hard to audit manually; use targeted diffs by message family (math/sampler/urb/rt) when failures occur.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/shl.asm`
Purpose: Shift-left (`shl`) tests with immediate and register counts, SIMD8/16, align1/align16, and message destination.  
Important symbols/config: immediate counts `1` and `4`, scalar broadcast sources, `compr` forms.  
Dependencies/integration: validated against `shl.expected`.  
Risks/study notes: count operand typing (`UD` immediates) and regioning are typical pitfalls.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/shl.expected`
Purpose: Golden bytes for `shl` instruction lines.  
Important symbols/config: shift opcode encoding and immediate count field layout.  
Dependencies/integration: assembler output comparator.  
Risks/study notes: good counterpart to `shr/asr` for shift-family consistency.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/shr.asm`
Purpose: Logical shift-right (`shr`) coverage in SIMD8/16 plus scalar `nomask` subregister operation.  
Important symbols/config: unsigned destination/source typing and subregister write (`g8.4`).  
Dependencies/integration: compared with `shr.expected` for encoding correctness.  
Risks/study notes: subregister addressing in scalar form is the main nuanced case.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/shr.expected`
Purpose: Golden encodings for `shr` tests.  
Important symbols/config: logical right-shift opcode and subregister control bits.  
Dependencies/integration: expected output oracle.  
Risks/study notes: catches regressions in scalar lane encoding and immediate handling.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/while.asm`
Purpose: Loop-close (`while`) control-flow encoding with negative jump offsets for SIMD8/16 and align16.  
Important symbols/config: explicit backward `Jump` values (`-282`, `-32`).  
Dependencies/integration: verifies loop-back offset encoding against `while.expected`.  
Risks/study notes: signed offset encoding and unit scaling are key correctness points.

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen5/while.expected`
Purpose: Golden machine words for `while` control-flow instructions.  
Important symbols/config: encoded negative branch offsets and execution control fields.  
Dependencies/integration: control-flow close-token oracle in Gen5 assembler tests.  
Risks/study notes: complements `do/if/else/endif/break` to cover structured CF end-to-end.

