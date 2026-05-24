# Research: sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_broadcast_node_array.h

Source group: `group-018411-37973b6eed20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/basic.h`
- Purpose: Baseline workgraph shader blob for a simple broadcast-node path.
- Important symbols/config: `basic_code_dxil[]`, `basic_dxil`, `UNUSED_ARRAY_ATTR`; embedded metadata includes `RWBuf` and `BroadcastNode`.
- Dependencies: Requires `BYTE` and `D3D12_SHADER_BYTECODE` definitions from surrounding D3D12 test headers.
- Integration role: Included directly by tests as precompiled DXIL, avoiding runtime HLSL compilation.
- Risks: Opaque binary payload; easy for shader source and checked-in bytecode to drift.
- Study notes: Use DXIL/RDAT disassembly to map this baseline against the custom-input variants.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/basic_recursion.h`
- Purpose: Recursion-focused workgraph case.
- Important symbols/config: `basic_recursion_code_dxil[]`, `basic_recursion_dxil`; embedded names include `EntryNode`, `Recursive`, `RWBuf`.
- Dependencies: Same D3D12 bytecode type dependencies as other headers.
- Integration role: Validates recursive node invocation behavior in workgraph emulation.
- Risks: Recursion limits/behavior are hidden in bytecode metadata and may vary by implementation.
- Study notes: Compare RDAT node records with `basic.h` to isolate recursion-specific flags and topology.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/broadcast_custom_input.h`
- Purpose: Broadcast-node test with custom input payload.
- Important symbols/config: `broadcast_custom_input_code_dxil[]`, `broadcast_custom_input_dxil`; metadata shows `BroadcastNode` + `RWBuf`.
- Dependencies: D3D12 shader bytecode structs and consumer test harness.
- Integration role: Exercises payload marshalling for non-default broadcast input types.
- Risks: Payload packing/layout mismatches are hard to detect from raw blobs alone.
- Study notes: Treat as reference for typed-input broadcast behavior; diff against `uint`/`u16_2` variants.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/broadcast_custom_input_u16_2.h`
- Purpose: Custom-input broadcast variant specialized for a `u16x2`-style payload.
- Important symbols/config: `broadcast_custom_input_u16_2_code_dxil[]`, `broadcast_custom_input_u16_2_dxil`.
- Dependencies: Same D3D12 bytecode plumbing as sibling files.
- Integration role: Verifies 16-bit component input handling in broadcast node dispatch.
- Risks: 16-bit packing/alignment assumptions can cause subtle cross-driver issues.
- Study notes: Disassemble and compare signature/resource records with `broadcast_custom_input_uint2.h`.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/broadcast_custom_input_uint.h`
- Purpose: Custom-input broadcast variant for scalar unsigned integer payload.
- Important symbols/config: `broadcast_custom_input_uint_code_dxil[]`, `broadcast_custom_input_uint_dxil`.
- Dependencies: `BYTE`, `D3D12_SHADER_BYTECODE`, test harness include chain.
- Integration role: Covers scalar integer payload path in workgraph broadcast tests.
- Risks: Implicit type interpretation differences are not visible without DXIL inspection.
- Study notes: Use as scalar baseline when analyzing vector/input-type permutations.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/broadcast_custom_input_uint2.h`
- Purpose: Custom-input broadcast variant for two-component unsigned integer payload.
- Important symbols/config: `broadcast_custom_input_uint2_code_dxil[]`, `broadcast_custom_input_uint2_dxil`.
- Dependencies: Standard D3D12 shader bytecode type dependencies.
- Integration role: Tests vector integer payload propagation in broadcast scheduling.
- Risks: Component order/stride bugs can hide in opaque metadata.
- Study notes: Pairwise compare with `_uint.h` and `_u16_2.h` to isolate type-width vs vector-width effects.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/coalesce_custom_input.h`
- Purpose: Coalesce-node path with custom input payload.
- Important symbols/config: `coalesce_custom_input_code_dxil[]`, `coalesce_custom_input_dxil`; embedded node name `CoalesceNode`.
- Dependencies: D3D12 bytecode structures and test-side dispatch logic.
- Integration role: Validates coalescing behavior (merge/aggregation path) under custom payload typing.
- Risks: Coalescing order and merge semantics are opaque and could be backend-sensitive.
- Study notes: Analyze alongside broadcast cases to see where node-kind metadata diverges.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/cross_group_sharing.h`
- Purpose: Multi-node scenario for cross-group resource/payload sharing.
- Important symbols/config: `cross_group_sharing_code_dxil[]`, `cross_group_sharing_dxil`; embedded names include `EntryNode`, `Broadcast`, `Broadcast0`, `Broadcast1`, `RWBuf0`.
- Dependencies: D3D12 bytecode runtime expectations plus workgraph test harness orchestration.
- Integration role: Exercises inter-group visibility/synchronization across chained nodes.
- Risks: Synchronization/race assumptions are encoded in bytecode and can differ across implementations.
- Study notes: Key file for understanding multi-stage graph topology and shared-state stress paths.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/local_root_signature.h`
- Purpose: Workgraph test coverage for local root signature associations.
- Important symbols/config: `local_root_signature_code_dxil[]`, `local_root_signature_dxil`; embedded names include `Cbuf0`, `Cbuf1`, `U0`, `U1`, `LRS0`, `LRS1`, `assoc1`, `assoc2`, `A`, `B`.
- Dependencies: D3D12 root-signature semantics, descriptor/register binding behavior.
- Integration role: Ensures node-specific local root signatures bind expected resources.
- Risks: Association mismatches and register-space collisions are difficult to debug from binary-only headers.
- Study notes: Prioritize RDAT/root-signature chunk decoding when debugging binding failures.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/shared_inputs.h`
- Purpose: Shared-input propagation case across node boundaries.
- Important symbols/config: `shared_inputs_code_dxil[]`, `shared_inputs_dxil`; metadata includes `EntryNode`, `Broadcast`, `TappedInput`, `RWBuf0`.
- Dependencies: Same D3D12 bytecode and workgraph dispatch dependencies as peers.
- Integration role: Tests payload reuse/tapping behavior between producer and downstream nodes.
- Risks: Input lifetime/aliasing assumptions may not be obvious without full shader source.
- Study notes: Good target for tracing how RDAT encodes shared/tapped input relationships.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/thread_custom_input.h`
- Purpose: Thread-node custom input path.
- Important symbols/config: `thread_custom_input_code_dxil[]`, `thread_custom_input_dxil`; embedded node name `ThreadNode`.
- Dependencies: D3D12 shader bytecode types and test dispatcher.
- Integration role: Validates per-thread payload handling in workgraph execution mode.
- Risks: Thread indexing and payload stride issues can be masked by opaque precompiled blobs.
- Study notes: Compare against broadcast/custom-input files to isolate thread-vs-broadcast metadata differences.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_broadcast.h`
- Purpose: Two-stage broadcast graph test.
- Important symbols/config: `two_level_broadcast_code_dxil[]`, `two_level_broadcast_dxil`; embedded names include `EntryNode`, `Broadcast0`, `Broadcast1`, `RWBuf0`, `RWBuf1`.
- Dependencies: D3D12 workgraph bytecode consumption and multi-node scheduling logic.
- Integration role: Validates fan-out chaining across two broadcast levels with multiple UAV resources.
- Risks: Amplified fan-out can stress ordering/resource hazards; difficult to reason about without disassembly.
- Study notes: Use this as canonical two-hop topology when investigating staged dispatch bugs.

## `sources/gaming/vkd3d-proton/tests/shaders/workgraph/headers/two_level_broadcast_node_array.h`
- Purpose: Two-level broadcast variant using node-array semantics.
- Important symbols/config: `two_level_broadcast_node_array_code_dxil[]`, `two_level_broadcast_node_array_dxil`; embedded names include `EntryNode`, `Broadcast0`, `Broadcast1`, and array-related metadata (e.g., `B`).
- Dependencies: Same D3D12 bytecode machinery, plus node-array handling in runtime/test code.
- Integration role: Exercises indexed node dispatch/selection in a multi-level broadcast graph.
- Risks: Node index bounds/selection rules are opaque and can fail differently across backends.
- Study notes: Compare directly with `two_level_broadcast.h` to isolate node-array-specific metadata and behavior.

