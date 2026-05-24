# Research: sources/graphics/mesa/src/intel/compiler/jay/test/test-lower-post-ra.cpp

Source group: `group-021516-bf51ee999770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/jay/test/jay_test.h`

**Purpose**
- Shared test harness for JAY IR unit tests: constructs minimal shader/function/builder state and provides structural-equality assertions for pass output validation.

**Important Symbols / Configuration**
- `jay_test_block(f)`: appends a new block to `f->blocks`.
- `jay_test_builder(memctx)`: builds a compute shader test fixture with fixed defaults:
  - `s->partition.base8 = 8`
  - `s->dispatch_width = 32`
  - synthetic `intel_device_info` with `verx10 = 200`, `ver = 20`
  - `f->ssa_alloc = 10` to reserve low SSA ids for handcrafted tests.
- Equality helpers:
  - `jay_inst_equal`, `jay_block_equal`, `jay_function_equal`, `jay_shader_equal`.
  - `jay_inst_equal` skips list linkage bytes and memcmp’s POD + deep compares `src`/extra payload via `jay_inst_info_size`.
- Test macros:
  - `ASSERT_SHADER_EQUAL(A,B)` prints IR dump on mismatch.
  - `INSTRUCTION_CASE_GEN(...)` / `INSTRUCTION_CASE(...)` define the common “build actual/build expected/run pass/compare” pattern.

**Dependencies**
- Internal JAY compiler headers: `jay_builder.h`, `jay_ir.h`, `jay_private.h`, `shader_enums.h`.
- Mesa-style alloc/list utilities (`rzalloc`, intrusive list macros), `jay_print`, `jay_validate`, pass runner macro `JAY_PASS`.

**Integration Role**
- Central utility layer consumed by all test translation units; enforces a uniform pass-testing idiom and deterministic fixture initialization.

**Risks / Caveats**
- `memcmp`-based instruction equality is layout-sensitive; padding/ABI changes in `jay_inst` can create fragile comparisons.
- Hardcoded device/version defaults may hide behavior that differs on other GPU generations or modes.
- Equality is structural/byte-level, not semantic canonicalization.

**Study Notes**
- Start here to understand test mechanics before reading individual pass tests.
- Trace `INSTRUCTION_CASE_GEN` first; it explains almost every test’s control flow.


## `sources/graphics/mesa/src/intel/compiler/jay/test/test-lower-post-ra.cpp`

**Purpose**
- Verifies `jay_lower_post_ra` behavior for post-register-allocation predicate lowering and copy handling.

**Important Symbols / Configuration**
- `CASE(instr, expected)`: wraps each case with `post_ra = true` on both actual/expected shaders.
- Predicate aliases:
  - `PRE` = `jay_add_predicate_else`
  - `POST` = `jay_add_predicate`
  - `CFLAG` = `jay_set_cond_flag` (declared alias, not used in shown tests).
- Fixture registers: GPR (`x,y,z`), UGPR (`u4`), FLAG (`f0,f1,f2`), plus `nul`.

**Tested Transform Patterns**
- `Tied`: removes explicit else-destination operand when tied destination permits direct predicate form.
- `InsertMove`: when else-destination conflicts, inserts predicated move + main op.
- `RewriteToSel`: predicated `MOV` can become `SEL`.
- `CopyUGPR`: GPR<-UGPR `MOV` type fixup (`JAY_TYPE_F32`), and negative case for UGPR<-GPR unchanged.

**Dependencies**
- `gtest`, JAY builder/IR/test harness.

**Integration Role**
- Guards correctness of late lowering where register constraints and predicate encoding are backend-critical.

**Risks / Caveats**
- Coverage appears focused on a narrow instruction subset (`ADD`, `MOV`, `SEL`); other opcodes/predicate edge cases may be untested.
- Depends on byte-structural equality from `jay_test.h`, so equivalent-but-different encodings may fail.

**Study Notes**
- Good file for learning expected IR rewrites from pre-RA style to post-RA legal forms.
- Compare each `CASE` pair as rewrite specification.


## `sources/graphics/mesa/src/intel/compiler/jay/test/test-optimizer.cpp`

**Purpose**
- Regression suite for optimizer pipeline (`propagate_forwards`, `propagate_backwards`, `dead_code`) and canonical peephole/propagation rewrites.

**Important Symbols / Configuration**
- `jay_optimize_and_dce(shader)`: exact pass sequence under test.
- `CASE` / `CASEB`:
  - `CASE`: explicit actual vs expected IR snippets.
  - `CASEB`: uses `after` boolean to express before/after in one block.
- Helpers:
  - `NEG(x)` (`jay_negate`)
  - `MOV(T, src0)` creates temp via `jay_MODIFIER`.
  - `UNIT` alias for `jay_UNIT_TEST_u32`.
- Fixture defs: output `out` (GPR) and three test-file sources (`wx`,`wy`,`wz`).

**Key Behaviors Covered**
- Copy propagation (`Copyprop`).
- Fusing negation into ALU sources (`FusedNeg`) and guarding invalid type/sign combinations (`NegativeFusedFneg`).
- `SEL` float operand rewrite, fused NOT handling for `BFN/AND/XOR/OR`.
- Saturate propagation (`FusedSat`).
- Flag/value propagation patterns (`InverseBallotPropagate`, `GtZero`, `MultipleCmp`).
- Predicate simplification (`IfNot`, `PredicateLogic`).
- Conditional-mod propagation constraints:
  - allowed/blocked by opcode and mod kind (`TypeNeutralConditionalMods`)
  - blocked on signedness/float mismatches.

**Dependencies**
- `util/lut.h` (`UTIL_LUT3` macros), JAY builder/IR/private APIs, gtest, shared test harness.

**Integration Role**
- Defines expected optimizer canonical forms and safety boundaries; acts as behavioral contract for multiple optimization passes together.

**Risks / Caveats**
- Some duplicate-looking tests (`Copyprop` repeated line) may be intentional but could also mask missing variant coverage.
- Multi-pass testing can hide which pass introduced regression unless bisected.
- No explicit perf/compile-time assertions; semantic shape only.

**Study Notes**
- Read by feature cluster (negation, conditionals, predicates) rather than top-to-bottom.
- `CASEB` patterns are compact but require careful “before (`after=false`) vs expected (`after=true`)” mental parsing.


## `sources/graphics/mesa/src/intel/compiler/jay/test/test-repair-ssa.cpp`

**Purpose**
- Validates SSA repair pass (`jay_repair_ssa`) across local overwrite, branches, loops, and trivial-phi elimination scenarios.

**Important Symbols / Configuration**
- `JAY_DEFINE_FUNCTION_PASS(pass, jay_repair_ssa)` creates callable test pass wrapper.
- `CASE(instr)` uses same block for pre/post with `repaired` boolean and `ssa_alloc = 1`; validation disabled in macro call.
- `jay_phi_2(...)`: helper constructing a 2-input phi (`PHI_DST` + per-predecessor `PHI_SRC_u32`) by cursor hopping.
- CFG-heavy tests manually create blocks/successors and control ops (`IF/ELSE/ENDIF`, `BREAK/WHILE`).

**Key Scenarios**
- `Local`: single-block redefinition repaired into distinct SSA value use.
- `IfElse`: merges divergent defs at join with phi insertion when needed.
- `Loop`: loop-header phi and backedge source repair.
- `TrivialPhisOptimized`: ensures unnecessary phis are not retained (or are optimized away behaviorally).

**Dependencies**
- JAY builder core/opcode headers, IR, shared test harness, gtest.

**Integration Role**
- Protects SSA correctness invariants expected by later optimization/lowering passes; especially critical for CFG transformations.

**Risks / Caveats**
- Manual cursor manipulation is error-prone; tests mirror that complexity and may be brittle if builder cursor semantics change.
- Disabling `jay_validate` in `CASE` means malformed intermediate constructions might not be caught at setup time.
- Coverage is targeted, not exhaustive for all CFG motifs (e.g., complex multi-backedge loops not shown).

**Study Notes**
- Use this file to learn JAY’s explicit phi construction protocol (`PHI_DST` then predecessor-local `PHI_SRC`).
- The ASCII CFG comments are accurate anchors for understanding each test’s intended dominance/merge pattern.

