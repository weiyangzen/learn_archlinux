# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_algebraic.py

Source group: `group-020868-1993821a96df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/compiler/nir/nir_opt_algebraic.py`

**Purpose**
- Build-time generator for NIR algebraic optimization passes.
- Encodes a very large rewrite-rule database (`search -> replace`) for constant folding enablement, canonicalization, lowering, hardware-specific idioms, and backend-friendly shaping.
- Emits generated pass code (`--out`) and optional generated tests (`--out-tests`).

**Important Symbols / Configuration**
- Core rule tables:
  - `optimizations` (main bulk)
  - `before_ffma_optimizations`
  - `before_lower_int64_optimizations`
  - `late_optimizations`
  - `distribute_src_mods`
  - `integer_promotion_optimizations`
  - `mat_mul_optimizations`
  - `reassoc_fma_optimizations`
- Key helper builders:
  - `add_fabs_fneg(...)` (expands sign/abs pattern variants)
  - `lowered_sincos(...)` (approximate sin/cos lowering expression)
  - `ubfe_ubfe(...)` (collapses nested bitfield extracts)
  - `fexp2i(...)`, `ldexp(...)` (software-style exponent construction/lowering)
  - game/app-specific recognizers: `bitfield_reverse_xcom2/ue4/cp2077`, VKD3D helpers.
- Rule metadata/guards:
  - condition strings over `options->...`, `info->...`
  - precision qualifiers (`~` inexact, `!` exact in replacement)
  - `TestStatus` markers (`PASS`, `XFAIL`, `UNSUPPORTED`) to track known semantic/test gaps.

**Dependencies**
- Python stdlib: `argparse`, `itertools`, `math`, `struct`, `collections.OrderedDict`.
- Mesa/NIR generators: `nir_algebraic`, `nir_opcodes.type_sizes`.
- Tight coupling to NIR pattern language semantics and `nir_search_helpers` predicates.

**Integration Role**
- Sits in Mesa’s NIR compiler pipeline as a source generator, not runtime shader code.
- Produces multiple named algebraic passes:
  - `nir_opt_algebraic`
  - `nir_opt_algebraic_before_ffma`
  - `nir_opt_algebraic_before_lower_int64`
  - `nir_opt_algebraic_late`
  - `nir_opt_algebraic_distribute_src_mods`
  - `nir_opt_algebraic_integer_promotion`
  - `nir_opt_reassociate_matrix_mul`
  - `nir_opt_reassociate_for_fma`
- Pass ordering is intentional and load-bearing; many rules rely on earlier canonicalization or later fusion phases.

**Risks**
- Semantic fragility: NaN/Inf/denorm/signed-zero behavior is explicitly traded off in many rules.
- Order sensitivity: large interacting rule sets can oscillate or block better forms if reordered.
- Test gaps: many rules are `XFAIL`/`UNSUPPORTED`, indicating known edge-case divergence or untested spaces.
- Maintainability risk from scale and duplication (thousands of patterns, repeated motifs).
- Python-scope leakage smell: later code references `M` outside its loop context (works only because prior loops leak variable names in Python), brittle for refactors.

**Study Notes**
- Read in layers: helper DSL semantics -> main `optimizations` families -> specialized late passes.
- Focus on condition guards (`options->...`) to understand when rules are canonicalization vs lowering.
- Track exactness markers and NaN-preservation comments; they explain many seemingly odd rewrites.
- Use pass boundaries as mental modules: “early simplify”, “pre-ffma shaping”, “late codegen-friendly transforms”, “integer promotion cleanup”.

