# Research: sources/graphics/mesa/src/compiler/glsl/ir_function_detect_recursion.cpp

Source group: `group-020846-a2105df8d651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/glsl/ir_function.cpp`
- **Purpose:** Implements GLSL function overload resolution: exact/inexact parameter matching, implicit conversion checks, and ambiguity handling.
- **Important symbols/configuration:** `parameter_lists_match`, `get_parameter_match_type`, `is_best_inexact_overload`, `choose_best_inexact_overload`, `ir_function::matching_signature`, `ir_function::exact_matching_signature`; feature gates `has_implicit_conversions`, `has_implicit_int_to_uint_conversion`, `allow_builtins`, and subroutine exact-match rule.
- **Dependencies:** IR node types (`ir_variable`, `ir_rvalue`, `ir_function_signature`), type helpers (`glsl_type_is_*`), conversion policy `_mesa_glsl_can_implicitly_convert` from linker utilities, parse state for builtin availability.
- **Integration role:** Central dispatch point for call-site signature selection in parser/link phases; feeds later validation and codegen with resolved callee signatures.
- **Risks/study notes:** Manual `realloc` list handling for inexact matches; ambiguity reporting is intentionally weak (`NULL` fallback comment); correctness depends on subtle directionality (`out` conversion reversed vs `in`); inout requires strict type identity.

### `sources/graphics/mesa/src/compiler/glsl/ir_function_detect_recursion.cpp`
- **Purpose:** Detects static recursion by building a call graph and iteratively removing nodes without callers/callees.
- **Important symbols/configuration:** `has_recursion_visitor`, `function` graph node, `call_node`, `remove_unlinked_functions`, `detect_recursion_unlinked`, error emission via `_mesa_glsl_error`.
- **Dependencies:** Hierarchical visitor traversal, hash table utilities, function prototype formatting (`prototype_string`), parser error state.
- **Integration role:** Compile-time semantic check pass to reject/flag recursive call cycles in GLSL IR.
- **Risks/study notes:** File documents known false-positive behavior for connector nodes between distinct cycles (not SCC-precise); algorithm is prune-based, not Tarjan/Kosaraju; global-scope calls are intentionally ignored.

### `sources/graphics/mesa/src/compiler/glsl/ir_hierarchical_visitor.cpp`
- **Purpose:** Provides default no-op hierarchical visitor behavior and callback plumbing.
- **Important symbols/configuration:** `ir_hierarchical_visitor` constructor init, `visit` for leaves, `visit_enter/visit_leave` for internal nodes, `run`, `call_enter_leave_callbacks`, `visit_tree`.
- **Dependencies:** IR class hierarchy and accept methods; callback function pointers and payloads.
- **Integration role:** Shared traversal base used by many analysis/lowering passes.
- **Risks/study notes:** Leaf nodes call enter+leave callbacks together, unlike internal nodes; derived visitors must respect callback warnings in header to avoid duplicate signaling.

### `sources/graphics/mesa/src/compiler/glsl/ir_hierarchical_visitor.h`
- **Purpose:** Declares hierarchical visitor API, traversal status enum, and traversal helpers.
- **Important symbols/configuration:** `ir_visitor_status` (`visit_continue`, `visit_continue_with_parent`, `visit_stop`), full virtual surface for IR node kinds, `base_ir`, `in_assignee`, callback hooks, `visit_list_elements`.
- **Dependencies:** IR forward declarations and list types.
- **Integration role:** Contract that accept implementations follow; enables structured pre/post traversal and flow control.
- **Risks/study notes:** `base_ir` only valid when traversal is driven by `visit_list_elements`; `ir_dereference_variable` intentionally treated as leaf to preserve declaration/reference semantics.

### `sources/graphics/mesa/src/compiler/glsl/ir_hv_accept.cpp`
- **Purpose:** Implements hierarchical `accept` traversal logic for each IR node type.
- **Important symbols/configuration:** `visit_list_elements` with `statement_list` switch, per-node propagation of `visit_continue_with_parent`, `in_assignee` toggling around LHS/return_deref, texture-op-specific child visiting.
- **Dependencies:** `ir_hierarchical_visitor`, IR node layouts (`operands`, lists, texture `lod_info` unions).
- **Integration role:** Canonical traversal semantics that all hierarchical passes rely on.
- **Risks/study notes:** Mutation warning: inserted nodes after current may be skipped; correctness of flags (`in_assignee`, `base_ir`) is critical for transforms that need lvalue context or insertion points.

### `sources/graphics/mesa/src/compiler/glsl/ir_list.h`
- **Purpose:** Core intrusive doubly-linked list implementation (`ir_exec_node`, `ir_exec_list`) plus iteration macros.
- **Important symbols/configuration:** sentinel-based invariants, node ops (`remove`, `insert_*`, `replace_with`), list ops (`push_*`, `pop_head`, `append`, `move_nodes_to`), safe/unsafe iteration macros.
- **Dependencies:** `ralloc` macros, C/C++ dual inline wrappers.
- **Integration role:** Fundamental container for IR instruction streams, function params, bodies, pass worklists.
- **Risks/study notes:** Embedded sentinel pointers forbid `realloc` of owning structs; misuse of non-safe iterators during mutation can corrupt traversal; `validate` helper is useful during debugging of pass rewrites.

### `sources/graphics/mesa/src/compiler/glsl/ir_optimization.h`
- **Purpose:** Declares optimization/lowering pass entry points.
- **Important symbols/configuration:** pass APIs like `do_common_optimization`, `do_lower_jumps`, `lower_instructions`, `lower_builtins`, `lower_precision`, and capability knobs (`linked`, stage, `pipe_screen`, feature booleans).
- **Dependencies:** IR list, shader/stage structs, screen capabilities.
- **Integration role:** Shared pass interface between compiler front-end and driver/link stages.
- **Risks/study notes:** Header-only contract; behavior coupling is in implementations, so pass ordering and required preconditions must be inferred from callers.

### `sources/graphics/mesa/src/compiler/glsl/ir_print_visitor.cpp`
- **Purpose:** Pretty-printer/debug dumper for GLSL IR and user-defined structures.
- **Important symbols/configuration:** `_mesa_print_ir`, `ir_instruction::fprint`, `ir_print_visitor` methods per node, `unique_name` collision handling, detailed variable qualifier emission.
- **Dependencies:** type utilities, symbol table, hash table, half-float conversion, parser state for user structures.
- **Integration role:** Diagnostic tooling for debugging parser/lowering/optimization correctness.
- **Risks/study notes:** Output consistency depends on unique naming map scope; includes many IR details (modes, qualifiers, stream, format) useful for pass verification; one loop print path writes to `stderr` (`continue` separator), which is easy to miss in tooling.

### `sources/graphics/mesa/src/compiler/glsl/ir_print_visitor.h`
- **Purpose:** Declares print visitor class and node-specific print virtuals.
- **Important symbols/configuration:** `ir_print_visitor` constructor/destructor, per-node `visit`, private `unique_name`, symbol/hash bookkeeping fields.
- **Dependencies:** `ir_visitor` base, symbol table type, IR declarations.
- **Integration role:** Public interface for IR textual dumps used across compiler debugging paths.
- **Risks/study notes:** Visitor is stateful (`symbols`, `printable_names`, indentation); reuse across unrelated trees without reset would mix naming scopes.

### `sources/graphics/mesa/src/compiler/glsl/ir_rvalue_visitor.cpp`
- **Purpose:** Implements reusable traversal that targets mutable `ir_rvalue*` slots across many node kinds.
- **Important symbols/configuration:** `ir_rvalue_base_visitor::rvalue_visit(...)` overloads, call-parameter replacement logic in `ir_call`, leave-phase and enter-phase variants (`ir_rvalue_visitor`, `ir_rvalue_enter_visitor`).
- **Dependencies:** hierarchical visitor base, IR node field layout.
- **Integration role:** Utility foundation for passes that rewrite expression trees in place.
- **Risks/study notes:** Correctly preserves `in_assignee` around array indices; call-argument replacement uses safe iterator and explicit `replace_with` when pointer identity changes.

### `sources/graphics/mesa/src/compiler/glsl/ir_rvalue_visitor.h`
- **Purpose:** Declares abstract rvalue-rewrite visitor interface.
- **Important symbols/configuration:** pure virtual `handle_rvalue(ir_rvalue **)`, node coverage methods, separate enter/leave traversal strategies.
- **Dependencies:** hierarchical visitor and IR forward types.
- **Integration role:** Simple extension point for expression normalization/lowering passes.
- **Risks/study notes:** Implementers must handle null rvalues where legal; choose enter vs leave variant based on whether child rewrites must happen before parent processing.

### `sources/graphics/mesa/src/compiler/glsl/ir_validate.cpp`
- **Purpose:** Asserts structural and type invariants of IR trees, optionally gated by debug settings.
- **Important symbols/configuration:** `ir_validate` visitor, uniqueness set check (`validate_ir`), node-specific checks (`visit_enter`/`visit_leave` for derefs, calls, assignments, expressions), `validate_ir_tree` and `GLSL_VALIDATE`.
- **Dependencies:** hierarchical traversal, type system predicates, set/hash utilities, linker utility helpers.
- **Integration role:** Debug-time safety net to catch malformed IR after transformations.
- **Risks/study notes:** Heavy use of `assert/abort`; many checks encode precise operator typing contracts, making this file a de facto executable spec for IR expression legality.

### `sources/graphics/mesa/src/compiler/glsl/ir_variable_refcount.cpp`
- **Purpose:** Tracks per-variable declaration/reference/assignment counts and collects candidate assignment nodes for dead-code-style cleanup.
- **Important symbols/configuration:** `ir_variable_refcount_visitor`, `ir_variable_refcount_entry`, hash table `ht`, `global` scope flag, special handling of function signatures to skip parameter declarations.
- **Dependencies:** hierarchical visitor infrastructure, linear allocator, hash table.
- **Integration role:** Analysis pass feeding dead code elimination and variable-use heuristics.
- **Risks/study notes:** Assumes references counted before assignment post-visit checks (`referenced_count >= assigned_count` assert); intentionally partial assignment list (stops being useful when variable clearly used).

### `sources/graphics/mesa/src/compiler/glsl/ir_variable_refcount.h`
- **Purpose:** Declares variable refcount data structures and visitor interface.
- **Important symbols/configuration:** `assignment_entry`, `ir_variable_refcount_entry` fields (`assign_list`, counts, declaration/global flags), `ir_variable_refcount_visitor` API and storage.
- **Dependencies:** IR types, hierarchical visitor, hash table and linear allocation types.
- **Integration role:** Public contract for refcount analysis consumers.
- **Risks/study notes:** `assign_list` is documented as potentially incomplete by design; consumers must not interpret it as exhaustive def-use chain.

### `sources/graphics/mesa/src/compiler/glsl/ir_visitor.h`
- **Purpose:** Declares classic (non-hierarchical) visitor base and control-flow-specialized subclass.
- **Important symbols/configuration:** pure virtual `visit` methods for concrete IR nodes, default error on `ir_rvalue`, `ir_control_flow_visitor` selective no-op overrides.
- **Dependencies:** C++ IR class hierarchy.
- **Integration role:** Base interface for visitors that rely on node-managed traversal rather than hierarchical enter/leave.
- **Risks/study notes:** Missing override for a node type causes pure-virtual issues or unintended defaults; note about function calls/discards affecting return analysis is important for CFG reasoning.

### `sources/graphics/mesa/src/compiler/glsl/linker_util.cpp`
- **Purpose:** Shared linker helper implementations: error/warning logging, resource naming/parsing, uniform/resource bookkeeping, limits checks, subroutine compatibility, implicit conversion policy.
- **Important symbols/configuration:** `linker_error/warning`, `link_shaders_init`, `link_util_parse_program_resource_name`, `link_util_add_program_resource`, `link_util_check_uniform_resources`, `_mesa_glsl_can_implicitly_convert`, `resource_name_updated`.
- **Dependencies:** GL program/context structs, constants limits, set/list utilities, shader stage metadata.
- **Integration role:** Utility layer used by both GLSL IR linker and NIR-adjacent flows; also provides conversion semantics consumed by overload resolution.
- **Risks/study notes:** Many checks are spec-limit sensitive and may downgrade to warnings under `GLSLSkipStrictMaxUniformLimitCheck`; resource name parsing intentionally only handles final bracketed index.

### `sources/graphics/mesa/src/compiler/glsl/linker_util.h`
- **Purpose:** Declares linker utility APIs, small inline helpers, and shared structs for resource/uniform bookkeeping.
- **Important symbols/configuration:** `is_gl_identifier`, `glsl_get_gl_type`, `empty_uniform_block`, `array_deref_range`, declarations for all link utility functions including conversion policy function.
- **Dependencies:** GL headers/types, IR list, GLSL type system, shader program structs.
- **Integration role:** Shared header bridging compiler/linker components with common utility contracts.
- **Risks/study notes:** `array_deref_range` uses sentinel-style `index == size` for whole-array access; callers must honor this encoding.

### `sources/graphics/mesa/src/compiler/glsl/lower_builtins.cpp`
- **Purpose:** Inlines builtin function calls directly into call sites.
- **Important symbols/configuration:** `lower_builtins`, `lower_builtins_visitor::visit_leave(ir_call*)`, guard `is_builtin() && !is_intrinsic()`.
- **Dependencies:** hierarchical visitor traversal and call inlining support (`ir_call::generate_inline`).
- **Integration role:** Simplifies IR by removing regular builtin call overhead before later optimization/backend passes.
- **Risks/study notes:** Explicitly avoids intrinsics already handled by `lower_precision`; correctness depends on callee metadata distinguishing builtin vs intrinsic.

### `sources/graphics/mesa/src/compiler/glsl/lower_instructions.cpp`
- **Purpose:** Lowers unsupported/high-level operations into more primitive IR sequences based on hardware/feature flags.
- **Important symbols/configuration:** `lower_instructions`, bitmask flags (`FIND_LSB_TO_FLOAT_CAST`, `FIND_MSB_TO_FLOAT_CAST`, `IMUL_HIGH_TO_MUL`, `SQRT_TO_ABS_SQRT`), transformations like `double_dot_to_fma`, `find_*`, `imul_high_to_mul`.
- **Dependencies:** IR builder helpers, GLSL type predicates, half-float utilities, expression visitor framework.
- **Integration role:** Backend portability layer for GPUs lacking specific ops or requiring alternate forms.
- **Risks/study notes:** Rewrites insert many temporaries and rely on `base_ir` insertion context; signed `imul_high` lowering is subtle and includes sign-fixup logic; feature gating (`have_gpu_shader5`, `force_abs_sqrt`) materially changes generated IR.

### `sources/graphics/mesa/src/compiler/glsl/lower_jumps.cpp`
- **Purpose:** Converts structured/unstructured jumps (`continue`, `break`, `return`) into normalized control-flow using execute/return flags and conditional blocks.
- **Important symbols/configuration:** `jump_strength` lattice, `ir_lower_jumps_visitor`, records (`block_record`, `loop_record`, `function_record`), `do_lower_jumps` options `pull_out_jumps`, `lower_continue`.
- **Dependencies:** control-flow visitor base, IR mutation APIs and list traversal.
- **Integration role:** Enables later inlining and targets with limited CFG support by simplifying jump behavior.
- **Risks/study notes:** Complex fixed-point rewrite loop; many invariants are implicit in comments; pass currently does not lower breaks directly and has known FINISHME areas; correctness heavily depends on conservative reachability assumptions.

### `sources/graphics/mesa/src/compiler/glsl/lower_mat_op_to_vec.cpp`
- **Purpose:** Expands matrix expressions into explicit vector/scalar operations (column-wise mul/add/dot/compare).
- **Important symbols/configuration:** `do_mat_op_to_vec`, `mat_op_to_vec_predicate`, `ir_mat_op_to_vec_visitor`, helpers `do_mul_*`, `do_equal_mat_mat`, temporary flattening via `do_expression_flattening`.
- **Dependencies:** IR flattening pass, type predicates, swizzle/dereference construction.
- **Integration role:** Normalizes matrix algebra into forms easier for constant folding and target codegen.
- **Risks/study notes:** Rewrites assume assignment LHS is dereference-variable and may clone operands to avoid aliasing; unsupported matrix ops abort with FINISHME path, so operation coverage must match front-end lowering expectations.

