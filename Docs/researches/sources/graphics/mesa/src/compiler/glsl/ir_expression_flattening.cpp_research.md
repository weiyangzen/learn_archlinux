# Research: sources/graphics/mesa/src/compiler/glsl/ir_expression_flattening.cpp

Source group: `group-020845-625eae8e54ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir.cpp`
- **Purpose:** Core implementation of GLSL HIR node behavior declared in `ir.h`: constructors, inferred typing, assignment/swizzle normalization, constant construction/access, dereference semantics, variable/function utilities, and misc helpers (`mode_string`, `gl_to_mesa_prim`, list visitation).
- **Important symbols/configuration:**  
  `ir_assignment::set_lhs`, `whole_variable_written`; `ir_expression` constructors (auto type derivation for many ops); `ir_constant` constructors/getters/copy helpers; `ir_dereference::is_lvalue`; `ir_texture::set_sampler`; `ir_swizzle::create`; `ir_variable` default data initialization; `ir_function_signature::qualifiers_match`.
- **Dependencies:** `ir.h`, `compiler/glsl_types.h`, parse-state helpers (`glsl_parser_extras.h`), util helpers (`half_float`, `bitscan`, `compiler.h`), generated op strings include.
- **Integration role:** Central runtime behavior for HIR nodes used by parsing, lowering, cloning, constant folding, validation, and backend-lowering passes.
- **Risks:**  
  Extensive `assert`-guarded invariants (type/layout/write-mask correctness) can become undefined behavior if violated in non-assert builds; several paths assume <=4-vector channel masks; global `ir_variable::temporaries_allocate_names` is explicitly non-thread-safe.
- **Study notes:**  
  Assignment LHS swizzle rewrite is key: it rewrites write masks and RHS swizzles to canonicalize writes; constant constructors implement GLSL constructor semantics including scalar splat/diagonal fill and robustness-oriented OOB handling.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir.h`
- **Purpose:** Primary HIR interface/types: node taxonomy, class hierarchy, visitors/cloning, variable/function metadata, texture/swizzle/deref/constant APIs, and utility declarations.
- **Important symbols/configuration:**  
  `ir_node_type`, `ir_instruction` RTTI-like downcasts, `ir_variable_mode`, `ir_variable_data` bitfield qualifiers/layout/memory flags, `ir_intrinsic_id`, `ir_expression_operation` integration, `ir_texture_opcode`, `ir_swizzle_mask`.
- **Dependencies:** Mesa util headers (`ralloc`, format, glheader), GLSL type system (`glsl_types.h`), IR list/visitor infrastructure.
- **Integration role:** Contract layer shared by all GLSL compiler passes; defines invariants and data layout that `.cpp` passes rely on.
- **Risks:**  
  Very dense packed flags and dual-purpose fields (`location`, `binding`, etc.) are easy to misuse; many semantics depend on mode+type+qualifier combinations.
- **Study notes:**  
  `ir_variable` is a critical state carrier across compile/link; understand `interface_type`, state slots, and qualifier flags before touching linker or optimization passes.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_basic_block.cpp`
- **Purpose:** Walk IR instruction streams and emit basic-block boundaries through a callback.
- **Important symbols/configuration:**  
  `call_for_basic_blocks(ir_exec_list*, callback, data)`; leaders terminate on `if`, `loop`, jumps, and calls; recursively processes branch/loop/function-signature bodies.
- **Dependencies:** `ir.h`, `ir_basic_block.h`.
- **Integration role:** Lightweight CFG-ish analysis primitive used by later analyses/optimizations that need block granularity without full unstructured CFG.
- **Risks:**  
  Explicitly does not include condition expressions/call parameter lowering artifacts as block contents; function declarations are treated specially and may miss maximal block fusion opportunities.
- **Study notes:**  
  Good starting point for dataflow passes over structured IR; callback gets `[first,last]` instruction pair per block.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_basic_block.h`
- **Purpose:** Declaration for basic-block traversal API.
- **Important symbols/configuration:** `call_for_basic_blocks(...)`.
- **Dependencies:** Relies on IR types from `ir.h` included by users.
- **Integration role:** Thin public header for passes needing block callbacks.
- **Risks:** Callback API is low-level; caller must handle nested control-flow recursion implications.
- **Study notes:** Keep callback side effects clear; it will be invoked for nested bodies too.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_builder.cpp`
- **Purpose:** Convenience constructors/helpers (`ir_builder` namespace) for generating IR nodes programmatically.
- **Important symbols/configuration:**  
  `ir_factory::emit/make_temp/constant`; helpers for `assign`, `ret`, `swizzle`, arithmetic/logical/conversion expr builders, `if_tree`, vector helpers (`swizzle_x/y/z/w`).
- **Dependencies:** `ir_builder.h`, `program/prog_instruction.h` (swizzle macros).
- **Integration role:** Used by lowering/optimization passes to build correct IR succinctly with consistent allocation (`node_linalloc`).
- **Risks:**  
  Helpers assume compatible operand types and rely on `ir_expression` constructors/assertions; misuse can introduce invalid IR that fails later asserts.
- **Study notes:** `operand` / `deref` wrappers in header are key ergonomics; they auto-wrap `ir_variable*` into dereferences.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_builder.h`
- **Purpose:** Public API for builder helpers and lightweight wrapper types.
- **Important symbols/configuration:**  
  `operand`, `deref`, `ir_factory`, extensive free-function builder declarations for ops/swizzles/control flow.
- **Dependencies:** `ir.h`.
- **Integration role:** Header surface for transformation passes that synthesize HIR.
- **Risks:** Implicit conversions (`operand(ir_variable*)`) are convenient but can hide accidental temporary deref creation.
- **Study notes:** Prefer this API over manual node wiring for pass readability and fewer boilerplate mistakes.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_clone.cpp`
- **Purpose:** Deep-clone implementations for all major IR nodes and full-list cloning with reference fixup.
- **Important symbols/configuration:**  
  `clone()` methods per node type; variable remapping via hash table; `fixup_ir_call_visitor`; `clone_ir_list`.
- **Dependencies:** `ir.h`, `glsl_types.h`, `util/hash_table.h`, compiler utils.
- **Integration role:** Enables safe duplication for inlining, specialization, and transformations requiring structural copies.
- **Risks:**  
  Forward references in calls require post-pass fixup; missing hash remap usage can leave old variable/signature pointers and corrupt transformed trees.
- **Study notes:** `clone_ir_list`’s two-phase strategy (clone then call-target fixup) is essential design detail.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_constant_expression.cpp`
- **Purpose:** Constant-expression evaluation and folding engine for IR, including built-in function bodies and many arithmetic/packing bit ops.
- **Important symbols/configuration:**  
  `ir_expression::constant_expression_value`; helpers for pack/unpack, bitcasts, bitfield ops, saturating add/sub, matrix/vector indexing; `constant_referenced`; `ir_function_signature::constant_expression_value` and interpreter loop.
- **Dependencies:** math/rounding/half-float/util math/hash table; generated `ir_expression_operation_constant.h`.
- **Integration role:** Early compile-time evaluation for array sizes, const initializers, and foldable expressions; also used in builtin constant evaluation.
- **Risks:**  
  Returns `NULL` for unsupported/non-constant paths (callers must handle); behavior for undefined spec cases often clamps/zeros; conversion widening/narrowing (f16/i16/u16) can hide precision edges.
- **Study notes:** Built-in CE evaluation executes IR body with a variable-context table; user-defined functions are intentionally rejected for constant expressions.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_expression_flattening.cpp`
- **Purpose:** Pass that replaces selected rvalue subexpressions with temporaries and preceding assignments.
- **Important symbols/configuration:**  
  `do_expression_flattening(...)`; visitor `handle_rvalue`; predicate-controlled flatten trigger.
- **Dependencies:** `ir.h`, `ir_rvalue_visitor.h`, `ir_expression_flattening.h`.
- **Integration role:** Normalization step for passes like inlining or matrix lowering where side-effecting/complex leaves must be materialized.
- **Risks:**  
  Introduces temporaries and extra assignments, potentially affecting optimization opportunities/order-sensitive analyses if overused.
- **Study notes:** Works structurally via visitor insertion before `base_ir`; predicate quality determines pass usefulness.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_expression_flattening.h`
- **Purpose:** Public declaration for expression flattening pass.
- **Important symbols/configuration:** `do_expression_flattening(ir_exec_list*, predicate)`.
- **Dependencies:** Uses IR types from including translation unit.
- **Integration role:** Hook used by other passes to request flattening with custom criteria.
- **Risks:** Predicate must avoid flattening everything blindly.
- **Study notes:** Useful as targeted pre-pass before transformations needing simple leaves.

## FILE: `sources/graphics/mesa/src/compiler/glsl/ir_expression_operation.py`
- **Purpose:** Code generator for IR expression operation enum/string tables and constant-folding switch code.
- **Important symbols/configuration:**  
  `operation` model, type/signature descriptors, Mako templates (`enum`, `strings`, `constant` modes), large `ir_expression_operation` operation registry.
- **Dependencies:** Python `mako`, `itertools`, `sys`.
- **Integration role:** Single source of truth for op metadata; emits C/C++ fragments included by compiler sources (`ir_expression_operation*.h`).
- **Risks:**  
  Generator logic and C++ consumers must stay synchronized; template mistakes can silently produce wrong folding code across many ops.
- **Study notes:** Contains nuanced flags (`vector-scalar`, `horizontal`, `mixed`) that determine emitted folding strategy; read this first when adding/changing ops.

