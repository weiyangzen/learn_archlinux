# Research: sources/gaming/vkd3d-proton/tests/shaders/sync/gpu_load.cs_5_1.hlsl

Source group: `group-018403-a100a1c789a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/shaders/sync/gpu_load.cs_5_1.hlsl`

### Purpose
A small compute shader stress workload used to generate heavy GPU-side synchronization/atomic traffic. It repeatedly performs atomic compare-exchange operations on per-thread elements to create contention/load rather than produce meaningful output data.

### Important symbols / configuration
- `RWStructuredBuffer<uint> RWData[] : register(u0);`
  - Unbounded UAV array of structured buffers bound at `u0`.
- `[numthreads(64, 1, 1)]`
  - Thread group size is 64 lanes in X (single wave-sized group on common hardware).
- `main(uint thr : SV_GroupIndex, uint2 gid : SV_GroupID)`
  - `thr`: flattened local thread index in the group (`0..63`).
  - `gid`: 2D group ID used to select a UAV index and encode values.
- Loop: `for (int i = 0; i < 1024; i++)`
  - Repeats atomic op 1024 times per thread to amplify load.
- Atomic op:
  - `InterlockedCompareExchange(buffer[thr], i, encoded_value, orig);`
  - Compares current value with `i`; if equal, writes encoded value.
  - `encoded_value = (gid.y << 22) | (gid.x << 8) | thr`
  - UAV selection index: `(gid.y << 14) | gid.x`

### Dependencies
- HLSL Shader Model 5.1 features:
  - Compute shader stage.
  - UAV arrays (`RWStructuredBuffer[]`).
  - Interlocked atomic intrinsics.
- Runtime/test harness must bind enough UAV descriptors and element counts to match dispatch dimensions and `thr` indexing.

### Integration role
Likely part of synchronization/performance validation in vkd3d-proton shader tests. It exercises atomic behavior and descriptor-array indexing patterns that are sensitive to driver/compiler correctness and GPU scheduling.

### Risks / caveats
- Potential out-of-bounds UAV array access if `(gid.y << 14) | gid.x` exceeds bound descriptor count.
- Potential out-of-bounds element access if any bound structured buffer has fewer than 64 elements.
- Heavy atomic loop can cause long execution time or trigger watchdog/timeouts on constrained environments.
- Return value `orig` is unused except as required out parameter; this is intentional for stress but may mask logical correctness expectations.

### Study notes
- This is a load-generator pattern, not an algorithmic compute kernel.
- Bit packing in both buffer index and written value suggests test-side decoding/uniqueness checks may exist elsewhere.
- The `compare` operand changes with loop counter `i`, so write success depends on prior buffer state; repeated failed atomics still contribute synchronization pressure.

