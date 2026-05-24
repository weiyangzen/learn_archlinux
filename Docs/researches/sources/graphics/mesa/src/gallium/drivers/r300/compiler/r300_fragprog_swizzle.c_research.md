# Research: sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog_swizzle.c

Source group: `group-021100-15e6df11adda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/.clang-format`
- **Purpose:** Local formatting override for this compiler subdirectory.
- **Important symbols/configuration:** `BasedOnStyle: InheritParentConfig`, short case labels allowed, formatting enabled (`DisableFormat: false`).
- **Dependencies:** Relies on parent `.clang-format` for all unspecified rules.
- **Integration role:** Keeps style compatibility with surrounding Mesa tree while allowing local switch/case compactness.
- **Risks:** Minimal; local formatting differences can still create churn in mixed-format edits.
- **Study notes:** Check parent style to understand actual effective rules.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/memory_pool.c`
- **Purpose:** Arena allocator for fast bulk allocation during compilation passes.
- **Important symbols/configuration:** `POOL_LARGE_ALLOC=4096`, `POOL_ALIGN=8`; `memory_pool_init/destroy/malloc`; internal `refill_pool`.
- **Dependencies:** `memory_pool.h`, libc `malloc/free/memset`, `assert`.
- **Integration role:** Used by compiler subsystems needing many short-lived allocations with one-shot free.
- **Risks:** No `malloc` NULL checks; alignment cast via `unsigned long`; integer growth in `total_allocated`; no per-allocation free.
- **Study notes:** Validate allocator assumptions on 64-bit/strict alignment targets and OOM behavior in callers.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/memory_pool.h`
- **Purpose:** Public interface for pool allocator and growth macro for arrays.
- **Important symbols/configuration:** `struct memory_pool`; `memory_pool_array_reserve(...)` macro with doubling/heuristic growth.
- **Dependencies:** Uses `memcpy` in macro; forward `struct memory_block`.
- **Integration role:** Shared utility for dynamic structures in compiler pipeline code.
- **Risks:** Macro evaluates lvalues multiple times; reserve arithmetic can overflow; assumes caller handles initial `reserved` semantics.
- **Study notes:** Track where `memory_pool_array_reserve` is used for potential overflow or aliasing bugs.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/nir_to_rc.c`
- **Purpose:** Main NIR-to-TGSI translation path for r300/r400/r500 Gallium backend with pre-translation NIR lowering/optimization.
- **Important symbols/configuration:** `struct ntr_compile`, `struct ntr_insn`, `ntr_emit_*` families, opcode wrappers via `tgsi_opcode_tmp.h`, `nir_to_rc(...)`; stage-specific setup for inputs/outputs/uniforms and texture handling.
- **Dependencies:** Heavy NIR, TGSI, ureg, Gallium pipe APIs, r300-specific NIR helpers (`r300_nir.h`), screen caps (`r300_screen.h`).
- **Integration role:** Bridge from modern NIR IR to legacy TGSI tokens consumed by downstream r300 compiler/hardware paths.
- **Risks:** Many target-specific assumptions (`assert` on single UBO, texture mode constraints, unsupported CF paths); precision/modifier lowering subtlety; virgl workarounds embedded; large function complexity increases regression risk.
- **Study notes:** Follow pass ordering in `nir_to_rc(...)` carefully; verify unsupported constructs are always lowered before translation.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/nir_to_rc.h`
- **Purpose:** Public declaration for NIR-to-RC/TGSI translation entrypoint.
- **Important symbols/configuration:** `nir_to_rc(...)` signature including external fragment state.
- **Dependencies:** `pipe/p_defines.h`, forward declarations for `nir_shader`, `pipe_screen`, external state struct.
- **Integration role:** Interface boundary between shader frontend and r300 backend translation.
- **Risks:** Opaque `const void *` return requires disciplined ownership/use by callers.
- **Study notes:** Map all call sites to confirm lifetime expectations for returned TGSI tokens.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog.c`
- **Purpose:** Debug dump utility for compiled r300 fragment hardware program.
- **Important symbols/configuration:** `r300FragmentProgramDump`, helpers `presub_string`, `get_msb`; decodes TEX/ALU fields and prints human-readable form.
- **Dependencies:** `r300_reg.h`, compiler/code structs.
- **Integration role:** Diagnostics for backend codegen validation and hardware instruction inspection.
- **Risks:** Debug-only but complex bitfield decode can drift from hardware spec; string formatting assumes buffer sizes.
- **Study notes:** Compare decoder bit usage with emitter (`r300_fragprog_emit.c`) for consistency.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog.h`
- **Purpose:** Fragment-program backend API declarations for r300 path.
- **Important symbols/configuration:** `r300BuildFragmentProgramHwCode`, `r300FragmentProgramDump`.
- **Dependencies:** `radeon_compiler.h`, `radeon_program.h`.
- **Integration role:** Connects generic compiler pass pipeline to r300-specific emit/dump implementations.
- **Risks:** None significant; header guards use legacy naming style.
- **Study notes:** Track where emit function is selected vs r500 equivalent.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog_emit.c`
- **Purpose:** Emits r300 fragment machine code from paired/intermediate Radeon program instructions.
- **Important symbols/configuration:** `emit_alu`, `emit_tex`, node management (`begin_tex`, `finish_node`), `r300BuildFragmentProgramHwCode`; opcode translation helpers and R400 extension bit handling.
- **Dependencies:** r300 register defs, swizzle translation helpers, pair instruction structures.
- **Integration role:** Final hardware encoding stage for non-r500 fragment shaders.
- **Risks:** Tight hardware limits (nodes/ALU/TEX) and bit packing are failure-prone; some masks/helpers are opaque and require exactness.
- **Study notes:** Validate node boundary behavior and R400 MSB extraction logic under large programs.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog_swizzle.c`
- **Purpose:** Encodes/validates R300 fragment swizzle constraints and split strategy.
- **Important symbols/configuration:** `native_swizzles` table; `r300_swizzle_is_native_basic`, `r300FPTranslateRGBSwizzle`, `r300FPTranslateAlphaSwizzle`, `r300_swizzle_caps`.
- **Dependencies:** r300 regs, compiler opcode/register types, swizzle macros.
- **Integration role:** Core capability model used by optimization/scheduling/codegen passes.
- **Risks:** Hardware-specific table correctness is critical; unsupported swizzle falls back to stderr warning and `0` code.
- **Study notes:** Correlate presubtract-specific restrictions (`srcp_stride`) with presub optimization passes.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_fragprog_swizzle.h`
- **Purpose:** Public API for r300 swizzle capability and translation helpers.
- **Important symbols/configuration:** `r300_swizzle_caps`, RGB/alpha translate APIs, basic-native check.
- **Dependencies:** `radeon_swizzle.h`.
- **Integration role:** Shared by fragment compilation passes and emitters.
- **Risks:** None standalone.
- **Study notes:** Ensure all swizzle consumers use caps interface rather than ad-hoc checks.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_nir.c`
- **Purpose:** r300-specific NIR optimization/lowering orchestration before TGSI translation.
- **Important symbols/configuration:** `r300_optimize_nir`, `r300_check_control_flow`, helper predicates (`r300_is_only_used_as_float`, vectorization filters, UBO pressure heuristics, clip-vertex removal).
- **Dependencies:** NIR pass framework, r300 screen caps, helpers declared in `r300_nir.h`.
- **Integration role:** Hardware-aware shaping of NIR to avoid unsupported features and improve codegen viability.
- **Risks:** Heuristic-heavy (UBO/vectorization tradeoffs), stage/cap branching complexity, clip-vertex removal emits warning about possible misrendering.
- **Study notes:** Review pass fixed-point loops and conditions for r500 vs r300 divergence.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_nir.h`
- **Purpose:** Shared inline predicates and declarations for generated/manual r300 NIR passes.
- **Important symbols/configuration:** pattern helper inlines (`is_ubo_or_input`, `needs_vs_trig_input_fixup`, etc.), declarations for many `r300_nir_*` passes.
- **Dependencies:** NIR core/search headers, `r300_screen.h`, math.
- **Integration role:** Contract between algebraic pass generator output and C-side pass orchestration.
- **Risks:** Inline matcher logic tightly coupled to specific lowered patterns; fragile if upstream NIR canonical forms shift.
- **Study notes:** Compare helper predicates to patterns in `r300_nir_algebraic.py`.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r300_nir_algebraic.py`
- **Purpose:** Generates C algebraic-lowering passes tailored for r300/r500 quirks.
- **Important symbols/configuration:** Rule sets for trig range transform, bool lowering, presubtract prep, late cleanup, fcsel/comparison lowering, post-integer lowering; outputs generated code including pass entrypoints.
- **Dependencies:** `nir_algebraic` generator module; Python runtime.
- **Integration role:** Source-of-truth for pattern rewrites compiled into backend.
- **Risks:** Pattern brittleness and ordering sensitivity; comments note hardware/driver-specific assumptions.
- **Study notes:** Regeneration workflow and resulting generated file should be part of change review when rules are edited.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r3xx_fragprog.c`
- **Purpose:** High-level fragment compiler pass pipeline for r3xx/r5xx legacy compiler path.
- **Important symbols/configuration:** custom transforms (`rc_rewrite_depth_out`, `rc_convert_rgb_alpha`), pass list `fs_list`, swizzle caps selection, machine code generation dispatch (`r300` vs `r500`).
- **Dependencies:** many legacy Radeon compiler passes/utilities and swizzle modules.
- **Integration role:** Central orchestrator from intermediate program to final hardware code.
- **Risks:** Pass ordering is critical; custom rewrites around shadow/lane placement are heuristic and could regress edge shaders.
- **Study notes:** Validate assumptions about instruction type (`RC_INSTRUCTION_NORMAL`) before/after pair translation.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r3xx_vertprog.c`
- **Purpose:** Vertex-program compilation pipeline plus final instruction translation for r3xx/r5xx.
- **Important symbols/configuration:** opcode translators (`ei_*` helpers), source-conflict resolution, temporary allocation via interference graph, control-flow handling, tiny-shader padding workaround.
- **Dependencies:** Radeon compiler core, regalloc, program transforms, hardware register macros.
- **Integration role:** Converts optimized RC vertex IR into hardware dword stream and metadata (FC ops, temp counts, input/output mapping).
- **Risks:** Numerous hardware quirks (MAD macro mode, loop limits, lockup workaround); many opcode-specific constraints can break silently.
- **Study notes:** Inspect loop/flow-control encoding paths and saturation/mode restrictions for non-r500 targets.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r3xx_vertprog_dump.c`
- **Purpose:** Human-readable dump of compiled vertex hardware instructions and flow-control words.
- **Important symbols/configuration:** opcode name tables (`r300_vs_ve_ops`, `r300_vs_me_ops`), `r300_vertex_program_dump`.
- **Dependencies:** r300 regs/code/compiler structs.
- **Integration role:** Debugging and bring-up aid for vertex backend validation.
- **Risks:** Decode tables must stay synced with hardware encoding; otherwise debugging misleads.
- **Study notes:** Cross-check with `translate_vertex_program` encoding decisions.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r500_fragprog.c`
- **Purpose:** r500-specific fragment support: IF transform, swizzle caps, and machine-code dump helpers.
- **Important symbols/configuration:** `r500_transform_IF`, `r500_swizzle_caps`, `r500FragmentProgramDump`.
- **Dependencies:** compiler variable analysis APIs, r300 regs, utility/compiler headers.
- **Integration role:** Adapts generic RC IR to r500 ALU-result-based branch semantics and exposes diagnostics.
- **Risks:** IF rewrite safety analysis is conservative but complex; incorrect writer/reader assumptions can break control flow.
- **Study notes:** Follow `r500_transform_IF_instr` generic-vs-optimized path criteria for branch correctness.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r500_fragprog.h`
- **Purpose:** Public r500 fragment backend interface.
- **Important symbols/configuration:** r500 emit/dump entrypoints, swizzle caps export, IF transform declaration.
- **Dependencies:** `radeon_compiler.h`, `radeon_swizzle.h`.
- **Integration role:** Consumed by shared fragment compile pipeline for r500 mode.
- **Risks:** None significant.
- **Study notes:** Keep in sync with implementations and pass table usage.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r500_fragprog_emit.c`
- **Purpose:** Encodes RC fragment instructions into r500 native instruction packets including ALU/TEX/flow-control.
- **Important symbols/configuration:** `emit_paired`, `emit_tex`, `emit_flowcontrol`, `r500BuildFragmentProgramHwCode`; branch/loop bookkeeping structs.
- **Dependencies:** r500/r300 register bit macros, pair instruction IR, memory pool array reserve macro.
- **Integration role:** Final codegen for r500 fragment shaders, including full FC mode enable logic.
- **Risks:** Complex branch/loop patch-up and instruction packing; limit checks critical; semantic flags (`SEM_WAIT`, ALU result compare) easy to misuse.
- **Study notes:** Review FC emission with nested IF/loops and verify jump address patching paths.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/r500_nir_lower_fcsel.c`
- **Purpose:** NIR pass lowering expensive `fcsel` forms on r500 when three distinct temporaries would stress backend.
- **Important symbols/configuration:** `follow_modifiers`, `has_three_different_tmp_sources`, `r300_nir_lower_fcsel_r500`.
- **Dependencies:** NIR builder/pass framework, r300_nir helper declarations.
- **Integration role:** Pre-translation optimization to produce backend-friendlier `flrp`/comparison patterns.
- **Risks:** Heuristic source tracking may miss/non-optimally classify some cases (phi/intrinsic interactions).
- **Study notes:** Validate temp-source detection against modern NIR canonicalization changes.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_code.c`
- **Purpose:** Constant-list management utilities for compiler IR/code objects.
- **Important symbols/configuration:** init/copy/destroy, add APIs for generic/state/immediate constants, scalar packing and dedup, debug print.
- **Dependencies:** `radeon_program.h`, libc alloc/string/stdio.
- **Integration role:** Shared constant pool abstraction used by vertex/fragment compiler paths.
- **Risks:** `malloc` return not checked; scalar dedup uses direct float equality; copy assumes source valid.
- **Study notes:** Examine constant compaction/remap interactions with `rc_remove_unused_constants` pass.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_code.h`
- **Purpose:** Core hardware limits, enums, and code/constant data structures for r300-r500 compiler outputs.
- **Important symbols/configuration:** max instruction/temp/const macros, constant/state enums, external state struct, compiled code structs for fragment and vertex.
- **Dependencies:** `stdint.h`.
- **Integration role:** Shared schema between compiler passes, emitters, and driver upload paths.
- **Risks:** Hardware-limit constants drive many pass assumptions; mismatches can cause overflow or rejected shaders.
- **Study notes:** Use as reference map for all emitter bitfield and resource-limit checks.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_compiler.c`
- **Purpose:** Generic Radeon compiler framework: lifecycle, diagnostics, shared transforms, stats, and pass runner.
- **Important symbols/configuration:** `rc_init/destroy`, `rc_error/debug`, `rc_run_compiler(_passes)`, `rc_get_stats`, utility transforms for outputs, WPOS, FACE, validation.
- **Dependencies:** compiler utilities, dataflow, pair/regalloc/program modules, debug callback utilities.
- **Integration role:** Common infrastructure used by both vertex and fragment compilation pipelines.
- **Risks:** Transform helpers modify instruction streams in-place; control-flow-aware output duplication logic is subtle; stats are heuristic in places.
- **Study notes:** Verify each transform’s assumptions against pass order where it is invoked.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_compiler.h`
- **Purpose:** Public API and shared structs for Radeon legacy compiler subsystem.
- **Important symbols/configuration:** `struct radeon_compiler`, program type/debug/math flags, pass descriptor struct, vertex/fragment compiler wrappers, helper API declarations.
- **Dependencies:** `memory_pool.h`, `radeon_code.h`, `radeon_program.h`.
- **Integration role:** Central contract tying all compiler passes, backends, and callers together.
- **Risks:** Bitfield-heavy configuration and shared mutable state require strict initialization discipline (`rc_init`).
- **Study notes:** Good entry point for understanding subsystem architecture before diving into pass implementations.

