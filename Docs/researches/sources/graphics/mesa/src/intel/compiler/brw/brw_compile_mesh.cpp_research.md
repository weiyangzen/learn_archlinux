# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_compile_mesh.cpp

Source group: `group-021472-611683145b05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_gs.cpp`
- Purpose: Compiles NIR geometry shaders into Intel backend IR/assembly and fills `brw_gs_prog_data` (topology, URB sizing, control-data format, dispatch metadata).
- Important symbols/configuration: `gl_prim_to_hw_prim`, `brw_emit_gs_thread_end`, `run_gs`, `brw_compile_gs`; control-data decisions via `nir->info.gs.output_primitive`, `uses_end_primitive`, `active_stream_mask`; `static_vertex_count` path vs dynamic count path.
- Dependencies: `brw_nir_*` lowering/optimization, VUE mapping (`brw_compute_vue_map`), URB lowering (`brw_nir_lower_deferred_urb_writes`), backend pipeline (`brw_from_nir`, CFG/opt/regalloc, `brw_generator`).
- Integration role: Stage-specific bridge between generic NIR pipeline and GS hardware packet/layout constraints (control header, output vertex size, URB entry limits, primitive topology encoding).
- Risks: URB size overflow returns `NULL`; subtle correctness coupling around control header bits and `starting_urb_offset`; EOT tagging fallback behavior depends on last URB write availability.
- Study notes: Trace `control_data_bits_per_vertex` and `control_data_header_size_hwords` into `starting_urb_offset`; compare static vs dynamic vertex-count end-of-thread writes.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_mesh.cpp`
- Purpose: Implements both Task (`brw_compile_task`) and Mesh (`brw_compile_mesh`) compilation flows, including task payload/TUE lowering, mesh output/MUE layout, SIMD variant selection, and final codegen.
- Important symbols/configuration: `BRW_PER_TASK_DATA_START_DW`, `brw_nir_lower_launch_mesh_workgroups`, `brw_nir_lower_tue_outputs/inputs`, `brw_compute_mue_map`, `brw_nir_initialize_mue`, index packing (`BRW_INDEX_FORMAT_U888X` vs `U32`), `brw_mesh_autostrip_enable`, workaround paths `wa_18019110168` and `16020916187`.
- Dependencies: Heavy NIR transformation chain (`nir_lower_task_shader`, `brw_nir_lower_mesh_outputs`, CS intrinsic lowering, URB intrinsic lowering/vectorization/offset opts), SIMD heuristic utilities (`brw_simd_*`), backend compiler/codegen.
- Integration role: Core compiler glue for modern mesh/task pipeline semantics, mapping API shader I/O into hardware TUE/MUE memory layout and per-platform workarounds.
- Risks: Incorrect primitive-count/index handling can corrupt URB memory; packing eligibility logic is conservative but complex; autostrip enablement depends on const-analysis of per-primitive stores; multiple HW workaround branches increase regression surface.
- Study notes: Follow dataflow of `prog_data->map` and `prog_data->index_format`; verify how per-primitive offsets are computed/overwritten with WA remapping; inspect SIMD loop short-circuit behavior on Xe3+.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_tcs.cpp`
- Purpose: Compiles tessellation control shaders, including TCS-specific input/output lowering, dispatch mode setup (single-patch vs multi-patch), URB sizing, and thread termination behavior.
- Important symbols/configuration: `get_patch_count_threshold`, `brw_emit_tcs_thread_end`, `fix_single_patch_thread_dispatch`, `lower_single_patch_invocation_id`, `prog_data->instances`, `patch_count_threshold`, `include_primitive_id`.
- Dependencies: Tess/NIR utilities (`intel_nir_lower_patch_vertices_in`, `brw_nir_lower_tcs_inputs/outputs`), VUE mapping (`brw_compute_tess_vue_map`), backend pipeline and generator.
- Integration role: Encodes generation-dependent TCS dispatch semantics and payload behavior into program data used by fixed-function tessellation stages.
- Risks: Single-patch path rewrites invocation semantics; mismatch with hardware expectations would break indexing/output writes; EOT write path differs by generation (`reversed`, Gfx20+ offset handling).
- Study notes: Compare code paths guarded by `intel_use_tcs_multi_patch(devinfo)`; confirm URB size formula against per-patch/per-vertex slot counts.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_tes.cpp`
- Purpose: Compiles tessellation evaluation shaders and fills TES prog_data, including tess input mapping, output VUE mapping, and tessellation mode metadata propagation.
- Important symbols/configuration: `run_tes`, `brw_fill_tess_info_from_shader_info`, `brw_compile_tes`; optional external `input_vue_map` override; `include_primitive_id`; fixed `INTEL_DISPATCH_MODE_SIMD8`.
- Dependencies: Tess lowerings (`brw_nir_lower_tes_inputs`, `intel_nir_lower_patch_vertices_tes`), generic VUE output lowering, deferred URB write lowering, backend compile/codegen.
- Integration role: TES stage compiler entrypoint connecting linked tess interface metadata to backend execution and URB layout.
- Risks: Input VUE map mismatch when `params->input_vue_map` is supplied; DS output size overflow emits explicit error; tess info correctness depends on `shader_info` fields.
- Study notes: Track how `key->separate_tess_vue_layout` affects map construction; verify dispatch assumptions (always SIMD8 here).

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compile_vs.cpp`
- Purpose: Compiles vertex shaders, performs VS I/O lowering/packing, computes payload/URB read lengths, and emits final assembly.
- Important symbols/configuration: `run_vs`, `brw_compile_vs`; `vf_component_packing`, `no_vf_slot_compaction`; system-value slot accounting (`FIRST_VERTEX`, `BASE_INSTANCE`, `DRAW_ID`, etc.); `brw_nir_pack_vs_input`.
- Dependencies: NIR key/lowering/postprocess passes, VUE map computation, deferred URB write lowering, backend compile and generator.
- Integration role: Converts API vertex input layout and system-value requirements into hardware payload shape and URB entry sizing.
- Risks: Incorrect attribute-slot counting or packing metadata can desync with `3DSTATE_VERTEX_ELEMENTS`; assertion ties `no_vf_slot_compaction` to component packing assumptions.
- Study notes: Review how `nr_attribute_slots`, `nr_packed_regs`, and `urb_read_length` are derived; check reuse of URB entry for both VS inputs/outputs (`MAX2` sizing logic).

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compiler.c`
- Purpose: Creates/configures `brw_compiler`, defines baseline NIR compiler options, platform-dependent lowering toggles, cache config hashing, prog key/data sizing helpers, reloc writer, and PTL register-block mapping.
- Important symbols/configuration: `brw_scalar_nir_options`, `brw_compiler_create`, `brw_get_compiler_config_value`, `brw_prog_data_size`, `brw_prog_key_size`, `brw_write_shader_relocs`, `ptl_register_blocks`.
- Dependencies: Intel device info/capabilities, NIR option enums/lowering flags, debug env options (`INTEL_*`), ISL storage-format helpers, shader relocation encoding (`brw_update_reloc_imm`).
- Integration role: Central compiler policy hub used by all stage compile entrypoints; drives both front-end lowering behavior and back-end compile heuristics (e.g., register pressure threshold).
- Risks: Option matrix is generation-sensitive; wrong lowering flags can create widespread miscompiles; config-hash omissions can poison disk cache compatibility.
- Study notes: Focus on `devinfo->ver`/`verx10` conditionals and how they alter NIR behavior and SIMD heuristics; inspect storage-format lowering assertions per platform.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_compiler.h`
- Purpose: Primary public/internal interface for Intel BRW shader compiler: stage keys, stage prog_data structs, compile parameter structs, helper inlines, and compile function declarations.
- Important symbols/configuration: `brw_compiler` struct, `brw_base_prog_key` and per-stage keys, `brw_stage_prog_data` + per-stage prog_data (`vs/tcs/tes/gs/fs/cs/task/mesh`), VUE/MUE/TUE map structs, dispatch/push-constant helpers.
- Dependencies: Mesa shader enums, device info, NIR options/types, Intel shader enums, utility headers/macros.
- Integration role: Contract layer shared by driver state upload, shader cache keying, per-stage compilers, and runtime dispatch setup.
- Risks: Bitfield/padding layout must remain deterministic (`memcmp` keying); struct evolution can break cache ABI/restore behavior if not synchronized.
- Study notes: Map key fields to specialization points in compile files; map prog_data fields to hardware programming consumers (URB, SBE, walker, task/mesh state).

### `sources/graphics/mesa/src/intel/compiler/brw/brw_disasm.c`
- Purpose: Full EU instruction disassembler with descriptor decoding, operand formatting, control-flow label handling, send-message interpretation, and validation-oriented output helpers.
- Important symbols/configuration: `brw_disassemble_inst`, `brw_disassemble_find_end`, `brw_disassemble_with_errors`, `brw_disassemble_with_lineno`; large decode tables (opcode controls, SFID/message types, LSC enums), formatting helpers (`dest/src*`, `imm`, `swsb`).
- Dependencies: ISA metadata (`brw_opcode_desc`, `brw_eu_inst_*` accessors), device-generation conditionals, label utilities (`brw_label_assembly`), validator integration (`brw_validate_instructions`).
- Integration role: Debugging/diagnostics backbone for backend codegen verification, annotation dumps, and human-readable shader assembly output.
- Risks: High complexity and generation branching can lead to stale/incorrect decode for new opcodes or descriptors; many assumptions around send encoding and split-send fields.
- Study notes: Follow control path for send decoding first (most complex); then study operand formatters by mode (`align1/align16/3src/dpas`).

### `sources/graphics/mesa/src/intel/compiler/brw/brw_disasm.h`
- Purpose: Public header for disassembly APIs and string helpers.
- Important symbols/configuration: Function declarations for instruction disassembly, label creation/lookup, error/lineno dumps, and LSC enum-to-string helpers.
- Dependencies: Forward declarations for ISA/instruction structs; C/C++ linkage guards.
- Integration role: Interface consumed by debug tooling and by `brw_disasm_info.cpp`.
- Risks: API signatures are lightweight, but caller misuse (wrong start/end offsets, wrong ISA) will produce invalid disassembly.
- Study notes: Pair with `brw_disasm.c` for behavior details; header mostly defines surface area, not policy.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_disasm_info.cpp`
- Purpose: Builds and manages instruction-group metadata for annotated disassembly (CFG block boundaries, annotations, inserted validation errors), and emits grouped assembly dumps.
- Important symbols/configuration: `dump_assembly`, `disasm_initialize`, `disasm_new_inst_group`, `disasm_annotate`, `disasm_insert_error`; helper logic to flatten/omit certain CFG links (`DO`/`FLOW` handling).
- Dependencies: CFG structures (`cfg_t`, `bblock_t`), disassembler APIs (`brw_disassemble`/labels), debug annotation feature (`DEBUG_ANNOTATION`), LUT strings for BFN.
- Integration role: Bridges backend IR/CFG analysis with human-readable annotated assembly output and per-instruction error reporting.
- Risks: Group splitting/insertion logic must preserve block boundary semantics; omission rules for physical links can hide edges if changed incorrectly.
- Study notes: Read with `brw_disasm_info.h` and CFG classes to understand how offsets map to blocks and annotations.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_disasm_info.h`
- Purpose: Declares data structures and APIs for disassembly grouping/annotation metadata.
- Important symbols/configuration: `inst_group` (offset, error, block markers, annotation), `disasm_info` (group list, ISA/CFG, current block state), and related function prototypes.
- Dependencies: BRW intrusive list utilities (`brw_list.h`), forward-declared CFG/IR structs.
- Integration role: Shared contract between backend annotation sites and disassembly dump routines.
- Risks: Struct fields are coordination points across C/C++; inconsistent lifecycle/ownership of `error`/`annotation` can cause stale pointers if misused.
- Study notes: Useful as a roadmap before reading `brw_disasm_info.cpp`; emphasizes grouping model over raw instruction decode.

