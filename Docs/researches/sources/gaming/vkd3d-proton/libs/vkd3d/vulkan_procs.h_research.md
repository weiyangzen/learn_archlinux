# Research: sources/gaming/vkd3d-proton/libs/vkd3d/vulkan_procs.h

Source group: `group-018333-ac69addc90a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/vulkan_procs.h`

**Purpose**
- Central X-macro style function inventory for Vulkan symbols used by vkd3d-proton.
- Separates instance/core, instance extension, device/core, and device extension entry points so one list can be reused for declaration/loading/validation depending on how macros are defined before inclusion.

**Important symbols/configuration**
- Macro hooks: `VK_INSTANCE_PFN`, `VK_INSTANCE_EXT_PFN`, `VK_DEVICE_PFN`, `VK_DEVICE_EXT_PFN` (default to empty if not defined by includer).
- Explicit ordering hints: comments require loading `vkDestroyInstance` and `vkDestroyDevice` first.
- Platform guards: Win32 external memory/semaphore and surface function blocks behind `#ifdef VK_KHR_*_win32`.
- Broad extension coverage: ray tracing, acceleration structures, descriptor buffer/heap, mesh shader, present timing/wait, device-generated commands, low-latency, etc.

**Dependencies**
- Depends on Vulkan prototypes/names being visible at include site.
- Depends on includer-provided macro expansions that map names to storage/load logic.

**Integration role**
- Acts as the single source of truth for Vulkan proc coverage across loader code and proc tables.
- Reduces drift between declaration and load-time symbol enumeration.

**Risks**
- Capability drift risk: list must stay aligned with actual runtime feature/extension negotiation.
- Load-time robustness depends on includer logic handling missing extension symbols correctly.
- Manual curation risk for newly required Vulkan entry points.

**Study notes**
- Trace include sites that redefine `VK_*_PFN` to understand whether this pass declares members, assigns function pointers, or validates availability.
- Verify extension-gated calls in runtime paths are consistently guarded by feature/extension checks.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/workgraphs.c`

**Purpose**
- Implements D3D12 Work Graph state-object lifecycle and dispatch execution on Vulkan compute.
- Covers parsing D3D12 state subobjects, compiling DXIL node exports to SPIR-V/Vulkan pipelines, building node execution levels, and command-list runtime dispatch for CPU/GPU input modes.

**Important symbols/configuration**
- Core limits/tuning:
- `MAX_WORKGRAPH_LEVELS` (32 recursion depth cap), `WG_DIVIDER` (32K split for indirect dispatch chunking), `THREAD_COALESCE_COUNT` (32), `MAX_AMPLIFICATION_RATE` (1024).
- Execution metadata:
- `d3d12_workgraph_indirect_command` (48-byte node indirect layout), `WG_INDIRECT_COMMAND_OFFSET` (16-byte reserved prefix), payload-expander metadata struct.
- Graph/program model:
- `d3d12_wg_state_object_program` stores levels, pipelines, meta-pipelines, scratch layout offsets/sizes, sharing/compaction tables.
- State-object data flow:
- Parse: `d3d12_wg_state_object_parse_subobjects()` / `_parse_subobject()`.
- Node graph resolve: `..._resolve_entry_points[_explicit]()`, `..._program_add_node_to_level()`, shared-input discovery.
- Compile: `..._convert_entry_point()` (DXIL->SPIR-V + root-signature wiring), `..._compile_pipeline()` (specialization constants + entry/non-entry variants), `..._compile_program()`.
- Runtime dispatch:
- Scratch init: `d3d12_command_list_workgraph_initialize_scratch()`.
- Entry execution: CPU (`..._execute_entry_cpu`) and GPU indirect (`..._execute_entry_gpu`).
- Per-level scheduling: distribute workgroups/payload offsets via meta pipelines, then node indirect dispatch (`..._execute_level`).

**Dependencies**
- Internal vkd3d systems: root signatures, state-object association resolution, DXIL parser/compiler, shader metadata validation, meta pipeline providers, scratch allocators, VA map.
- Vulkan APIs heavily via proc table (`vkCreateComputePipelines`, `vkCmdDispatchIndirect`, `vkCmdPipelineBarrier2`, descriptor buffer/push descriptor paths).
- D3D12 COM interfaces (`ID3D12StateObject`, `ID3D12StateObjectProperties1`, `ID3D12WorkGraphProperties`) and their vtables/refcounting.

**Integration role**
- Bridges D3D12 work-graph programming model to Vulkan by:
- Translating shader/node metadata into pipeline specialization constants.
- Emulating graph scheduling with internal scratch buffers, two payload rings, and meta compute passes.
- Exposing expected D3D12 object/property interfaces to upper layers.

**Risks**
- Explicitly unsupported/partial behaviors (`FIXME`/`E_NOTIMPL`): only `INCLUDE_ALL_AVAILABLE_NODES`, incomplete node override fields, unbounded node arrays, static samplers in local RS, some subobject types.
- Semantic edge cases acknowledged in comments:
- Recursion/share-input interactions may be approximated.
- Multi-program override conflicts not fully isolated.
- Memory pressure: three large device-local rings (128 MiB each) plus per-dispatch scratch expectations.
- Correctness depends on strict barrier sequencing and indirect metadata consistency; subtle hazards likely under complex graphs.

**Study notes**
- High-value reading order:
1. Parse/association (`..._parse_subobjects`).
2. Entry-point normalization (`..._rearrange_entry_points` + resolve functions).
3. Compile pipeline specialization logic (`..._compile_pipeline`).
4. Runtime dispatch path (`..._workgraph_dispatch` and helper stages).
- Pay close attention to how `node_input` fields drive both compile-time specialization and runtime push-constant payloads; this is the core contract between DXIL metadata and Vulkan execution.

