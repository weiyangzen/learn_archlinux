# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_analysis_performance.cpp

Source group: `group-021471-b58a8bab7b17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_analysis.cpp`
- **Purpose:** Implements core analysis objects: immediate dominator tree (`brw_idom_tree`), instruction-pointer block ranges (`brw_ip_ranges`), and register-pressure estimate (`brw_register_pressure`).
- **Important symbols/config:**
  - `brw_idom_tree::brw_idom_tree()` uses Cooper-Harvey-Kennedy iterative IDOM algorithm over CFG blocks.
  - `intersect()` depends on block numbering being reverse-postorder-like (`block->num` increasing through CFG order).
  - `brw_ip_ranges` maps each block to contiguous instruction IP ranges.
  - `brw_register_pressure` accumulates `regs_live_at_ip` from live intervals + payload lifetime (`calculate_payload_ranges`).
- **Dependencies:** `brw_cfg`, `brw_shader`, `brw_live_variables` analysis, allocation metadata (`alloc.count`, `alloc.sizes`, `first_non_payload_grf`).
- **Integration role:** Provides reusable analysis inputs for scheduling/perf decisions and register allocation heuristics.
- **Risks/study notes:** `dump()` assumes `parents[i]` non-null; `validate()` for IDOM/register pressure is effectively stubbed elsewhere (always true), reducing debug safety.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_analysis.h`
- **Purpose:** Declares analysis framework and analysis result types for BRW IR.
- **Important symbols/config:**
  - `brw_analysis_dependency_class` bitmask drives cache invalidation granularity.
  - `template<class T, class C> class brw_analysis` provides lazy compute + invalidate-on-dependency-change.
  - Analysis structs/classes: `brw_idom_tree`, `brw_ip_ranges`, `brw_register_pressure`, `brw_def_analysis`, `brw_live_variables`, `brw_performance`.
  - Utility range helpers (`brw_range`, `merge`, `overlaps`, `intersect`, `clip_end`).
- **Dependencies:** CFG (`bblock_t`), instruction model (`brw_inst`), bitset utilities.
- **Integration role:** Central contract for all shader IR analyses; consumers call `.require()` and producers invalidate via dependency classes.
- **Risks/study notes:** Some validations are marked `FINISHME` and return true, so correctness checks are incomplete in debug builds.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_analysis_def.cpp`
- **Purpose:** Opportunistic SSA-def analysis over VGRFs (`brw_def_analysis`), identifying registers that behave as single dominating defs.
- **Important symbols/config:**
  - Sentinel `UNSEEN` tracks never-written-yet registers.
  - `update_for_reads()` invalidates defs on pre-write use, non-dominating use, unsupported side deps (acc/addr/flags).
  - `fully_defines()` requires full write size and no partial write.
  - Fixed-point pruning loop removes defs whose sources are not SSA defs.
- **Dependencies:** IDOM analysis (`v->idom_analysis.require()`), CFG walk macros, instruction semantics (opcodes, implicit acc/flag behavior).
- **Integration role:** Enables optimization passes that need fast “definition provenance” without full SSA conversion.
- **Risks/study notes:** Scope intentionally narrow (no flags/acc/address tracking as defs); `validate()` currently returns true only.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_analysis_liveness.cpp`
- **Purpose:** Computes per-component and per-VGRF liveness ranges and block-level dataflow (`use/def/livein/liveout/defin/defout`).
- **Important symbols/config:**
  - `setup_def_use()` builds local use/def facts at component granularity.
  - `compute_live_variables()` performs iterative forward (`defin/defout`) then reverse (`livein/liveout`) propagation.
  - `compute_start_end()` extends intervals by block entry/exit liveness.
  - `vars_interfere()` / `vgrfs_interfere()` use `clip_end(...,1)` to allow write-at-start/read-at-end adjacency.
- **Dependencies:** CFG traversal, register read/write width helpers, `brw_ip_ranges` analysis, bitset macros.
- **Integration role:** Feeds register pressure, interference, and allocation/scheduling decisions.
- **Risks/study notes:** Complexity scales with `num_vars * num_blocks`; correctness depends on accurate `regs_read/regs_written` and CFG physical/logical divergence modeling.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_analysis_performance.cpp`
- **Purpose:** Static performance estimator for BRW shaders (latency + throughput), modeling front-end/back-end units and dependency timing.
- **Important symbols/config:**
  - Internal enums: `intel_eu_unit`, `intel_eu_dependency_id`.
  - `instruction_info` extracts instruction features; `instruction_desc()` maps opcodes/SEND SFIDs to timing coefficients.
  - `state` tracks unit readiness, dependency readiness, unit busy time, path weight.
  - `issue_inst()` models stalls, execution, and dependency publication (including SWSB SBID).
  - `calculate_threads_per_eu()` uses pre-RA liveness register pressure if post-RA `grf_used` unavailable.
- **Dependencies:** ISA/device info, opcode model, CFG order, register pressure analysis.
- **Integration role:** Used by compile-mode selection heuristics (e.g., SIMD width choice in FS path).
- **Risks/study notes:** Many timings marked `XXX` (heuristic/low-confidence); uses linear approximations and simplified divergence weights, so estimates are comparative, not cycle-accurate.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_asm.c`
- **Purpose:** BRW assembler frontend orchestration: parse assembly, resolve labels, validate/compact, emit binary.
- **Important symbols/config:**
  - `brw_asm_label` tracks label definition and pending JIP/UIP fixups.
  - `brw_postprocess_labels()` patches branch offsets and reports unknown labels.
  - `brw_assemble()` pipeline: init ISA/codegen/parser → `yyparse` → label patch → disasm info/validation → optional compaction/dump.
  - Flags: `BRW_ASSEMBLE_COMPACT`, `BRW_ASSEMBLE_DUMP`.
- **Dependencies:** lexer/parser (`yyparse`, scanner functions), codegen/disasm/validation utilities, Mesa hash table + dynarray + ralloc.
- **Integration role:** Library API backing standalone tool and likely tests/debug workflows.
- **Risks/study notes:** Error reporting mostly stderr and boolean exits; TODO notes FILE-based input could be modernized.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_asm.h`
- **Purpose:** Public C API surface for assembler usage.
- **Important symbols/config:** `brw_assemble_result {bin, bin_size}`, `brw_assemble_flags`, `brw_assemble(...)`.
- **Dependencies:** `intel_device_info`, standard `FILE*`.
- **Integration role:** Stable entry point for tools/clients assembling BRW ISA text.
- **Risks/study notes:** Ownership/lifetime of `result.bin` depends on caller-provided `mem_ctx`; caller must manage context lifespan.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_asm_internal.h`
- **Purpose:** Internal parser/lexer shared structures and declarations for assembler grammar.
- **Important symbols/config:**
  - `brw_asm_parser` state (device, codegen, labels, scanner, error state).
  - Parse-time helper structs: `condition`, `predicate`, `instoption`, `options`, `msgdesc`.
  - `brw_last_inst` macro simplifies mutation of last emitted instruction.
- **Dependencies:** EU/register headers, `intel_device_info`, list/hash infrastructure.
- **Integration role:** Contract between generated lexer/parser and assembler backend helpers.
- **Risks/study notes:** Bitfield-heavy parse options are compact but can be brittle across syntax/ISA evolution.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_asm_tool.c`
- **Purpose:** CLI tool (`main`) for assembling BRW assembly files to binary/hex/C-literal.
- **Important symbols/config:**
  - Options: `--gen`, `--type`, `--output`, `--compact`.
  - `i965_asm_init()` resolves platform name→PCI→`intel_device_info`; requires gfx ver >= 9.
  - Output modes via `print_instruction()` with compact/non-compact instruction size handling.
- **Dependencies:** `brw_assemble()` API, device-info lookup helpers, getopt.
- **Integration role:** Developer utility for offline assembly, debugging, artifact generation.
- **Risks/study notes:** Opens output with `"w"` even for binary mode; on non-POSIX text-mode platforms this can corrupt binary output.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_builder.cpp`
- **Purpose:** Implements helper routines built on `brw_builder`: component shuffle/unshuffle, sample-mask predication, payload/barycentric fetch helpers, FS dynamic config checks.
- **Important symbols/config:**
  - `shuffle_src_to_dst()` handles type-width mismatch mapping with overlap asserts.
  - `brw_sample_mask_reg()` path differs by stage/gen and `uses_kill`.
  - `brw_emit_predicate_on_sample_mask()` combines existing predicate with sample mask when required.
  - `brw_fetch_payload_reg()`/`brw_fetch_barycentric_reg()` stitch payload lanes for wider dispatch.
- **Dependencies:** builder/instruction abstractions, shader stage/prog_data, device version behavior.
- **Integration role:** Shared low-level codegen utilities used by stage compilers.
- **Risks/study notes:** Correctness depends on precise regioning/stride math; overlap assertions guard subtle data hazards.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_builder.h`
- **Purpose:** Main IR instruction builder class for constructing and inserting BRW IR instructions.
- **Important symbols/config:**
  - Cursor/block insertion model (`at_start`, `before`, `after`, etc.).
  - Execution controls (`group`, `quarter`, `exec_all`, `uniform`, `scalar_group`).
  - Register allocation helpers (`vgrf`, `vaddr`, null regs), generic/algebraic emit APIs, control-flow emitters.
  - Specialized helpers: `emit_uniformize`, `LOAD_PAYLOAD`, `VARYING_PULL_CONSTANT_LOAD`, `BROADCAST`, `LOAD_REG`.
  - Private fixups for unsupported encodings (`fix_unsigned_negate`, `fix_3src_operand`).
- **Dependencies:** `brw_shader`, `brw_inst`, opcode/register typing utilities, CFG block lists.
- **Integration role:** Core abstraction layer all shader stage lowerings use to generate BRW IR safely.
- **Risks/study notes:** Some behavior encoded via assertions (dispatch width, region legality); misuse can silently produce invalid IR in non-assert builds.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_cfg.cpp`
- **Purpose:** Builds, mutates, and validates BRW control-flow graph from linear instruction list.
- **Important symbols/config:**
  - CFG construction in `cfg_t::cfg_t(...)` handles IF/ELSE/ENDIF and DO/WHILE/BREAK/CONTINUE with explicit logical/physical edges for divergence modeling.
  - `bblock_t::remove()` preserves non-empty block invariant by converting sole instruction to NOP.
  - `cfg_t::remove_block()` rewires predecessor/successor links and preserves strongest edge semantics.
  - Debug `validate()` checks bidirectional edge consistency, uniqueness, block invariants, instruction counts.
- **Dependencies:** IR opcodes, block link structures, list/ralloc utilities.
- **Integration role:** Foundational structure consumed by virtually all analyses and optimization passes.
- **Risks/study notes:** Divergence edge modeling is subtle and essential for correct liveness/interference; bugs here propagate widely.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_cfg.h`
- **Purpose:** CFG data structures, edge semantics, and iteration macros.
- **Important symbols/config:**
  - `bblock_link_kind` (`logical`, `physical`) with ordering rule (`logical` implies physical semantics).
  - `bblock_t` container for instructions + parent/child edges + block numbering.
  - `cfg_t` lifecycle, block management, validation API.
  - Rich iteration macros (`foreach_block`, `foreach_block_reverse`, `foreach_block_and_inst`, etc.).
- **Dependencies:** BRW instruction list types, C++ build.
- **Integration role:** Public internal API for passes traversing/modifying CFG and instructions.
- **Risks/study notes:** Macro-based iteration is convenient but easy to misuse with `break`/control-flow assumptions.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_bs.cpp`
- **Purpose:** Compile path for ray-tracing BS shaders, including optional resume shaders and SBT metadata emission.
- **Important symbols/config:**
  - `brw_bsr(...)` packs resume metadata (`offset`, SIMD, local arg offset, register blocks).
  - `run_bs()` pipeline: payload setup → NIR lower (`brw_from_nir`) → terminate/cfg/opt → curb setup → RA/workarounds.
  - `compile_single_bs()` fixes dispatch width (8 pre-Xe2, 16 on Xe2+), emits code, fills `bsr` or `grf_used`.
  - `brw_compile_bs()` compiles main + resume shaders, verifies constant data identity, appends const data and resume SBT.
- **Dependencies:** shader pipeline helpers, generator, pass tracker/NIR transforms, device/version policy.
- **Integration role:** Produces executable code + resume table for RT pipeline stages.
- **Risks/study notes:** Assumes resume shaders share identical constant data; mismatch is asserted, not gracefully handled.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_cs.cpp`
- **Purpose:** Compute shader compilation pipeline with SIMD-variant exploration/selection and payload/push-constant setup.
- **Important symbols/config:**
  - `brw_cs_fill_push_const_info()` splits cross-thread vs per-thread push constants (platform/subgroup-index aware).
  - `run_cs()` mirrors stage pipeline (NIR→CFG→opt→RA).
  - `brw_nir_uses_sampler()` scans NIR for sampler-dependent ops.
  - `brw_compile_cs()` estimates pressure, decides which SIMD widths to compile, applies key per width, selects best successful variant, emits binaries and constant data.
- **Dependencies:** NIR passes/utilities, SIMD selection helpers, generator/stats, device info.
- **Integration role:** Main CS backend entry coordinating quality/perf tradeoffs across widths.
- **Risks/study notes:** Heuristics (pressure thresholds, spilling policy) can affect compile robustness/perf unpredictably across workloads.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_fs.cpp`
- **Purpose:** Fragment shader compilation pipeline, including interpolation setup, FB writes, URB input mapping, coarse/persample behavior, and multi-SIMD/multipolygon variant selection.
- **Important symbols/config:**
  - FB write emission (`brw_emit_single_fb_write`, `brw_do_emit_fb_writes`, null-RT fallback).
  - Interpolation and pixel-center setup (`brw_emit_interpolation_setup`) with extensive gen- and mode-specific payload math.
  - Program-data population (`brw_nir_populate_fs_prog_data`) derives kill/omask/depth/stencil/barycentric/coarse/persample flags.
  - Attribute remap (`remap_attr_reg`) handles ATTR layout differences, including multipolygon and Gfx20+ packing.
  - Variant compilation logic explores SIMD8/16/32 and multipolygon modes, uses perf analysis to accept/reject higher widths.
- **Dependencies:** NIR lowering, key/prog_data, payload layout, builder/cfg/opt/RA/generator/perf analysis.
- **Integration role:** Most complex stage compiler; bridges API semantics, hardware payload layout, and performance heuristics.
- **Risks/study notes:** Highly branchy platform/workaround matrix; small regressions in mode gating (coarse pixel, dual-source, mesh inputs, ray queries) can cause hangs or silent miscompiles.

