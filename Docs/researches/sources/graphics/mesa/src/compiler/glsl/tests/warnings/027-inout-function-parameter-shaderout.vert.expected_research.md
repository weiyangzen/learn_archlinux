# Research: sources/graphics/mesa/src/compiler/glsl/tests/warnings/027-inout-function-parameter-shaderout.vert.expected

Source group: `group-020852-3cc7b54bfb31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/000-basic-test.vert`
- **Purpose:** Minimal baseline for uninitialized local variable use in assignment.
- **Important symbols/configuration:** `#version 130`; locals `foo`, `undefined`; `foo = undefined;`.
- **Dependencies:** GLSL parser + uninitialized-use warning analysis.
- **Integration role:** Sanity anchor for all later warning tests.
- **Risks:** If warning flow becomes path-insensitive or disabled, this should fail immediately.
- **Study notes:** Confirms read-before-write on plain scalar assignment is diagnosed.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/000-basic-test.vert.expected`
- **Purpose:** Golden diagnostic for file `000`.
- **Important symbols/configuration:** Exact location `0:8(8)` and message text.
- **Dependencies:** Test harness expects exact stderr matching.
- **Integration role:** Locks warning wording/location stability.
- **Risks:** Small parser location shifts can break expected output.
- **Study notes:** Mesa warning format is `line(column)` with source index prefix.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/001-use-undefined-then-define.vert`
- **Purpose:** Ensures first read before later initialization still warns.
- **Important symbols/configuration:** `undefinedThenDefined` read, then assigned `2.0`, then read again.
- **Dependencies:** Dataflow must distinguish first read from later safe reads.
- **Integration role:** Regression guard against “retroactive initialization” bugs.
- **Risks:** Overly coarse variable state could suppress first warning.
- **Study notes:** Temporal ordering in a single block is validated.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/001-use-undefined-then-define.vert.expected`
- **Purpose:** Golden output for first-use-only warning.
- **Important symbols/configuration:** Single warning at `0:8(8)`.
- **Dependencies:** Stable warning deduplication behavior.
- **Integration role:** Confirms no extra warning on post-init read.
- **Risks:** Analyzer changes may emit duplicate warnings.
- **Study notes:** Intended behavior is precise, not spammy.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/002-loop.vert`
- **Purpose:** Tests uninitialized use in `for` conditions/expressions.
- **Important symbols/configuration:** `undefined`, `undefined2`, `defined`; two loops using undefined terms.
- **Dependencies:** Warning pass over loop init/condition/increment expressions.
- **Integration role:** Verifies loop headers are fully analyzed.
- **Risks:** Control-flow handling bugs may miss condition operands.
- **Study notes:** Defined loop bound should stay warning-free.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/002-loop.vert.expected`
- **Purpose:** Expected warnings for loop header reads.
- **Important symbols/configuration:** Three warnings: one for first loop, two for second loop.
- **Dependencies:** Exact token-column tracking in compound expressions.
- **Integration role:** Guards operand-specific diagnostics.
- **Risks:** Column math regressions can fail tests.
- **Study notes:** Shows both operands in relational test are checked.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/003-less.vert`
- **Purpose:** `<` comparison with undefined lhs should warn.
- **Important symbols/configuration:** `if (undefined < 0)` vs `if (defined < 0)`.
- **Dependencies:** Binary comparison operand analysis.
- **Integration role:** One operator-specific branch of warning coverage.
- **Risks:** Operator-specific handling gaps.
- **Study notes:** Defined comparison is negative control.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/003-less.vert.expected`
- **Purpose:** Single warning expectation for `<`.
- **Important symbols/configuration:** `0:9(6)`.
- **Dependencies:** Consistent mapping from AST node to source span.
- **Integration role:** Baseline for relational-op warning behavior.
- **Risks:** Off-by-one columns.
- **Study notes:** Only undefined variable read is reported.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/004-greater.vert`
- **Purpose:** `>` comparison warning behavior.
- **Important symbols/configuration:** `undefined > 0` and safe `defined > 0`.
- **Dependencies:** Same as other relational op tests.
- **Integration role:** Operator matrix coverage.
- **Risks:** Divergent treatment across relational operators.
- **Study notes:** Mirrors `003` with operator swap.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/004-greater.vert.expected`
- **Purpose:** Golden warning for `>` case.
- **Important symbols/configuration:** One warning at condition variable.
- **Dependencies:** Diagnostic stability.
- **Integration role:** Confirms consistent behavior vs `<`.
- **Risks:** Formatting drift.
- **Study notes:** Expected symmetry across relational ops.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/005-lequal.vert`
- **Purpose:** `<=` path for uninitialized-use detection.
- **Important symbols/configuration:** Undefined/defined comparison pairs.
- **Dependencies:** Relational operator analysis.
- **Integration role:** Completes `<=` coverage.
- **Risks:** Edge-case opcode path not instrumented.
- **Study notes:** Pattern intentionally repetitive for operator completeness.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/005-lequal.vert.expected`
- **Purpose:** Expected single warning for `<=`.
- **Important symbols/configuration:** `0:9(6)`.
- **Dependencies:** Stable warning location.
- **Integration role:** Regression lock for this operator.
- **Risks:** Parser/tokenizer changes.
- **Study notes:** No warning on initialized operand.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/006-gequal.vert`
- **Purpose:** `>=` warning coverage.
- **Important symbols/configuration:** `undefined >= 0`; `defined >= 0`.
- **Dependencies:** Comparison expression traversal.
- **Integration role:** Finishes basic relational set.
- **Risks:** Operator-specific missed path.
- **Study notes:** Same structure helps isolate operator handling regressions.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/006-gequal.vert.expected`
- **Purpose:** Golden output for `>=`.
- **Important symbols/configuration:** One warning.
- **Dependencies:** Warning emission and location tracking.
- **Integration role:** Consistency check across all relational operators.
- **Risks:** False positives on defined branch.
- **Study notes:** Keeps expected output minimal.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/007-test-mod.vert`
- **Purpose:** `%` operand read checks for undefined values.
- **Important symbols/configuration:** Cases: `undefined % 2`, `undefined % defined`, `defined % undefined`.
- **Dependencies:** Binary arithmetic operand analysis.
- **Integration role:** Ensures both lhs/rhs of modulus are checked.
- **Risks:** One-sided checking would miss rhs undefined.
- **Study notes:** Includes a safe control (`defined % 2`).

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/007-test-mod.vert.expected`
- **Purpose:** Three warnings for each undefined `%` usage.
- **Important symbols/configuration:** Warning positions correspond to different operand sides.
- **Dependencies:** Column precision for operator operands.
- **Integration role:** Validates operand-level diagnostics.
- **Risks:** AST rewrite could shift locations.
- **Study notes:** Confirms separate reports for distinct expressions.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/008-mulassign.vert`
- **Purpose:** `*=` with undefined rhs should warn.
- **Important symbols/configuration:** `fooInt *= undefined;` then safe `*= defined`.
- **Dependencies:** Compound-assignment handling.
- **Integration role:** Coverage of arithmetic assignment family.
- **Risks:** Compound op lowering might hide rhs read.
- **Study notes:** Test focuses on rhs undefined, not lhs `fooInt`.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/008-mulassign.vert.expected`
- **Purpose:** One warning for undefined rhs in `*=`.
- **Important symbols/configuration:** `0:9(12)`.
- **Dependencies:** Diagnostic location through compound-assignment parse.
- **Integration role:** Locks behavior for `*=`.
- **Risks:** Duplicate diagnostics if both lowered/read phases warn.
- **Study notes:** Expected output intentionally singular.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/009-div-assign.vert`
- **Purpose:** `/=` undefined rhs warning check.
- **Important symbols/configuration:** Same structure as `008`.
- **Dependencies:** Compound division assignment analysis.
- **Integration role:** Operator-specific member of compound-op suite.
- **Risks:** Inconsistent treatment across compound ops.
- **Study notes:** Parallel design aids diff-based debugging.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/009-div-assign.vert.expected`
- **Purpose:** Golden warning for `/=`.
- **Important symbols/configuration:** Single warning at rhs token.
- **Dependencies:** Warning formatting stability.
- **Integration role:** Prevents regressions in division assignment path.
- **Risks:** Location drift.
- **Study notes:** Mirrors neighboring tests for comparability.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/010-add-assign.vert`
- **Purpose:** `+=` undefined rhs detection.
- **Important symbols/configuration:** `fooInt += undefined;`.
- **Dependencies:** Compound add assignment semantic checks.
- **Integration role:** Completes additive assignment warning coverage.
- **Risks:** Analyzer may special-case arithmetic inconsistently.
- **Study notes:** Same harness pattern as other assignment tests.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/010-add-assign.vert.expected`
- **Purpose:** Expected warning for `+=` case.
- **Important symbols/configuration:** `0:9(12)`.
- **Dependencies:** Deterministic diagnostic text.
- **Integration role:** Regression sentinel for additive compound op.
- **Risks:** Message wording changes break tests.
- **Study notes:** No additional warnings expected.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/011-sub-assign.vert`
- **Purpose:** `-=` undefined rhs detection.
- **Important symbols/configuration:** Undefined and defined rhs cases.
- **Dependencies:** Compound subtraction assignment analysis.
- **Integration role:** Operator matrix completeness.
- **Risks:** Missing handling in one op variant.
- **Study notes:** Uniform test structure isolates op-specific bugs.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/011-sub-assign.vert.expected`
- **Purpose:** Golden output for `-=`.
- **Important symbols/configuration:** One warning.
- **Dependencies:** Exact stderr comparison.
- **Integration role:** Ensures parity with `+=`, `*=`, `/=`.
- **Risks:** Column changes due to parser tweaks.
- **Study notes:** Keeps assignment-suite behavior aligned.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/012-modassign.vert`
- **Purpose:** `%=` undefined rhs warning.
- **Important symbols/configuration:** `myInt %= undefined;`.
- **Dependencies:** Compound modulus assignment implementation.
- **Integration role:** Bit/arithmetic compound op warning coverage.
- **Risks:** Lowering path may skip diagnostic.
- **Study notes:** Uses distinct variable name `myInt` only stylistically.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/012-modassign.vert.expected`
- **Purpose:** Expected warning for `%=` use.
- **Important symbols/configuration:** `0:9(11)`.
- **Dependencies:** Stable source column mapping.
- **Integration role:** Confirms `%=` participates in warning pass.
- **Risks:** Minor tokenization shifts.
- **Study notes:** Single-warning expectation.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/013-lsassign.vert`
- **Purpose:** Shift-assignment (`>>=` here) with undefined rhs.
- **Important symbols/configuration:** `fooInt >>= undefined;`.
- **Dependencies:** Bitwise compound assignment checks.
- **Integration role:** Verifies shift-assignment diagnostics.
- **Risks:** Confusion in file naming (`lsassign`) vs operator token.
- **Study notes:** Names are less important than actual operator in source.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/013-lsassign.vert.expected`
- **Purpose:** Golden warning for this shift-assignment test.
- **Important symbols/configuration:** `0:9(13)`.
- **Dependencies:** Exact location reporting.
- **Integration role:** Tracks rhs-read warning under `>>=`.
- **Risks:** Misinterpretation if relying on filename semantics.
- **Study notes:** Use source text as authority.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/014-rsassign.vert`
- **Purpose:** Opposite shift-assignment (`<<=` here) undefined rhs case.
- **Important symbols/configuration:** `fooInt <<= undefined;`.
- **Dependencies:** Shift compound-op semantic analysis.
- **Integration role:** Pairs with `013` for both shift directions.
- **Risks:** Filename/operator naming mismatch (`rsassign` vs `<<=`).
- **Study notes:** Another example where basename is historical.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/014-rsassign.vert.expected`
- **Purpose:** Expected warning for undefined shift amount/value.
- **Important symbols/configuration:** Single warning `0:9(13)`.
- **Dependencies:** Stable diagnostic column.
- **Integration role:** Completes shift-assignment warning coverage.
- **Risks:** Drift if lexer spacing handling changes.
- **Study notes:** Harmonized with other compound-op tests.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/015-andassign.vert`
- **Purpose:** `&=` undefined rhs detection.
- **Important symbols/configuration:** Bitwise-and compound assignment.
- **Dependencies:** Bitwise assignment handling.
- **Integration role:** Bitwise family coverage.
- **Risks:** Bitwise ops may have separate semantic path from arithmetic.
- **Study notes:** Safe second statement verifies selectivity.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/015-andassign.vert.expected`
- **Purpose:** Golden warning for `&=`.
- **Important symbols/configuration:** `0:9(12)`.
- **Dependencies:** Diagnostic determinism.
- **Integration role:** Guards bitwise compound warning behavior.
- **Risks:** Extra/missing warnings with internal lowering.
- **Study notes:** One warning only.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/016-orassign.vert`
- **Purpose:** `|=` undefined rhs warning.
- **Important symbols/configuration:** `fooInt |= undefined;`.
- **Dependencies:** Bitwise-or compound assignment semantic checks.
- **Integration role:** Completes `|=` path.
- **Risks:** Inconsistent bitwise-op warning implementation.
- **Study notes:** Pattern intentionally mirrors neighbors.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/016-orassign.vert.expected`
- **Purpose:** Expected diagnostic for `|=`.
- **Important symbols/configuration:** `0:9(12)`.
- **Dependencies:** Warning location formatting.
- **Integration role:** Regression lock for OR-assignment case.
- **Risks:** Message text changes.
- **Study notes:** Keeps suite behavior uniform.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/017-xorassign.vert`
- **Purpose:** `^=` undefined rhs detection.
- **Important symbols/configuration:** `fooInt ^= undefined;`.
- **Dependencies:** Bitwise-xor assignment semantics.
- **Integration role:** Final bitwise compound assignment in this set.
- **Risks:** Missing op-specific coverage without this case.
- **Study notes:** Completes compound assignment matrix.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/017-xorassign.vert.expected`
- **Purpose:** Golden warning for `^=`.
- **Important symbols/configuration:** One warning `0:9(12)`.
- **Dependencies:** Exact matching harness.
- **Integration role:** Ensures parity across `&=`, `|=`, `^=`.
- **Risks:** Offsets can drift with parser updates.
- **Study notes:** Diagnostic consistency is key.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/018-bitand.vert`
- **Purpose:** Bitwise binary operation operand checks (`|` despite filename `bitand`).
- **Important symbols/configuration:** Cases for undefined lhs/rhs in `(a | b) == 0`.
- **Dependencies:** Binary bitwise expression analysis.
- **Integration role:** Ensures both operands in bitwise expressions are inspected.
- **Risks:** Filename/operator mismatch can mislead maintainers.
- **Study notes:** Test content indicates OR-operator behavior, not AND.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/018-bitand.vert.expected`
- **Purpose:** Three warnings for three undefined operand uses.
- **Important symbols/configuration:** Positions cover lhs-only and rhs-only undefined cases.
- **Dependencies:** Operand-specific location emission.
- **Integration role:** Confirms no false warning on fully defined expression.
- **Risks:** Internal constant folding might alter reported location.
- **Study notes:** Useful for validating per-operand diagnostics.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/019-array.vert`
- **Purpose:** Array index and element read/write uninitialized-use coverage.
- **Important symbols/configuration:** Undefined indices `undefinedIndex`, `undefinedIndex2`; array reads/writes.
- **Dependencies:** Warning pass over index expressions and array element reads.
- **Integration role:** Extends scalar logic into array accesses.
- **Risks:** Index-expression analysis can be overlooked vs value expressions.
- **Study notes:** Both index vars and array reads are exercised in mixed contexts.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/019-array.vert.expected`
- **Purpose:** Golden diagnostics for undefined index usage in multiple places.
- **Important symbols/configuration:** Five warnings, including both indices in `undefinedIndex+undefinedIndex2`.
- **Dependencies:** Multi-operand expression traversal and location precision.
- **Integration role:** Strong regression net for array-related dataflow.
- **Risks:** Missed warnings if expression tree traversal short-circuits.
- **Study notes:** Includes warning on undefined index in write target too.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/020-array-length.vert`
- **Purpose:** Negative test: `array.length()` should not trigger uninitialized warnings.
- **Important symbols/configuration:** `float array[4]; fooLength = array.length();`.
- **Dependencies:** Special handling for built-in array length query.
- **Integration role:** Prevents false positives on metadata-like operations.
- **Risks:** Over-aggressive array-use warnings could break this.
- **Study notes:** Shows “array object existence” is not treated as read of element values.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/020-array-length.vert.expected`
- **Purpose:** Empty expected output (no warnings/errors).
- **Important symbols/configuration:** Blank file intentionally.
- **Dependencies:** Harness must accept empty diagnostics as pass.
- **Integration role:** Explicit false-positive guard.
- **Risks:** Any incidental warning emission fails test.
- **Study notes:** Useful sentinel for warning-noise regressions.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/021-lshift.vert`
- **Purpose:** `<<` binary operator undefined operand checks.
- **Important symbols/configuration:** `undefined << 2`, `undefined << defined`, `defined << undefined`.
- **Dependencies:** Shift-expression semantic analysis.
- **Integration role:** Covers both value and shift-count undefined reads.
- **Risks:** Analyzer may only inspect lhs or treat rhs as non-read.
- **Study notes:** Safe `defined << 2` serves as control.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/021-lshift.vert.expected`
- **Purpose:** Three warnings matching each undefined use.
- **Important symbols/configuration:** Locations correspond to each test expression.
- **Dependencies:** Reliable expression-source mapping.
- **Integration role:** Regression lock for left-shift warning behavior.
- **Risks:** Parser precedence or formatting changes can move columns.
- **Study notes:** Confirms rhs shift amount is read-sensitive.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/022-rshift.vert`
- **Purpose:** `>>` operator counterpart to `021`.
- **Important symbols/configuration:** Undefined appears in lhs and rhs positions.
- **Dependencies:** Right-shift semantic checks.
- **Integration role:** Symmetry coverage across both shift ops.
- **Risks:** Divergent implementation paths for `<<` vs `>>`.
- **Study notes:** Identical structure isolates opcode-specific defects.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/022-rshift.vert.expected`
- **Purpose:** Golden diagnostics for right-shift cases.
- **Important symbols/configuration:** Three warning lines.
- **Dependencies:** Exact warning formatting.
- **Integration role:** Confirms parity with left-shift behavior.
- **Risks:** Spurious extra warnings on defined branch.
- **Study notes:** Operator-equivalence expectation.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/023-switch.vert`
- **Purpose:** Uninitialized use in `switch` selector and in case bodies.
- **Important symbols/configuration:** `switch(undefined)` and `fooFloat = undefined;` in defaults.
- **Dependencies:** Control-flow and expression analysis inside switch constructs.
- **Integration role:** Ensures warning coverage spans selector + statements.
- **Risks:** Fallthrough/default flow handling can mask reads.
- **Study notes:** Includes both undefined and defined switch selectors.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/023-switch.vert.expected`
- **Purpose:** Expected warnings for selector and two default assignments.
- **Important symbols/configuration:** Three warnings total.
- **Dependencies:** Location emission for switch header and case block.
- **Integration role:** Strong switch-specific regression test.
- **Risks:** Case-label parsing changes affect coordinates.
- **Study notes:** Warning remains for default read even when selector defined.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/024-shaderout.vert`
- **Purpose:** Interaction of `out` globals with uninitialized detection.
- **Important symbols/configuration:** Global `out int fooOut;`, read before assignment, then assignment from undefined local.
- **Dependencies:** Symbol state tracking for shader outputs and locals.
- **Integration role:** Verifies globals participate in analysis similarly to locals.
- **Risks:** Ambiguity between “initialized once” vs true runtime-defined value.
- **Study notes:** Inline comment documents intentional analysis limit.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/024-shaderout.vert.expected`
- **Purpose:** Expected warnings on early `fooOut` read and on `undefined` assignment.
- **Important symbols/configuration:** Two warnings, no post-assignment warning on `fooOut`.
- **Dependencies:** State transition after assignment to `fooOut`.
- **Integration role:** Encodes current policy boundary.
- **Risks:** If analysis becomes stricter, expected output will need updates.
- **Study notes:** Test intentionally accepts simplified initialization model.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/025-function-parameters.vert`
- **Purpose:** Parameter mode semantics (`in`, `out`, `inout`) for call-site warnings.
- **Important symbols/configuration:** `foo(float normalVar, out float outVar, inout float inoutVar)`; call with uninitialized vars.
- **Dependencies:** Function parameter qualifier handling in analysis.
- **Integration role:** Checks that `in`/`inout` require initialized arguments; `out` does not.
- **Risks:** Misinterpreting `out` could cause false positives.
- **Study notes:** `noRaise` passed to `out` is expected warning-free.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/025-function-parameters.vert.expected`
- **Purpose:** Warnings only for first and third args.
- **Important symbols/configuration:** Warnings at call columns for `undefinedFloat` and `undefinedFloat2`.
- **Dependencies:** Argument-position-aware diagnostics.
- **Integration role:** Encodes qualifier-specific warning rules.
- **Risks:** Signature handling regressions.
- **Study notes:** Clear demonstration of qualifier-driven dataflow.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/026-out-function-parameter-shaderout.vert`
- **Purpose:** `out` parameter call when function is declared but unresolved.
- **Important symbols/configuration:** Prototype `fooFunction(out float outVar);` without definition.
- **Dependencies:** Front-end resolution + warning pass ordering.
- **Integration role:** Ensures unresolved-reference error behavior is tested.
- **Risks:** If resolver/warning order changes, diagnostics may differ.
- **Study notes:** No expected uninitialized warning is asserted here.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/026-out-function-parameter-shaderout.vert.expected`
- **Purpose:** Expected hard error only.
- **Important symbols/configuration:** `error: unresolved reference to function 'fooFunction'`.
- **Dependencies:** Link/resolve phase diagnostics.
- **Integration role:** Distinguishes compile errors from warning checks.
- **Risks:** Extra warnings could break this strict expectation.
- **Study notes:** Useful to observe diagnostic ordering baseline.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/027-inout-function-parameter-shaderout.vert`
- **Purpose:** `inout` call-site read requirement under unresolved function scenario.
- **Important symbols/configuration:** Prototype with `inout`; uninitialized `willBeDefined`.
- **Dependencies:** Qualifier-based warning before/alongside unresolved-reference error.
- **Integration role:** Confirms `inout` still triggers uninitialized warning.
- **Risks:** Error short-circuit could suppress useful warnings.
- **Study notes:** Demonstrates mixed warning+error output.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/027-inout-function-parameter-shaderout.vert.expected`
- **Purpose:** Expected one warning plus unresolved-function error.
- **Important symbols/configuration:** Warning at `0:11(14)` then error line.
- **Dependencies:** Deterministic multi-diagnostic emission order.
- **Integration role:** Captures pipeline behavior when analysis and resolution both fail.
- **Risks:** Reordering diagnostics can fail test.
- **Study notes:** Important for tooling that parses compiler output streams.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/028-conditional.vert`
- **Purpose:** Ternary operator (`?:`) uninitialized checks across condition/branches.
- **Important symbols/configuration:** Defined and undefined condition vars; undefined branch var `undefinedInt`.
- **Dependencies:** Conditional-expression traversal for all three operands.
- **Integration role:** Ensures no operand in ternary escapes warning analysis.
- **Risks:** Short-circuit assumptions may incorrectly suppress branch warnings.
- **Study notes:** Even with `defined=false`, test expects static operand checks.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/028-conditional.vert.expected`
- **Purpose:** Multiple warnings covering condition and branch operands.
- **Important symbols/configuration:** Six warnings across four ternary uses.
- **Dependencies:** Column-accurate diagnostics in nested expression syntax.
- **Integration role:** Strong stress test for ternary dataflow.
- **Risks:** Optimizer simplification before warnings could alter outputs.
- **Study notes:** Confirms analysis is conservative and syntax-driven here.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/029-fieldselection.vert`
- **Purpose:** Struct field access and partial initialization behavior.
- **Important symbols/configuration:** `struct s { float c; float x; };` read `fooStruct.c` before write; later read `fooStruct.x`.
- **Dependencies:** Struct variable initialization tracking granularity.
- **Integration role:** Documents current coarse object-level analysis.
- **Risks:** Field-sensitive improvements would change expected diagnostics.
- **Study notes:** Inline comment explicitly notes known limitation (`x` not warned).

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/029-fieldselection.vert.expected`
- **Purpose:** Single warning for initial `fooStruct.c` read.
- **Important symbols/configuration:** `0:13(13): warning: 'fooStruct' used uninitialized`.
- **Dependencies:** Whole-struct warning policy.
- **Integration role:** Encodes current non-field-sensitive behavior.
- **Risks:** More precise analysis may require updating expected output.
- **Study notes:** Warning mentions struct variable, not field token.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/030-array-as-function-parameter.vert`
- **Purpose:** Array element arguments with `in/out/inout` qualifiers plus unresolved function.
- **Important symbols/configuration:** Undefined index usage; `willBeDefined[]` as arg in all qualifier positions.
- **Dependencies:** Array indexing analysis + parameter qualifier logic + function resolution.
- **Integration role:** Combines multiple warning mechanisms in one stress case.
- **Risks:** Diagnostic interaction complexity; ordering sensitivity.
- **Study notes:** After `willBeDefined[0]=10.0`, indexed accesses still depend on index/element state.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/030-array-as-function-parameter.vert.expected`
- **Purpose:** Expected index warnings, one array-uninitialized warning, and unresolved-function error.
- **Important symbols/configuration:** Seven warning lines then `error: unresolved reference to function 'foo'`.
- **Dependencies:** Stable emission across semantic + resolve passes.
- **Integration role:** High-value regression case for combined diagnostics.
- **Risks:** Any pass reordering or enhanced analysis can alter line count.
- **Study notes:** Shows warning engine can still run despite unresolved callee.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/031-__-in-function-name.vert`
- **Purpose:** Identifier policy warning for reserved `__` usage.
- **Important symbols/configuration:** Functions `__foo`, `__bar`, `__blat`.
- **Dependencies:** Naming-rule checker (separate from uninitialized analysis).
- **Integration role:** Ensures warning subsystem also handles lexical policy checks.
- **Risks:** Rule changes in GLSL/profile policy would alter expected warnings.
- **Study notes:** No uninitialized focus here; still in warnings suite.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/031-__-in-function-name.vert.expected`
- **Purpose:** Three reserved-identifier warnings.
- **Important symbols/configuration:** Warning text `uses reserved '__' string`.
- **Dependencies:** Consistent identifier-warning wording.
- **Integration role:** Locks policy diagnostics for reserved naming.
- **Risks:** Message text normalization may break exact match.
- **Study notes:** One warning per offending function declaration.

---

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/032-__-in-function-name-pragma-disable.vert`
- **Purpose:** Tests `#pragma warning(off/on)` scoping for identifier warnings.
- **Important symbols/configuration:** `__bar` declared under warning-off region; `__foo`/`__blat` outside.
- **Dependencies:** Preprocessor pragma handling integrated with warning emission.
- **Integration role:** Validates warning suppression toggles apply lexically.
- **Risks:** Incorrect pragma scoping could under/over-suppress diagnostics.
- **Study notes:** Useful for user-facing warning control behavior.

### FILE: `sources/graphics/mesa/src/compiler/glsl/tests/warnings/032-__-in-function-name-pragma-disable.vert.expected`
- **Purpose:** Expected warnings only for `__foo` and `__blat`.
- **Important symbols/configuration:** No warning for `__bar` in disabled window.
- **Dependencies:** Correct pragma state transitions.
- **Integration role:** Regression guard for warning enable/disable mechanics.
- **Risks:** Preprocessor state bugs show up here quickly.
- **Study notes:** Confirms pragmas affect warning generation, not parsing itself.

