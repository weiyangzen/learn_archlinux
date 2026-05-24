# Research: sources/gaming/vkd3d-proton/tests/shaders/workgraph/broadcast_custom_input_u16_2.lib_6_8.enable-16bit-types.hlsl

Source group: `group-018410-74fad47ac72d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/basic.lib_6_8.hlsl`
- Purpose: Minimal broadcasting-node sanity test with atomic writes.
- Important symbols/config: `BroadcastNode`, `InputRecord.grid : SV_DispatchGrid`, `[NodeMaxDispatchGrid(2,2,2)]`, `[NumThreads(2,3,4)]`, `idx = z*100 + y*10 + x`.
- Dependencies: SM 6.8 work-graph node attributes, `DispatchNodeInputRecord<>`, UAV atomics (`InterlockedAdd`) on `RWStructuredBuffer<uint>`.
- Integration role: Verifies dispatch-thread indexing and broadcast launch behavior.
- Risks: `RWBuf` size must match index encoding; input `grid` is declared but not consumed.
- Study notes: Good baseline to compare against more complex routing/input-sharing tests.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/basic_recursion.lib_6_8.hlsl`
- Purpose: Exercises recursive node dispatch and recursion-depth accounting.
- Important symbols/config: `EntryNode` emits 2 records to `NodeID("Recursive")`; `Recursive` has `[NodeMaxRecursionDepth(6)]`, uses `GetRemainingRecursionLevels()`, and gates recursion with `op.IsValid()`.
- Dependencies: Thread-launch node I/O (`ThreadNodeInputRecord`, `NodeOutput`, `ThreadNodeOutputRecords`), UAV atomics.
- Integration role: Validates recursive scheduling, depth limiting, and runtime validity checks for further outputs.
- Risks: Buffer indexing via `offset` can grow quickly; correctness depends on runtime enforcing max recursion.
- Study notes: `op.IsValid()` pattern is explicitly highlighted as the safe recursion-stop check.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/broadcast_custom_input.lib_6_8.hlsl`
- Purpose: Broadcast node with custom payload fields contributing to atomic value.
- Important symbols/config: `Payload { v, w }`, fixed `[NodeDispatchGrid(3,3,2)]`, `InterlockedAdd(..., v ^ w, ...)`.
- Dependencies: Broadcast launch, `DispatchNodeInputRecord<Payload>`, UAV atomic add.
- Integration role: Confirms payload delivery to broadcast threads and deterministic per-thread indexing.
- Risks: Assumes host-provided payload is valid; `idx` scheme requires sufficiently large `RWBuf`.
- Study notes: Uses fixed dispatch grid attribute rather than `SV_DispatchGrid` in payload.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/broadcast_custom_input_u16_2.lib_6_8.enable-16bit-types.hlsl`
- Purpose: Tests custom input with 16-bit `SV_DispatchGrid` payload field.
- Important symbols/config: `uint16_t2 size : SV_DispatchGrid`, `[NodeMaxDispatchGrid(3,3,2)]`, filename indicates 16-bit-types enable path.
- Dependencies: 16-bit HLSL type support plus work-graph broadcast/node I/O.
- Integration role: Validates type-lowering/semantic handling for `uint16_t2` dispatch-grid metadata.
- Risks: Narrow-width semantic packing/conversion bugs; `size` is declared but not read in shader body.
- Study notes: Value computation remains `v ^ w`, isolating semantic/type behavior from logic complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/broadcast_custom_input_uint.lib_6_8.hlsl`
- Purpose: Variant test for scalar `uint` dispatch-grid semantic in payload.
- Important symbols/config: `uint size : SV_DispatchGrid`, `[NodeMaxDispatchGrid(3,1,1)]`, same XOR accumulation path.
- Dependencies: Broadcast node input semantic mapping and UAV atomics.
- Integration role: Checks scalar-grid semantic acceptance and max-grid constraint handling.
- Risks: Scalar `SV_DispatchGrid` interpretation can be implementation-sensitive; field currently unused.
- Study notes: Useful contrast against `uint2`/`uint16_t2` variants.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/broadcast_custom_input_uint2.lib_6_8.hlsl`
- Purpose: Variant test for `uint2` dispatch-grid semantic.
- Important symbols/config: `uint2 size : SV_DispatchGrid`, `[NodeMaxDispatchGrid(3,3,2)]`, same thread index/value pattern.
- Dependencies: Work-graph semantic binding for vector dispatch-grid fields.
- Integration role: Cross-checks payload semantic width/dimension handling.
- Risks: Field unused at runtime; regression may only surface in reflection/validation/compiler paths.
- Study notes: Completes a type matrix with scalar/16-bit/vector dispatch-grid representations.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/coalesce_custom_input.lib_6_8.hlsl`
- Purpose: Coalescing-node test with multiple input records processed by each thread.
- Important symbols/config: `[NodeLaunch("coalescing")]`, `[NumThreads(24,1,1)]`, `[MaxRecords(3)] GroupNodeInputRecords<Payload>`, loop over `payload.Count()`.
- Dependencies: Group input-record APIs (`Count`, `Get`) and UAV atomics.
- Integration role: Validates record coalescing and per-thread contribution over grouped inputs.
- Risks: Writes `RWBuf[p.idx + thr]`; requires careful host-side bounds planning.
- Study notes: Good case for checking `Count()` correctness and coalesced record visibility.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/cross_group_sharing.lib_6_8.hlsl`
- Purpose: Tests cross-group mutable input sharing with synchronization.
- Important symbols/config: `[NodeTrackRWInputSharing] SharedPayload`, `globallycoherent RWDispatchNodeInputRecord`, `Barrier(payload, GROUP_SYNC | GROUP_SCOPE | DEVICE_SCOPE)`, `FinishedCrossGroupSharing()`, node array IDs `Broadcast,0/1`.
- Dependencies: RW input-sharing feature, device-scope barriers, node arrays, UAV atomics.
- Integration role: Verifies multi-node/group coordination when mutating shared input state (`num_atomics`).
- Risks: Synchronization-sensitive; code comment notes WARP failure without explicit barrier; easy source of backend race bugs.
- Study notes: Strong stress case for memory model and `FinishedCrossGroupSharing()` semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/local_root_signature.lib_6_8.hlsl`
- Purpose: Validates per-node local root signature binding/association.
- Important symbols/config: `LocalRootSignature LRS0/LRS1`, `SubobjectToExportsAssociation` to exports `A`/`B`, `[NodeLocalRootArgumentsTableIndex(0/1)]`, UAVs in `space1`, root constants `b0/b1`.
- Dependencies: DXIL subobjects, local root arguments table indexing, node export mapping.
- Integration role: Ensures each node sees its intended root argument layout/order and resource bindings.
- Risks: Binding-order mismatches can silently corrupt index/count usage; relies on correct export association wiring.
- Study notes: `EntryNode` only controls output counts; actual validation is in `A`/`B` write destinations and constant interpretation.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/shared_inputs.lib_6_8.hlsl`
- Purpose: Tests input tapping via `NodeShareInputOf` across broadcast nodes.
- Important symbols/config: `Broadcast` with `[NodeMaxDispatchGrid(1024,1,1)]`; `TappedInput` with `[NodeDispatchGrid(256,1,1)]` and `[NodeShareInputOf("Broadcast")]`.
- Dependencies: Shared-input-of linkage, dispatch-node input records, UAV atomics.
- Integration role: Confirms secondary node can consume the same input stream as a primary node.
- Risks: Correctness depends on runtime input-sharing plumbing; no explicit sync because payload is read-only here.
- Study notes: Simpler counterpart to `cross_group_sharing` (no RW shared payload/barrier path).

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/thread_custom_input.lib_6_8.hlsl`
- Purpose: Minimal thread-node custom payload consumer.
- Important symbols/config: `ThreadNode(ThreadNodeInputRecord<Payload>)`, payload fields `idx`/`v`, atomic add into `RWBuf[idx]`.
- Dependencies: Thread launch mode and thread input record API.
- Integration role: Baseline for thread-node payload delivery and atomic side effects.
- Risks: Raw payload index can overflow buffer if host data is invalid.
- Study notes: Useful control case when debugging failures in multi-level thread-node graphs.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/two_level_broadcast.lib_6_8.hlsl`
- Purpose: Two-level routing from entry broadcast node into one of two downstream broadcast nodes.
- Important symbols/config: `EntryData.node_idx` branch; `NodeOutput<Payload>` to `Broadcast0/1`; mixed output alloc APIs (`GetGroupNodeOutputRecords` vs `GetThreadNodeOutputRecords`); offset formula uses `thr * 8 * size`.
- Dependencies: Multi-node graph linking, broadcast launch mode, group/thread output record APIs, UAV atomics.
- Integration role: Validates conditional fan-out and downstream per-thread writes into separate buffers (`RWBuf0`, `RWBuf1`).
- Risks: Output record counts and offset math must stay in bounds for all `size` values.
- Study notes: Explicitly contrasts group-record and thread-record emission strategies in one entry node.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/two_level_broadcast_node_array.lib_6_8.hlsl`
- Purpose: Same two-level broadcast idea, but via node array indexing rather than separate outputs.
- Important symbols/config: `[NodeArraySize(2)] [NodeID("B")] NodeOutputArray<Payload>`, `opayload[node_idx]`, downstream `[NodeID("B",0/1)]`.
- Dependencies: Node array addressing, group output records, broadcast launch mode.
- Integration role: Confirms dynamic node-array element selection and matching with explicit array node IDs.
- Risks: Invalid `node_idx` from input would be hazardous unless constrained by caller/runtime.
- Study notes: Cleaner routing model than branch-to-distinct-output bindings.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/two_level_empty_node.lib_6_8.hlsl`
- Purpose: Broad coverage of empty-node outputs: plain, dense arrays, sparse arrays, unbounded sparse arrays, thread and coalescing consumers.
- Important symbols/config: Extensive `EmptyNodeOutput`/`EmptyNodeOutputArray` declarations with `NodeArraySize`, `AllowSparseNodes`, `UnboundedSparseNodes`; downstream `NodeID` specializations (`C/D/E/F/G/H` indices); `ThreadIncrementOutputCount`; coalescing nodes use `i.Count()`.
- Dependencies: Empty-node scheduling semantics, sparse node addressing, coalescing input count behavior.
- Integration role: Stress test for runtime graph bookkeeping across many node kinds and index spaces.
- Risks: Commented-out `IsValid()` checks indicate currently untested invalid-sparse-entry behavior; many manual counts/indexes increase mistake surface.
- Study notes: Strong reference file for node-ID/index semantics and sparse/unbounded shape declarations.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/two_level_thread.lib_6_8.hlsl`
- Purpose: Two-level routing into one of two thread nodes with larger record fan-out.
- Important symbols/config: `EntryNode` branch on `node_idx`; `MaxRecords(256)` and `[MaxRecordsSharedWith(opayload0)]`; group path allocates `64 * size` records and uses `wgx`/`local_id`; thread path allocates `8 * size` per thread.
- Dependencies: Broadcast entry + thread consumers, record-allocation APIs, shared max-record budgeting, UAV atomics.
- Integration role: Validates heavy record emission patterns and offset mapping into separate target buffers.
- Risks: Record-count pressure vs `MaxRecords`; offset arithmetic complexity (`wgx`, `thr`, `size`) can expose scheduler/indexing bugs.
- Study notes: Good stress case for allocator/accounting logic in node-output record management.

### `sources/gaming/vkd3d-proton/tests/shaders/workgraph/two_level_thread_node_array.lib_6_8.hlsl`
- Purpose: Node-array variant of two-level thread routing.
- Important symbols/config: `[NodeArraySize(2)] [NodeID("T")] NodeOutputArray<Payload>`, selection by `node_idx`, downstream `[NodeID("T",0/1)]`.
- Dependencies: Thread output records with dynamic array-target selection; thread launch consumers.
- Integration role: Confirms node-array dispatch to thread nodes without separate output bindings.
- Risks: Same bounds concerns on `size`/offset math; input `node_idx` must map valid array element.
- Study notes: Compact A/B comparison point against `two_level_thread.lib_6_8.hlsl` branch-based outputs.

