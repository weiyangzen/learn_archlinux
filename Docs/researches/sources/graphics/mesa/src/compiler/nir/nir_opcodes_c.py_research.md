# Research: sources/graphics/mesa/src/compiler/nir/nir_opcodes_c.py

Source group: `group-020867-a375435d9306`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opcodes.py`

**Purpose**
Defines NIR ALU opcode metadata in Python as the single source of truth, including type signatures, algebraic flags, constant-folding expressions, and FP math-control validity.

**Important Symbols / Configuration**
- `Opcode` class: stores per-op schema (`name`, arity, sizes/types, conversion flag, algebraic properties, `const_expr`, `valid_fp_math_ctrl`).
- `opcodes` dict + builders: `opcode`, `unop`, `binop`, `triop`, `*_horiz`, `*_reduce` generate large opcode families programmatically.
- Type helpers: `_TYPE_SPLIT_RE`, `type_has_size`, `type_size`, `type_sizes`, `type_base_type`.
- Math-control flags: `preserve_sz`, `preserve_inf`, `preserve_nan`, `exact`; auto-defaults for float-typed ops when unspecified.
- `poison` semantics in `const_expr`: encodes deferred UB behavior during constant evaluation.

**Dependencies**
- Python `re`.
- Implicit dependence on NIR C-side constant evaluator contract (variables like `src0`, `dst`, `bit_size`, `execution_mode`, helper C funcs/macros such as `_mesa_*`, `util_*`).
- Consumed by codegen scripts (`nir_opcodes_c.py`, `nir_opcodes_h.py`).

**Integration Role**
Feeds generated opcode enum/info tables and conversion-op mapping; directly shapes optimization legality (associativity/commutativity/selection flags), constant folding behavior, and backend/lowering availability (many target-specific ops: AGX, AMD, V3D, DXIL, ir3, etc.).

**Risks**
- String-based `const_expr` is error-prone (typos, precedence, missing poison handling).
- Must stay synchronized with C structs/comments (“keep in sync with `nir_op_info`”).
- Subtle FP behavior hazards: rounding mode branches, denorm flush behavior, NaN/Inf/±0 handling.
- Backend-specific opcode semantics can diverge from generic lowering assumptions.

**Study Notes**
- Read helper constructors first (`unop/binop/triop` families), then scan generated opcode patterns.
- Track where `valid_fp_math_ctrl` is explicitly overridden vs inferred.
- Pay attention to ops marking UB via `poison`; these affect optimization soundness.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opcodes_c.py`

**Purpose**
Mako-based code generator that emits C definitions for:
1. `nir_type_conversion_op(...)` mapping type+bit-size+rounding to conversion opcode.
2. `nir_op_infos[]` static metadata table for all opcodes.

**Important Symbols / Configuration**
- Imports `opcodes`, `type_sizes` from `nir_opcodes.py`.
- Template logic special-cases:
- No-op conversions (`mov`) for identical float/bool and same-size int/uint reinterpret-style cases.
- `float->float16` conversion supports rounding-mode variants (`rtne`, `rtz`, `undef`).
- Emits per-op fields: arity, types/sizes, conversion flag, algebraic bitmask, valid FP math-control bitmask.

**Dependencies**
- `mako.template.Template`.
- Generated C expects `nir.h` symbols/macros (`nir_op`, `nir_alu_type_*`, `UNREACHABLE`, etc.).

**Integration Role**
Bridges Python opcode spec into compiled NIR runtime metadata and conversion selection logic used by builders/lowering/optimization passes.

**Risks**
- Template branch logic is dense; wrong branching can silently map to wrong conversion opcode.
- Assumes certain conversions intentionally don’t exist (e.g., direct `*2bool`) and relies on callers to use compare-based lowering paths.
- Any mismatch with `nir_opcodes.py` semantics propagates into core compiler behavior.

**Study Notes**
- Verify generated output when touching conversion rules.
- Focus on the `src_base/dst_base` switch tree and float16 rounding sub-switch.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opcodes_h.py`

**Purpose**
Generates `nir_op` enum header from opcode dictionary.

**Important Symbols / Configuration**
- Uses sorted opcode names to emit:
- `nir_op_<name>` entries.
- `nir_last_opcode`.
- `nir_num_opcodes`.

**Dependencies**
- `mako.template.Template`.
- `opcodes` from `nir_opcodes.py`.

**Integration Role**
Provides canonical opcode IDs used across NIR IR structures, pattern matching, passes, and generated opcode-info table indexing.

**Risks**
- Enum numeric values depend on sorted-name ordering; adding/renaming opcodes shifts IDs globally.
- Must remain consistent with generated C table (`nir_op_infos`) ordering assumptions.

**Study Notes**
- Treat this as deterministic ABI within a given build; regenerate all opcode artifacts together.

---

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_access.c`

**Purpose**
NIR optimization pass that infers/improves memory access qualifiers for images/buffers/globals:
- infers `ACCESS_NON_WRITEABLE` (readonly),
- infers `ACCESS_NON_READABLE` (writeonly),
- sets `ACCESS_CAN_REORDER` when safe.

**Important Symbols / Configuration**
- `struct access_state`: global pass state (read/write flags, per-variable read/write sets, barrier/call info).
- `gather_intrinsic(...)`: first-pass analysis of memory ops, barriers, callable ops.
- `process_variable(...)`: updates variable access qualifiers based on usage + aliasing/coherence constraints.
- `update_access(...)` / `process_intrinsic(...)`: updates intrinsic access flags similarly.
- `maybe_written_outside_module` / `maybe_read_outside_module`: guard against inter-call effects (coherent or shader-call-scope visible/available barriers).
- Vulkan option: `options->is_vulkan` merges image/buffer read/write domains due to possible aliasing.

**Dependencies**
- `nir.h` + NIR intrinsic APIs.
- GLSL type helpers (`glsl_get_sampler_dim`, `glsl_type_is_image`).
- Mesa set utilities (`_mesa_set_*`).
- Memory semantics/scope enums and access qualifier bits.

**Integration Role**
Improves optimization freedom and correctness metadata before later passes/backends:
- readonly/writeonly inference enables better CSE/hoisting/scheduling.
- `ACCESS_CAN_REORDER` enables aggressive motion/rematerialization of safe reads.

**Risks**
- Misclassification around aliasing, bindless/global memory, or lowered intrinsic variants can make qualifiers unsound.
- Barrier/call modeling is necessarily conservative; missing cases can either block optimizations or allow unsafe reordering.
- `ACCESS_RESTRICT`-based per-variable inference depends on accurate variable binding tracking.
- Intrinsic coverage is selective; new memory intrinsics require updates to maintain pass correctness.

**Study Notes**
- Understand it as a two-phase pass: gather usage globally, then rewrite vars/intrinsics.
- Check interaction between callable shaders, coherence bits, and shader-call-scope barriers first when debugging conservative behavior.

