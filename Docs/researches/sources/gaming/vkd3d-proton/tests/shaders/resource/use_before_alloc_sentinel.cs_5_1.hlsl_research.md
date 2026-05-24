# Research: sources/gaming/vkd3d-proton/tests/shaders/resource/use_before_alloc_sentinel.cs_5_1.hlsl

Source group: `group-018383-7a38df10ecbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/resource/cs_clear_buffer.cs_5_0.hlsl`
- **Purpose:** Compute shader that clears a `RWStructuredBuffer<uint>` to a uniform clear value.
- **Key symbols/config:**
  - `RWStructuredBuffer<uint> Buf : register(u0)`
  - `cbuffer CBuf : register(b0) { uint clear_value; }`
  - `[numthreads(64, 1, 1)]`, index via `SV_DispatchThreadID`.
- **Dependencies:** Correct UAV binding at `u0`, constant buffer at `b0`, and dispatch dimensions matching target buffer length.
- **Integration role:** Baseline resource-write test for UAV structured buffers and constant-buffer-fed clear patterns.
- **Risks:** No bounds guard (`Buf[thr]`), so host-side dispatch/resource sizing must be exact.
- **Study notes:** Minimal kernel useful for validating UAV writes, thread ID mapping, and deterministic fill behavior.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/cs_copy_simple.cs_5_0.hlsl`
- **Purpose:** Copies texels from SRV texture to UAV texture in compute.
- **Key symbols/config:**
  - `Texture2D<float4> tex : register(t0)`
  - `RWTexture2D<float4> uav : register(u0)`
  - `[numthreads(4,4,1)]`, `uav[tid.xy] = tex.Load(int3(tid.xy, 0))`.
- **Dependencies:** Matching texture formats/sizes, SRV/UAV binding correctness, dispatch covering valid coordinates.
- **Integration role:** Tests simple SRV read + UAV write path in CS and coordinate-space handling.
- **Risks:** No bounds checks; out-of-range dispatch relies on test harness avoiding invalid `Load`/store.
- **Study notes:** Good contrast point with pixel-shader copy variant for stage parity checks.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/cs_large_tbo_load.cs_5_0.hlsl`
- **Purpose:** Probes large buffer behavior by reading dimensions and one element, then writing feedback.
- **Key symbols/config:**
  - `Buffer<uint> srv : register(t0)`
  - `RWStructuredBuffer<Feedback> feedback : register(u1)`
  - `cbuffer Args` with `offset`, `data`, `feedback_offset` (only `offset`/`feedback_offset` used here).
  - `srv.GetDimensions(fb.size); fb.data = srv[offset].x;`
- **Dependencies:** SRV buffer binding, feedback UAV binding, valid `offset` and `feedback_offset`.
- **Integration role:** Read-side large-TBO/resource-size validation with explicit feedback channel.
- **Risks:** Unused `data` cbuffer field may confuse test intent; no bounds checks on indices.
- **Study notes:** Captures both metadata (`size`) and sampled content (`data`) for host-side assertions.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/cs_large_tbo_store.cs_5_0.hlsl`
- **Purpose:** Similar to load test, but exercises RWBuffer read/modify/write and reports pre-write state.
- **Key symbols/config:**
  - `RWBuffer<uint> uav : register(u0)`
  - `RWStructuredBuffer<Feedback> feedback : register(u1)`
  - `Args`: `offset`, `data`, `feedback_offset`
  - Reads `uav.GetDimensions`, captures `uav[offset]`, writes `uav[offset] = data + 1`.
- **Dependencies:** UAV buffer must support typed RW access; valid offsets and feedback slot.
- **Integration role:** Write-side large buffer semantics and typed UAV buffer behavior test.
- **Risks:** No synchronization concerns here (single-thread), but still no index bounds protection.
- **Study notes:** `data + 1` suggests harness likely checks transform, not raw passthrough.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/cs_non_zeroed.cs_5_0.hlsl`
- **Purpose:** Detects non-zero input elements and atomically accumulates count, then overwrites inputs.
- **Key symbols/config:**
  - `RWStructuredBuffer<uint> Inputs : register(u0)`
  - `RWStructuredBuffer<uint> Feedback : register(u1)`
  - `[numthreads(1024, 1, 1)]`
  - `InterlockedAdd(Feedback[0], 1, o)` when `Inputs[thr] != 0`; then `Inputs[thr] = 0xff`.
- **Dependencies:** Shared atomic target at `Feedback[0]`, sufficient buffer sizing for 1024-thread group dispatch.
- **Integration role:** Validates initial resource contents (zeroed vs non-zeroed expectations) and atomic UAV ops.
- **Risks:** Strong reliance on host dispatch sizing; contention on one atomic location is intentional but hot.
- **Study notes:** Post-write sentinel `0xff` also makes subsequent passes able to verify mutation occurred.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/ps_copy_simple.ps_5_0.hlsl`
- **Purpose:** Pixel shader copy path reading from texture via `Load` and returning sampled value.
- **Key symbols/config:**
  - `Texture2D<float4> tex : register(t0)`
  - `float4 main(float4 pos : SV_POSITION) : SV_TARGET`
  - `return tex.Load(int3(pos.xy, 0));`
- **Dependencies:** Proper rasterization coordinates and bound SRV; integer `pos.xy` interpretation matters.
- **Integration role:** Graphics-pipeline counterpart to compute copy test for resource read correctness.
- **Risks:** `SV_POSITION` to integer texel mapping can be sensitive to viewport conventions if harness mismatches.
- **Study notes:** No filtering/sampler use; direct texel fetch keeps behavior explicit for conformance checks.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/ps_store_buffer.ps_5_0.hlsl`
- **Purpose:** Pixel shader writing a value into byte-address UAV buffer at a given offset.
- **Key symbols/config:**
  - Globals: `uint offset; uint value;`
  - `RWByteAddressBuffer u;`
  - `u.Store(offset, value);`
- **Dependencies:** Implicit constant/uniform provisioning for `offset`/`value`, UAV binding for `u`.
- **Integration role:** Tests UAV store from PS stage and byte-addressed buffer write semantics.
- **Risks:** No alignment/validation in shader; invalid `offset` handling depends on runtime/harness.
- **Study notes:** Very small kernel isolates PS-stage side effects without texture/raster complexity.

---

### `sources/gaming/vkd3d-proton/tests/shaders/resource/use_before_alloc_sentinel.cs_5_1.hlsl`
- **Purpose:** Stress/hammer test on descriptor-indexed RWStructuredBuffer array with atomic compare-exchange.
- **Key symbols/config:**
  - `RWStructuredBuffer<uint> RWData[] : register(u0)` (unbounded UAV array, SM 5.1 style).
  - `[numthreads(64, 1, 1)]`
  - Uses `SV_GroupIndex`, `SV_GroupID`, loops 1024 times of `InterlockedCompareExchange`.
  - Descriptor index: `(gid.y << 14) | gid.x`; value encodes group/thread IDs.
- **Dependencies:** Descriptor heap/indexing setup, sufficient UAV array population, shader model 5.1 features.
- **Integration role:** Likely sentinel test for use-before-allocation/descriptor validity and heavy atomic traffic.
- **Risks:** High contention and aggressive loop amplify race/ordering edge cases; index math assumes bounded `gid`.
- **Study notes:** Encoded payload pattern is useful for tracing which group/thread successfully wrote.

