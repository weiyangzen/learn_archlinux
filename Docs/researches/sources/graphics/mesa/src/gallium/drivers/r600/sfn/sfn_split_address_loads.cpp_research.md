# Research: sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_split_address_loads.cpp

Source group: `group-021115-a71844a82935`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader.h`
- **Purpose:** Core SFN shader abstraction for r600 Gallium backend; owns NIR translation flow, IR block/instruction emission, IO metadata, flags, resource/atomic bookkeeping, and final shader-info export.
- **Important symbols/configuration:** `ShaderIO`/`ShaderInput`/`ShaderOutput`; `Shader::translate_from_nir`; stage hooks (`load_input`, `store_output`, `process_stage_intrinsic`, `do_scan_instruction`, `do_allocate_reserved_registers`); `Flags` bitset (`sh_uses_images`, `sh_mem_barrier`, etc.); `InstructionChain` for memory-order chaining.
- **Dependencies:** NIR (`nir_shader`, intrinsic/CF nodes), r600 shader structs/keys/chip family enums, SFN IR instruction classes/factory/live-range evaluator, custom allocators.
- **Integration role:** Base class all stage-specific shaders inherit; central contract for scan → allocate → lower intrinsics → finalize → fill `r600_shader`.
- **Risks:** Heavy statefulness (many mutable members), strict virtual hook correctness requirements, typo in enum (`sh_disble_sb`), many assert/`UNREACHABLE` paths can hard-fail on unexpected NIR patterns.
- **Study notes:** Read this first to understand lifecycle and shared invariants before diving into stage files.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_cs.cpp`
- **Purpose:** Compute-shader stage implementation details.
- **Important symbols/configuration:** `do_allocate_reserved_registers` pins local invocation/workgroup IDs; `process_stage_intrinsic` handles `load_local_invocation_id`, `load_workgroup_id`, `load_workgroup_size`, `load_num_workgroups`; `emit_load_from_info_buffer` fetches from `R600_BUFFER_INFO_CONST_BUFFER`.
- **Dependencies:** `AluInstr`, `LoadFromBuffer`, value factory pinning/vec destinations, NIR intrinsic enums.
- **Integration role:** Supplies CS-specific intrinsic lowering and sets `processor_type = MESA_SHADER_COMPUTE`.
- **Risks:** `do_scan_instruction` is effectively no-op (`false`), so CS feature discovery relies on generic/base handling only; info-buffer offsets are magic constants.
- **Study notes:** Trace constant-buffer layout assumptions (`offset 0`, `16`) against backend ABI docs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_cs.h`
- **Purpose:** CS class declaration and stage contract bindings.
- **Important symbols/configuration:** `ComputeShader` overrides stage hooks and `image_size_const_offset`; stores pinned regs (`m_workgroup_id`, `m_local_invocation_id`) and lazy `m_zero_register`.
- **Dependencies:** `sfn_shader.h` base APIs.
- **Integration role:** Keeps CS isolated from generic VS/FS/GS/TES IO model; explicitly rejects regular input/output intrinsics.
- **Risks:** `UNREACHABLE` guards mean any unexpected lowering path to `load_input`/`store_output` crashes; typo in message text (`bno`).
- **Study notes:** Confirm upstream NIR lowering guarantees no generic IO intrinsics reach CS.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_fs.cpp`
- **Purpose:** Fragment-shader lowering, interpolation handling, pixel export generation, and FS-specific system value support.
- **Important symbols/configuration:** `load_input`, `load_interpolated_input`, `emit_export_pixel`, `do_finalize`; barycentric helper `barycentric_ij_index`; chip split via `FragmentShaderR600` vs `FragmentShaderEG`; sample mask/id/helper invocation paths.
- **Dependencies:** ALU/TEX/FETCH/EXPORT SFN instructions, NIR FS intrinsics/io semantics, chip-class conditionals (`ISA_CC_EVERGREEN` boundary).
- **Integration role:** Converts NIR FS IO/intrinsics into hardware-specific interpolator usage and export packets; writes FS metadata (`ps_color_export_mask`, discard usage, RAT base, etc.).
- **Risks:** Many hardware-specific hacks/workarounds (export mask padding to avoid hangs, dual-source blend forcing); heavy reliance on constant indices and asserts; complex interpolation code paths are error-prone.
- **Study notes:** Validate behavior around `FRAG_RESULT_COLOR` vs `FRAG_RESULT_DATA*`, centroid/sample modes, and pre-evergreen finalize workaround.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_fs.h`
- **Purpose:** FS class hierarchy and chip-specific extension points.
- **Important symbols/configuration:** Abstract hardware hooks (`allocate_interpolators_or_inputs`, `load_input_hw`, etc.); shared FS state for exports/interpolators/system regs; EG-specific `Interpolator` and interpolation helpers.
- **Dependencies:** Base `Shader`, `ExportInstr`, register/value classes.
- **Integration role:** Encapsulates shared FS policy with hardware-specialized subclasses.
- **Risks:** Large mutable state surface increases coupling between scan/allocation/lowering/finalize phases.
- **Study notes:** Map each mutable field to where it is set/consumed to avoid ordering bugs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_gs.cpp`
- **Purpose:** Geometry-shader lowering including per-vertex input fetch, ring writes, emit/cut handling, and adjacency fix path.
- **Important symbols/configuration:** `process_store_output`, `process_load_input`, `emit_vertex`, `emit_load_per_vertex_input`, `emit_adj_fix`; reserved pinned regs for indirect vertex offsets (`R600_GS_VERTEX_INDIRECT_TOTAL`).
- **Dependencies:** NIR GS intrinsics, ring-buffer fetch/write instructions (`LoadFromBuffer`, `MemRingOutInstr`, `EmitVertexInstr`), chip-class conditionals.
- **Integration role:** Bridges VS→GS ring protocol and GS output emission; updates GS shader info (`ring_item_sizes`, clip masks).
- **Risks:** Frequent assumptions of const indices, implicit ring offset math (`16 * driver_location`), streamout accumulation map lifecycle sensitivity.
- **Study notes:** Follow `m_streamout_data` lifecycle around `emit_vertex` carefully; it drives correctness of per-stream output sequencing.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_gs.h`
- **Purpose:** GS class declaration and state.
- **Important symbols/configuration:** stage hooks, ring/export bookkeeping (`m_export_base`, `m_ring_item_sizes`, `m_streamout_data`), adjacency-fix flag from shader key.
- **Dependencies:** Base `Shader`, export instruction types.
- **Integration role:** Defines GS-specific resource layout and lowering responsibilities.
- **Risks:** `UNREACHABLE` for generic IO means lowering pipeline assumptions must hold.
- **Study notes:** Cross-check member initialization defaults with `do_allocate_reserved_registers` expectations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_tess.cpp`
- **Purpose:** Tessellation control/evaluation stage implementations.
- **Important symbols/configuration:** `TCSShader` handles primitive/invocation/patch IDs and tess factor writes (`WriteTFInstr`); `TESShader` extends `VertexStageShader`, loads tess coord/IDs, delegates output handling to `VertexExportStage` variant.
- **Dependencies:** NIR tess intrinsics, vertex-export machinery from VS module, shader-key toggles (`tes.as_es`, `vs.as_gs_a`, `tcs.prim_mode`).
- **Integration role:** Connects tess stages to existing vertex export infrastructure and sets tess metadata in `r600_shader`.
- **Risks:** Narrow intrinsic coverage; unsupported/unaltered paths rely on prior lowering; ownership of `m_export_processor` lifetime not shown here.
- **Study notes:** TES reuses VS export logic heavily, so review VS export classes to understand TES output behavior.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_tess.h`
- **Purpose:** Declarations for `TCSShader` and `TESShader`.
- **Important symbols/configuration:** TCS system-value registers; TES tess-coord/patch/primitive registers and `VertexExportStage*`.
- **Dependencies:** `sfn_shader_vs.h` for shared vertex-stage/export infrastructure.
- **Integration role:** Declares tess stage contract and overridable hooks.
- **Risks:** Explicit `UNREACHABLE` on generic IO paths; raw pointer export stage requires correct ownership discipline.
- **Study notes:** Verify ctor/dtor ownership semantics for `m_export_processor` in implementation/destruction path.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_vs.cpp`
- **Purpose:** Vertex shader lowering plus polymorphic export backends for FS/GS/TCS.
- **Important symbols/configuration:** `VertexStageShader` stream-buffer mask; `VertexExportStage` abstraction; `VertexExportForFs` (pos/param exports + streamout), `VertexExportForGS` (ring writes), `VertexExportForTCS` (LS stub); `VertexShader` input scan/load and sysvalue handling.
- **Dependencies:** NIR VS intrinsics, stream-output metadata (`pipe_stream_output_info`), GS input signature (`r600_shader`), ALU/EXPORT/MEM instructions.
- **Integration role:** Central producer-side output routing for most graphics pipeline combinations.
- **Risks:** Complex branching by location/semantics/chip path; many asserts on indirect outputs and streamout limits; one unreachable `return false` after `return emit_varying_param` is dead code.
- **Study notes:** Build a matrix (as_es/as_ls/as_gs_a + so enabled) to reason about which export class is active.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader_vs.h`
- **Purpose:** Declarations for VS and export strategy classes.
- **Important symbols/configuration:** `VertexStageShader` primitive ID + stream mask; abstract `VertexExportStage`; concrete export classes and per-mode state.
- **Dependencies:** Base shader/value systems and r600 shader structs.
- **Integration role:** API boundary separating core VS lowering from backend-specific export emission.
- **Risks:** Multiple strategy classes share mutable parent state; subtle coupling can emerge without strong invariants.
- **Study notes:** Track which methods are called during finalize to ensure last-export flags and metadata are always set.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_split_address_loads.cpp`
- **Purpose:** Post-lowering pass to materialize indirect address/index register loads (`AR`, `IDX0/1`) and attach ordering dependencies.
- **Important symbols/configuration:** `AddressSplitVisitor`; `load_ar`, `load_index_register_{eg,ca}`, `reuse_loaded_idx`, `pick_idx`; dependency collector (`CollectDeps`) for ALU source ancestry.
- **Dependencies:** Full SFN IR visitor system, chip-class distinction (`< CAYMAN` vs Cayman), value factory address/index registers.
- **Integration role:** Normalizes indirect addressing for hardware requirements and scheduler correctness.
- **Risks:** Stateful per-block mutation while iterating (insertion + dependency rewiring) is fragile; `m_prev_non_alu` not reset per block may over-constrain deps across blocks; heavy reliance on instruction indices/block ids.
- **Study notes:** Re-check dependency direction logic in `CollectDeps` and final reindexing after insertions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_split_address_loads.h`
- **Purpose:** Public declaration of address-splitting optimization pass.
- **Important symbols/configuration:** `bool split_address_loads(Shader& sh);`
- **Dependencies:** `sfn_shader.h`.
- **Integration role:** Pipeline hook for invoking the pass after initial IR generation.
- **Risks:** Header itself minimal; behavior risk sits entirely in cpp pass ordering assumptions.
- **Study notes:** Identify where this pass is scheduled relative to scheduling/register allocation passes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_valuefactory.cpp`
- **Purpose:** Concrete implementation of virtual/register value allocation, lookup, serialization parsing, literal/inline constant caching, and live-range map preparation.
- **Important symbols/configuration:** `allocate_registers` (array packing + channel balancing), pinned/temp allocators, `dest/src` resolution, string parsers (`dest_from_string`, `src_from_string`, array parsing), address/index register singletons, `prepare_live_range_map`, shader-array info export.
- **Dependencies:** NIR defs/intrinsics, `VirtualValue` hierarchy, register key hashing, logging.
- **Integration role:** Core allocator/mapper used by every lowering stage and optimization pass.
- **Risks:** Parsing paths are assert-heavy and permissive in mixed legacy formats; manual key/pool management is easy to misuse; `get_shader_info` loop appears to write `sh_info->arrays->...` without advancing pointer (potential bug).
- **Study notes:** Validate array allocation/export paths with unit tests, especially indirect arrays and string round-trips.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_valuefactory.h`
- **Purpose:** Declares `ValueFactory`, register-key model, channel-usage heuristic, and live-range container.
- **Important symbols/configuration:** `RegisterKey` packed union/hash; `EValuePool`; `ChannelCounts::least_used`; `LiveRangeMap` API; address/index accessors (`addr`, `idx_reg`).
- **Dependencies:** NIR, virtual-value types, custom allocator containers.
- **Integration role:** Shared allocator interface for translators, optimizers, and register-liveness prep.
- **Risks:** Packed union/hash assumptions are architecture-sensitive; pool misuse can silently alias keys.
- **Study notes:** Keep a mental model of key-space (`vp_ssa` vs `vp_register` vs `vp_array`) when debugging missing source lookups.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_virtualvalues.cpp`
- **Purpose:** Implements value-type hierarchy behavior: equality, printing/parsing, use/def tracking, readiness checks, array indirection semantics, constant checks.
- **Important symbols/configuration:** `VirtualValue::equal_to`; `Register` parent/use sets; `RegisterVec4`; `InlineConstant`/`LiteralConstant`/`UniformValue` parsing; `LocalArray` + `LocalArrayValue` indirect addressing and readiness rules.
- **Dependencies:** Instruction interfaces (`Instr`, ALU helpers), value factory for parsing-linked construction, util math/macros.
- **Integration role:** Semantic foundation for all IR operands and dependency scheduling decisions.
- **Risks:** Subtle correctness issues in equality and readiness can cascade into optimizer miscompiles; heavy assert usage for malformed strings/unsupported forms.
- **Study notes:** Focus on `LocalArray::element` indirect-constant folding and `Register::ready` behavior; these drive many ordering constraints.

## FILE: `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_virtualvalues.h`
- **Purpose:** Type declarations for all SFN virtual values and visitors.
- **Important symbols/configuration:** `Pin` policy enum; `VirtualValue` base; `Register` flags (`ssa`, `pin_start`, `pin_end`, `addr_or_idx`); `AddressRegister`; `RegisterVec4`; constant/uniform classes; `LocalArray`/`LocalArrayValue`; visitor interfaces.
- **Dependencies:** ALU defines, memory pool allocator, STL containers.
- **Integration role:** Core IR operand type system used across translator, optimization, scheduling, and printing/parsing.
- **Risks:** Many behaviors encoded in pin/flag combinations; incorrect pin transitions can break allocator/scheduler assumptions.
- **Study notes:** Treat pin semantics (`pin_chan/group/chgr/free/array/fully`) as a central invariant set when analyzing register-allocation behavior.

