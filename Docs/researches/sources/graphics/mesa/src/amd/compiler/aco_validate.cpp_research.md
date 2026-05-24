# Research: sources/graphics/mesa/src/amd/compiler/aco_validate.cpp

Source group: `group-020721-3d9a692b7197`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/aco_validate.cpp`

**Purpose**
- Central IR/CFG/liveness/register-allocation validator for ACO (AMD compiler backend).
- Enforces structural and hardware-specific invariants across compilation stages (`program->progress`) and GPU generations (`program->gfx_level`).

**Important symbols / configuration**
- Logging/reporting:
  - `aco_log()`, `_aco_err()` produce rich diagnostics (optionally shortened) and print through `program->debug`.
- IR validation:
  - `validate_ir(Program*)` checks SSA dominance/reachability, operand/definition regclass consistency, opcode arity/types, format legality (`VOP3/DPP/SDWA`), pseudo-instruction contracts, and CFG edge symmetry.
- CFG validation:
  - `validate_cfg(Program*)` (gated by `DEBUG_VALIDATE_IR`) verifies block indices, sorted edge lists, and no critical edges.
- Live variable validation:
  - `validate_live_vars(Program*)` (gated by `DEBUG_VALIDATE_LIVE_VARS`) reruns `live_var_analysis()` and compares block/instruction demands, `max_reg_demand`, `num_waves`, and `live_in` sets.
- RA validation helpers:
  - `Location`, `Assignment`, `ra_fail()`
  - subdword checks: `validate_subdword_operand()`, `validate_subdword_definition()`, `get_subdword_bytes_written()`
  - interference/call checks: `validate_instr_defs()`, `validate_call()`
  - top-level `validate_ra(Program*)` checks fixed assignments, bounds, tied defs, liveness occupancy per byte, call-preserved rules.

**Dependencies**
- Internal ACO IR/types/opcode metadata from `aco_ir.h` and globals like `instr_info`.
- Utility infra: `u_memstream_*` (`util/memstream.h`), `ralloc_*` (`util/ralloc.h`).
- Control/data analyses used indirectly: dominance checks, `live_var_analysis()`, register-demand helpers, ABI preserved-register bitsets.

**Integration role**
- Debug safety net spanning pre-RA and post-RA phases.
- Encodes backend contracts between instruction selection, lowering, scheduler, RA, and ISA emission.
- Helps detect illegal combinations early (format modifiers, operand placement, subdword placement, call clobbering).

**Risks / sharp edges**
- Large monolithic validator with many opcode-specific exceptions: high maintenance burden as ISA/opcodes evolve.
- `ra_fail()` uses `vsprintf(msg, ...)` into fixed buffer (`char msg[1024]`): potential overflow if message expansion exceeds bound.
- `validate_ra()` returns `err` (true on failure), unlike `validate_ir/validate_cfg/validate_live_vars` returning true on success; easy misuse if caller assumes uniform semantics.
- Suspicious condition:
  - `feature_mac` uses `(opcode == v_mac_f32 && opcode == v_mac_f16)`, which is unsatisfiable; likely intended `||`.

**Study notes**
- Read this file alongside `aco_ir.h`, opcode tables (`aco_opcodes.*` generated), and `aco_live_var_analysis.cpp`.
- For debugging regressions, map failing message text to the nearest check block; checks are highly localized and usually encode exact invariant.
- Treat `program->progress` gates as phase contracts (pre/post lower-to-hw, post-RA).

---

## `sources/graphics/mesa/src/amd/compiler/meson.build`

**Purpose**
- Build recipe for ACO static library and generated opcode/builder headers/sources.

**Important symbols / configuration**
- Code generation custom targets:
  - `aco_opcodes_h` from `aco_opcodes_h.py`
  - `aco_opcodes_c` from `aco_opcodes_cpp.py`
  - `aco_builder_h` from `aco_builder_h.py`
  - all depend on `aco_depends = files('aco_opcodes.py')`.
- Source set:
  - `libaco_files` lists core passes/components, including `aco_validate.cpp`.
- Compile flags:
  - `cpp_args_aco`: `-fno-exceptions`, `-fno-rtti`, `-Wimplicit-fallthrough`, `-Wshadow` (if supported).
- Library/dependency wiring:
  - `_libaco = static_library('aco', ...)`
  - `idep_aco = declare_dependency(...)` exposes headers + link target for consumers.

**Dependencies**
- Include dirs: `inc_include`, `inc_src`, `inc_amd`, `inc_amd_common`.
- External/internal deps: `dep_llvm`, `dep_thread`, `dep_valgrind`, `idep_nir_headers`, `idep_amd_generated_headers`, `idep_mesautil`.
- Python toolchain via `prog_python` for generated sources.

**Integration role**
- Defines ACO as a non-default static sub-library (`build_by_default: false`) consumed through `idep_aco`.
- Ensures opcode metadata generation is part of the build graph, keeping IR/opcode helpers synchronized.

**Risks / sharp edges**
- Generated artifacts are build-time critical; Python script or dependency drift breaks compilation broadly.
- `build_by_default: false` means accidental omission is possible unless explicitly linked by parent targets.
- Warning/ABI behavior depends on toolchain support (`cpp.get_supported_arguments`), so diagnostics may vary by environment.

**Study notes**
- To understand opcode-driven behavior in validators and passes, inspect generated `aco_opcodes.h/.cpp`.
- `libaco_files` is a useful map of compiler pipeline stages and pass ordering candidates.

