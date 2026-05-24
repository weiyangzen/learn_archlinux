# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.c

Source group: `group-020267-08b8837463a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.c`

**Purpose**
- Core implementation file for the HLSL front-end/runtime IR utilities in `vkd3d-shader`.
- Owns most lifecycle logic: type creation, variable/scope management, IR node creation/cloning/freeing, diagnostics, parsing context init/cleanup, and entry points (`hlsl_parse()`, `hlsl_compile_effect()`).

**Important symbols / configuration**
- Diagnostics and result propagation: `hlsl_note_`, `hlsl_warning_`, `hlsl_error_`, `hlsl_fixme_` set `ctx->result` and emit source-located messages.
- Type system and layout: `hlsl_type_calculate_reg_size`, `hlsl_type_get_sm4_offset`, `hlsl_type_component_count`, `hlsl_types_are_equal`, `hlsl_type_clone`.
- Deref/indexing core: `hlsl_init_deref*`, `hlsl_deref_get_type`, `hlsl_type_get_component_offset`, `traverse_path_from_component_index`.
- IR builders: `hlsl_new_*`/`hlsl_block_add_*` for load/store, expr/cast/swizzle, control flow (`if/loop/switch/jump`), resource ops, interlocked/sync, compile/stateblock nodes.
- IR cloning and ownership tracking: `clone_block`, `clone_instr`, `hlsl_replace_node`, plus `hlsl_src` use-list management.
- Context/profile plumbing: `hlsl_get_target_info` (profile table), `declare_predefined_types`, `hlsl_ctx_init`, `hlsl_ctx_parse`.
- Compiler options consumed in init: matrix packing majority, backward compatibility flags, child effects, implicit truncation warning toggle, include-empty-buffers toggle.

**Dependencies**
- Internal APIs from `hlsl.h` + vkd3d infrastructure: list/rbtree, string buffer cache, shader message system, source list handling, VSIR program init/emit.
- Parser/lexer bridge: `hlsl_lexer_compile()`.
- Backend emission interfaces: `hlsl_emit_vsir()`, `hlsl_emit_effect_binary()`.

**Integration role**
- Acts as the “glue layer” between parsing and backend emission:
  - Validates target/profile compatibility.
  - Builds canonical HLSL IR graph with typed nodes/derefs.
  - Provides shared utilities used by passes and codegen.
  - Performs full teardown with ordering constraints (notably state blocks before vars).

**Risks / sharp edges**
- Heavy reliance on `vkd3d_unreachable()`/assertions means malformed or unexpected IR can hard-fail in debug paths.
- Memory ownership is intricate (`hlsl_src` use lists, cloned blocks, deref paths); misuse can cause UAF/leaks.
- Register-size/packing behavior is profile-sensitive (SM1/3 vs SM4+); subtle regressions likely if touched.
- `hlsl_type_clone()` mixes deep and shallow copies by class (e.g., resource format pointers), so mutation assumptions matter.
- Recursive helpers (`hlsl_get_var`, array/type traversals) depend on valid acyclic scope/type structure.

**Study notes**
- Read in this order for faster understanding:
  1. Context/bootstrap (`hlsl_ctx_init`, `declare_predefined_types`, `hlsl_ctx_parse`).
  2. Type+deref math (`hlsl_type_calculate_reg_size`, component traversal/offset helpers).
  3. IR construction APIs (`hlsl_new_*`, `hlsl_block_add_*`).
  4. Clone/free paths (to understand ownership invariants).
  5. Parse entry functions (`hlsl_parse`, `hlsl_compile_effect`).

---

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.h`

**Purpose**
- Master interface and data-model definition for the HLSL front-end.
- Declares IR node taxonomy, type system, context state (`hlsl_ctx`), storage/semantic metadata, and nearly all utility APIs used across parser/passes/emission.

**Important symbols / configuration**
- Type/shape enums: `hlsl_type_class`, `hlsl_base_type`, `hlsl_sampler_dim`, `hlsl_array_type`, `hlsl_regset`.
- Core structs:
  - `hlsl_type` (class, modifiers, sampler/resource/array/struct payload, per-regset `reg_size`).
  - `hlsl_ir_node` + concrete node structs (`*_expr`, `*_load`, `*_store`, `*_resource_*`, `*_loop`, `*_switch`, etc.).
  - `hlsl_deref` path model + lowered offset representation.
  - `hlsl_ir_var`, `hlsl_semantic`, `hlsl_buffer`, `hlsl_scope`, `hlsl_ir_function_decl`, `hlsl_ctx`.
- Bitfield contracts:
  - Storage/type modifiers (`HLSL_STORAGE_*`, `HLSL_MODIFIER_*`), masks (`HLSL_TYPE_MODIFIERS_MASK`, interpolation/majority/primitive masks).
- Inline invariants/helpers:
  - `hlsl_src_from_node`/`hlsl_src_remove` for use-list integrity.
  - typed casts `hlsl_ir_*()` with assertions.
  - numeric type accessors, sampler-dimension utilities, version checks.

**Dependencies**
- Depends on internal shader headers (`vkd3d_shader_private.h`), wine rbtree, and D3DX shader definitions.
- Exposes interfaces consumed by lexer/parser, optimization/lowering passes, and codegen backends.

**Integration role**
- Defines the ABI-like contract for the whole HLSL pipeline in this component:
  - Parser writes IR against these structs/functions.
  - Transformation passes mutate same graph model.
  - Emitters consume finalized IR + ctx metadata.
- Centralizes semantic meaning of flags and node types to keep parser/pass/backend behavior aligned.

**Risks / sharp edges**
- Many invariants are implicit-by-convention (e.g., deref path shape, node data_type presence by node kind).
- Modifier masks split responsibility across type vs var/field storage; easy to misplace flags.
- `hlsl_ctx` is large and stateful; partial initialization/cleanup bugs can cascade.
- Node enum growth requires synchronized updates in dump/clone/free and parser-side method tables (noted in comments for sampler dims).

**Study notes**
- Start with enums/macros, then `hlsl_type`, `hlsl_ir_node`, `hlsl_deref`, `hlsl_ctx`.
- Track ownership semantics via `hlsl_src` and block/list helpers before touching passes.
- Treat this header as the source of truth for IR invariants when reviewing related `.c` files.

