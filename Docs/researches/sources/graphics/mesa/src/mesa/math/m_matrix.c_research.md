# Research: sources/graphics/mesa/src/mesa/math/m_matrix.c

Source group: `group-021627-48205c5a6e48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/mesa/math/m_eval.c`
- **Purpose**: Implements evaluator math for Bezier curves/surfaces used by fixed-function evaluators: fast point evaluation (Horner) and point+tangent evaluation (de Casteljau).
- **Important symbols/config**:
  - `inv_tab[MAX_EVAL_ORDER]`: cached reciprocals for binomial coefficient updates.
  - `_math_horner_bezier_curve(...)`: O(n) Bezier curve evaluation per component.
  - `_math_horner_bezier_surf(...)`: tensor-product surface evaluation via intermediate control polygon.
  - `_math_de_casteljau_surf(...)`: computes `out`, `du`, `dv` together for normals/tangent plane.
  - `_math_init_eval()`: one-time fill of `inv_tab`.
- **Dependencies**:
  - `util/glheader.h` for GL types.
  - `main/config.h` for `MAX_EVAL_ORDER`.
  - `m_eval.h` declarations.
- **Integration role**: Core numeric backend for evaluator paths in Mesa’s legacy GL pipeline (`glMap*`, `glEval*`, normal generation via partial derivatives).
- **Risks / caveats**:
  - Requires `_math_init_eval()` before Horner routines (otherwise `inv_tab` entries uninitialized).
  - `order`/workspace sizing is caller-trusted; no runtime bounds checks against `MAX_EVAL_ORDER` or `cn` capacity.
  - Horner method is faster but less numerically stable than de Casteljau.
  - In-place temporary layout (`cn` plus appended scratch) is contract-sensitive and easy to misuse.
- **Study notes**:
  - Track memory layout carefully: `cn` stores control net, scratch starts at `cn + uorder*vorder*dim`.
  - `du`/`dv` are direction vectors (not parameter-interval-scaled magnitudes).

## `sources/graphics/mesa/src/mesa/math/m_eval.h`
- **Purpose**: Public interface for evaluator math routines in `m_eval.c`.
- **Important symbols/config**:
  - Declares `_math_init_eval`, Horner curve/surface evaluators, and de Casteljau surface evaluator.
  - Documents algorithmic tradeoff (Horner speed vs de Casteljau stability) and derivative-scaling note.
- **Dependencies**: `util/glheader.h` only.
- **Integration role**: Header boundary consumed by higher-level evaluator code in Mesa math/transform pipeline.
- **Risks / caveats**:
  - API implies caller-managed scratch space in `cn` for surface routines; misuse can corrupt memory.
  - No explicit API-level guardrails on `order` ranges.
- **Study notes**:
  - Treat this header as algorithm contract documentation; implementation details (scratch layout, branch specializations) are in `m_eval.c`.

## `sources/graphics/mesa/src/mesa/math/m_matrix.c`
- **Purpose**: Implements 4x4 matrix operations for fixed-function transform/projection state: multiply, generate transforms, classify type/flags, maintain inverse, transpose, and vector transform.
- **Important symbols/config**:
  - Internal flags (`MAT_FLAG_*`, `MAT_DIRTY_*`) drive fast paths and lazy analysis/inversion.
  - `matmul34` vs `matmul4`: optimized multiplication when both matrices are 3D affine.
  - Inversion family: `invert_matrix_general`, `_3d_general`, `_3d`, `_3d_no_rot`, `_2d_no_rot`, selected by `inv_mat_tab[mat->type]`.
  - Generation ops: `_math_matrix_rotate/frustum/ortho/scale/translate/viewport/set_identity`.
  - Analysis ops: `analyse_from_scratch`, `analyse_from_flags`, `_math_matrix_analyse`.
- **Dependencies**:
  - `m_matrix.h` for `GLmatrix`/types.
  - `main/macros.h` for `DOT*`, `CROSS3`, vector helpers.
  - `util/u_math.h`-style inversion via `util_invert_mat4x4` (through included utility headers).
  - `math.h`, `main/errors.h`, `util/glheader.h`, `util/u_memory.h`.
- **Integration role**:
  - Central matrix-state engine for legacy OpenGL modelview/projection/texture matrix stacks.
  - Supplies type/flag metadata used by transform code to pick optimized vertex paths.
- **Risks / caveats**:
  - Classification uses exact `== 0.0/1.0` in some paths and epsilon checks in others; floating drift can affect type/flags.
  - Dirty-flag protocol is critical: external direct writes to `mat->m` without marking dirty can desync inverse/type.
  - Projection builders do no parameter validation (e.g., divide-by-zero if planes coincide).
  - Singular checks use fixed thresholds (`1e-25`, etc.), so near-singular behavior is precision-sensitive.
- **Study notes**:
  - Understand column-major storage and multiplication convention (`p' = M * p`) before tracing code.
  - `push_copy` canonicalization is a subtle optimization for `glPushMatrix/glPopMatrix` no-op detection.

## `sources/graphics/mesa/src/mesa/math/m_matrix.h`
- **Purpose**: Defines `GLmatrix`, matrix type enum, matrix API declarations, and transform helper macros.
- **Important symbols/config**:
  - `enum GLmatrixtype`: `MATRIX_GENERAL/IDENTITY/3D_NO_ROT/PERSPECTIVE/2D/2D_NO_ROT/3D`.
  - `GLmatrix`: aligned `m[16]`, `inv[16]`, `flags`, `type`.
  - Macros: `TRANSFORM_POINT`, `TRANSFORM_POINT3`, `TRANSFORM_NORMAL`, `TRANSFORM_DIRECTION`.
  - Declares all constructor/manipulation/analysis/transpose functions plus `_mesa_transform_vector`.
- **Dependencies**: `util/glheader.h`; C++ guard wrappers.
- **Integration role**: Shared contract used by Mesa core math and transform consumers.
- **Risks / caveats**:
  - Macro-based transforms evaluate arguments directly; unsafe with side-effect expressions.
  - Header declares `_math_matrix_is_general_scale` but it is not present in the provided `m_matrix.c` snippet (likely elsewhere; worth confirming during linkage review).
- **Study notes**:
  - Macros encode column-major assumptions; mixing row-major mental model is a common source of bugs.

