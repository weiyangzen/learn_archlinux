# Research: sources/graphics/mesa/src/panfrost/genxml/decode_common.c

Source group: `group-021731-0a8eef218aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/genxml/common.xml`
- **Purpose:** Shared Panfrost XML schema for common enums/bitfields used by generated pack/unpack code across architectures.
- **Important symbols/config:** `Channel`, `Texture Dimension`, `Sample Pattern`, blend operand enums, `Blend Function` (A + B*C, `no-direct-packing="true"`), `Blend Equation` (`size="1"` word layout), `Format` compressed formats, `Func`, `Color Buffer Internal Format`, plus v6+ `Register File Format` and `Pixel Kill`.
- **Dependencies:** Consumed by Mesa’s `genxml` codegen pipeline that emits C pack/unpack headers (`*_pack.h`) and enum constants.
- **Integration role:** Provides canonical numeric encodings shared by command/descriptors and decode paths; avoids duplicating per-gen constants.
- **Risks:** Numeric mismatches or enum drift vs hardware spec would silently break packing/decoding; sparse enum values and arch-conditional additions increase maintenance risk.
- **Study notes:** Cross-check generated symbols in `*_pack.h` and where blend/format enums are interpreted in decode/emit code.

## `sources/graphics/mesa/src/panfrost/genxml/cs_builder.h`
- **Purpose:** Header-only builder DSL for CSF command streams (`PAN_ARCH >= 10`) with instruction emission, chunk growth/linking, control-flow construction, hazard tracking, and tracing helpers.
- **Important symbols/config:** `cs_builder`, `cs_builder_conf`, `cs_buffer`, `cs_index`, `cs_async_op`, `cs_load_store_tracker`, `cs_dirty_tracker`; control-flow primitives (`cs_label`, `cs_if/else`, `cs_while`, `cs_match`, `cs_maybe`); function save/restore (`cs_function_*`); trace packet structs and `cs_trace_run_*`.
- **Dependencies:** Generated CS opcode/field macros via `gen_macros.h`; Mesa utils (`bitset`, `u_dynarray`, `ralloc`); architecture guards (`PAN_ARCH` feature splits).
- **Integration role:** Central emission layer used by Panfrost CS producers; also defines trace record layouts consumed by CS trace decoding.
- **Risks:** State machine is complex (pending-if flushes, load/store scoreboard assumptions, forward-label patching, chunk length patching); heavy reliance on `assert` means incorrect usage may only fail in debug builds; arch-specific paths can diverge.
- **Study notes:** Read in order: init/reserve/emit path, register permission+dirty tracking, block/label patching, loop/if merge semantics, then trace helpers.

## `sources/graphics/mesa/src/panfrost/genxml/decode.c`
- **Purpose:** Shared descriptor/job payload decode routines (textures, render targets, frame shaders, tiler, blend, DCD components), heavily split by `PAN_ARCH`.
- **Important symbols/config:** `GENX(pandecode_fbd)`, `GENX(pandecode_texture)`, `GENX(pandecode_dcd)`, `GENX(pandecode_resource_tables)`, `GENX(pandecode_shader)`, `GENX(pandecode_blend_descs)`, `block_format_string`, plus helpers for FAU, sample locations, ZS/CRC extensions.
- **Dependencies:** `decode.h` logging/fetch macros, generated pack/unpack macros, `pan_format.h`, `util/set.h`.
- **Integration role:** Core decode helpers called from both JM (`decode_jm.c`) and CSF (`decode_csf.c`) paths.
- **Risks:** Many `UNREACHABLE`/`assert` branches on unknown enum values; per-arch divergence is large, so new hardware formats/features may decode incorrectly until explicitly added.
- **Study notes:** Track call chains from `pandecode_dcd` into shader/resources/FAU, and compare pre-v9 texture payload logic vs v9+ plane-header logic.

## `sources/graphics/mesa/src/panfrost/genxml/decode.h`
- **Purpose:** Public interface and utility macros for pandecode context, memory mapping, logging, and per-arch decoder entry points.
- **Important symbols/config:** `struct pandecode_context`, `struct pandecode_mapped_memory`, fetch macros (`pandecode_fetch_gpu_mem`, `PANDECODE_PTR`, `PANDECODE_PTR_VAR`), dump helpers (`DUMP_UNPACKED`, `DUMP_SECTION`, etc.), arch-dispatched prototypes (`pandecode_jc_v*`, `pandecode_interpret_cs_v*`).
- **Dependencies:** `gen_macros.h`, Mesa `rb_tree`, `simple_mtx`, `u_dynarray`, plus `wrap.h`.
- **Integration role:** Shared contract between decode implementation files and architecture-specific generated code; centralizes safe memory access and formatted dumping.
- **Risks:** Fetch helpers assert on invalid mappings, so bad traces can abort; lock discipline is required by several helpers.
- **Study notes:** Understand macro conventions first (`MAP_ADDR`, `DUMP_ADDR`) before reading decode implementations.

## `sources/graphics/mesa/src/panfrost/genxml/decode_common.c`
- **Purpose:** Common runtime for pandecode context lifecycle, mapped-memory registry, dump-file management, and arch dispatch wrappers.
- **Important symbols/config:** RB-tree interval lookup (`pandecode_cmp_key`), mapping mutators (`pandecode_inject_mmap/free`), protection toggling (`mprotect` read-only tracking + `pandecode_map_read_write`), entry dispatchers (`pandecode_jc`, `pandecode_interpret_cs`, `pandecode_cs_binary`, `pandecode_cs_trace`).
- **Dependencies:** `decode.h`, Mesa logging/debug/process helpers, `pan_props` for `pan_arch`, compiler disassembler (`pan_disassemble`).
- **Integration role:** Synchronization and plumbing layer that all decode front-doors use; ensures mapped BOs are tracked and dumped consistently.
- **Risks:** Correct lock usage is critical; `mprotect`-based RO/RW flipping is platform-sensitive and can hide timing issues; unsupported arch IDs hard-fail via `UNREACHABLE`.
- **Study notes:** Read context create/destroy + mapping inject/find paths before following decode dispatchers.

## `sources/graphics/mesa/src/panfrost/genxml/decode_csf.c`
- **Purpose:** CSF-side disassembly, lightweight interpretation, CFG recovery, indirect branch target analysis, and trace packet decoding (`PAN_ARCH >= 10`).
- **Important symbols/config:** `queue_ctx`, `print_cs_instr`, `interpret_cs_instr`, `GENX(pandecode_interpret_cs)`, CFG structs (`cs_code_block`, `cs_code_cfg`, `cs_indirect_branch`), `get_cs_cfg`, `GENX(pandecode_cs_binary)`, `GENX(pandecode_cs_trace)`.
- **Dependencies:** `decode.h`, generated CS pack/unpack via `gen_macros.h`, Mesa bitset/hash/list/ralloc, and `cs_builder.h` trace struct/constant definitions.
- **Integration role:** Human-readable CS dump path plus semantic enrichment (resource/shader dumps on run commands); links static binary decoding with runtime trace packets.
- **Risks:** Interpreter models only a subset of side effects and intentionally skips meaningful execution inside exception handlers; indirect-target inference is heuristic/dataflow-based and can produce unknown targets.
- **Study notes:** Separate mental models: pretty-printer, interpreter, CFG/dataflow analyzer, and trace replayer; they share opcode decoding but have different correctness goals.

## `sources/graphics/mesa/src/panfrost/genxml/decode_jm.c`
- **Purpose:** Job Manager decode path for older architectures (`PAN_ARCH <= 9`), including job-chain traversal and payload-specific decoding.
- **Important symbols/config:** `GENX(pandecode_jc)`, `GENX(pandecode_abort_on_fault)`, job handlers (`pandecode_tiler_job`, `pandecode_fragment_job`, compute/vertex variants), descriptor helpers (`pandecode_attributes`, `pandecode_textures`, `pandecode_uniform_*`).
- **Dependencies:** `decode.h`, generated pack/unpack macros, Mesa set utilities.
- **Integration role:** Legacy execution model counterpart to CSF decoder; calls shared decode helpers for DCD/shaders/textures/tiler.
- **Risks:** Extensive architecture branching and legacy format assumptions (especially v4-v7 texture/attribute paths); incomplete/invalid jobs may abort or log partial output.
- **Study notes:** Follow from job header switch to per-job payload decode, then into shared `GENX(pandecode_dcd)` paths to see reuse boundaries.

## `sources/graphics/mesa/src/panfrost/genxml/gen_macros.h`
- **Purpose:** Compile-time architecture dispatch macro layer (`GENX`) that selects the correct generated `v*_pack.h`.
- **Important symbols/config:** `PAN_ARCH` switch table for v4/5/6/7/9/10/12/13/14, `GENX(X) -> X_vN`, fallback include of `common_pack.h` when `PAN_ARCH` is unset.
- **Dependencies:** Generated headers under `genxml/`.
- **Integration role:** Fundamental naming/include glue enabling one source to compile into per-arch decoder/packer variants.
- **Risks:** Adding new architecture requires updating this switch; mismatch between `PAN_ARCH` values and available generated headers is a hard compile error.
- **Study notes:** Check this file first when tracing how `GENX(...)` symbols resolve in mixed-arch decode sources.

