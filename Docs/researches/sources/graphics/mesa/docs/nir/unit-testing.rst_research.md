# Research: sources/graphics/mesa/docs/nir/unit-testing.rst

Source group: `group-020605-379436680573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/nir/alu.rst`
- **Purpose**: Defines NIR ALU instruction model and semantics: pure, side-effect-free operations suitable for constant folding; distinguishes ALU ops from intrinsics.
- **Important symbols/configuration**:
  - `nir_op` opcode enum (operation identity and arity).
  - `nir_op_info` metadata (source count, type metadata, algebraic flags like commutative/associative).
  - Global `nir_op_infos` lookup table indexed by opcode.
  - `nir_alu_instr`, `nir_alu_src`, especially `nir_alu_src.swizzle`.
  - Boolean canonical encoding expectation: false `0`, true `~0`/`-1`.
- **Dependencies**: Heavily tied to API docs auto-extracted from `src/compiler/nir/nir.h` via Sphinx C-domain directives (`c:autostruct`, `c:autovar`) and custom `nir:alu-opcodes`.
- **Integration role**: Acts as the semantic contract optimization/lowering/backend code must follow (typeless bit-pattern model, per-component vs non-per-component behavior, source swizzle flexibility for packing/unpacking).
- **Risks / sharp edges**:
  - Confusing “typeless ops” with typed semantics can cause backend miscompiles.
  - Assuming boolean `1` instead of `~0` breaks correctness.
  - Treating non-foldable behavior as ALU instead of intrinsic violates IR assumptions.
  - Swizzle-enabled source sizing can hide vector width mismatches if passes assume strict shape matching.
- **Study notes**:
  - Cross-read actual `nir_op_info` definitions in `nir.h` to see real flags used by optimization passes.
  - Track how backend-specific abs/neg/sat modifiers interpret ALU type metadata.

### `sources/graphics/mesa/docs/nir/index.rst`
- **Purpose**: Top-level entry point for NIR docs; positions NIR as Mesa shader-compiler core IR + pass ecosystem.
- **Important symbols/configuration**:
  - Sphinx `toctree` with `:maxdepth: 2`.
  - Current pages wired: `alu`, `tex`, `unit-testing`.
- **Dependencies**: Pure documentation index; depends on sibling `.rst` files resolving correctly in docs build.
- **Integration role**: Navigation hub and conceptual framing for new contributors; defines the minimal curated learning path.
- **Risks / sharp edges**:
  - If docs expand but `toctree` isn’t updated, discoverability gaps appear.
  - “Most Mesa drivers” phrasing can drift from current project reality if not maintained.
- **Study notes**:
  - Use this page as sequence anchor: semantics (`alu`), specialized instruction family (`tex`), then validation workflow (`unit-testing`).

### `sources/graphics/mesa/docs/nir/tex.rst`
- **Purpose**: Documents dedicated texture instruction system in NIR, why it is separate from intrinsics, and how to manipulate/lower texture ops.
- **Important symbols/configuration**:
  - Enums: `nir_texop`, `nir_tex_src_type`, `nir_lower_tex_packing`.
  - Structs: `nir_tex_instr`, `nir_tex_src`, `nir_lower_tex_options`.
  - Helpers: `nir_tex_instr_create`, `nir_tex_instr_need_sampler`, `nir_tex_instr_result_size`, `nir_tex_instr_dest_size`, `nir_tex_instr_is_query`, `nir_tex_instr_has_implicit_derivative`, `nir_tex_instr_src_type`, `nir_tex_instr_src_size`, `nir_tex_instr_src_index`, `nir_tex_instr_add_src`, `nir_tex_instr_remove_src`.
  - Lowering entrypoint: `nir_lower_tex`.
- **Dependencies**: Sphinx auto-doc extraction from NIR headers (`nir.h`), plus texture lowering implementation in compiler passes.
- **Integration role**: Defines how frontends/passes/backends represent texture/sampler resources (deref/index/handle) and normalize unsupported hardware operations via lowering.
- **Risks / sharp edges**:
  - OpenGL-only assumptions (texture/sampler always same resource) create portability debt for Vulkan/OpenCL.
  - Index/handle forms may lack type info; relying on absent inferred type instead of `nir_tex_instr` redundant fields is error-prone.
  - Texture op/source combinatorics can lead to incomplete lowering coverage.
- **Study notes**:
  - Map each `nir_tex_src_type` to which `nir_texop` variants require it.
  - Review `nir_lower_tex_options` to understand hardware capability expression and fallback decomposition strategy.

### `sources/graphics/mesa/docs/nir/unit-testing.rst`
- **Purpose**: Practical guide for writing/running NIR unit tests (gtest-based) for lowering/optimization passes and maintaining expected IR text outputs.
- **Important symbols/configuration**:
  - Test fixture pattern: `class ... : public nir_test`.
  - Common validation flow: `nir_validate_shader(...)` -> `NIR_PASS(..., nir_my_pass)` -> `check_nir_string(...)`.
  - Golden reference helper: `NIR_REFERENCE_SHADER(R"( ... )")`.
  - Runner utility: `bin/nir-test-runner.py` (builds, runs, diffs, optionally updates expectations).
- **Dependencies**:
  - External: GoogleTest.
  - Internal: NIR test harness (`nir_test`, builder `b`, pass macros/utilities), Python runner script, build backend (example shows `ninja`).
- **Integration role**: Establishes regression workflow for IR-transform correctness, with reproducible textual snapshots and automated expectation updates.
- **Risks / sharp edges**:
  - Golden-string tests can be brittle to benign IR formatting/metadata shifts.
  - Forgetting pre-pass `nir_validate_shader` can hide malformed setup.
  - Auto-applying runner diffs without review may accept unintended behavioral changes.
- **Study notes**:
  - Treat runner-produced diffs as review artifacts, not auto-truth.
  - Prefer targeted fixtures per pass behavior to keep expectation strings small and diagnosable.

