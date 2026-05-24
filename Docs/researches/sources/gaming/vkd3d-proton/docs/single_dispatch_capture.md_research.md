# Research: sources/gaming/vkd3d-proton/docs/single_dispatch_capture.md

Source group: `group-018301-368c8651320c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/docs/sampler_feedback.md`

- **Purpose**: Design/justify vkd3d-proton’s **emulated D3D12 sampler feedback** path, prioritizing correctness without passing extra side-band metadata (feedback texture/sampler heap) through the pipeline.
- **Key symbols/config**:
  - Formats/ops: `DXGI_FORMAT_SAMPLER_FEEDBACK_*`, resolve `ENCODE/DECODE`, transcode `R8_UINT`.
  - Mip region encoding trick: low 4 bits of feedback image size encode mip-region log2; shader decodes via `imageSize(feedback) & 15`.
  - 4-bit per-mip neighborhood flags (`SELF/HORIZ/VERT/DIAG`) packed into 64-bit storage, requiring **64-bit atomics**.
  - Write paths covered: `WriteSamplerFeedback`, `Bias`, `Grad`, `Level`; hidden MinMipClamp overload behavior discussed.
- **Dependencies**:
  - Shader-side features: derivatives (`dFdx/dFdy`), `QueryLOD`, image atomics, gather, bitfield ops.
  - Toolchain/runtime coupling: dxil-spirv behavior (notably lacking native MinMip/MipUsed handling), Vulkan capability assumptions.
- **Integration role**:
  - Acts as a compatibility layer for D3D12 sampler feedback in Proton where native GPU behavior is inconsistent.
  - Encodes feedback write/resolve semantics to match observed vendor behavior (especially NV/Intel “smear” MinMip style).
- **Risks/limitations**:
  - Heuristic sampler-mode handling (assumes wrap-like coords, clamp-like filter extents) can misclassify edge cases.
  - Known unsupported/extreme cases (large anisotropic + small mip regions >2x2 neighborhood).
  - Grad/Level modes cannot fully recover sampler state; conservative approximations may over-report usage.
  - Vendor bugs force compatibility hacks (ignoring spec-intended paths like some `DstX/DstY` behavior).
- **Study notes**:
  - Read alongside test-suite cases for NPOT, MinMip overlap, encode/decode transitivity.
  - Cross-check assumptions versus actual hardware traces; this doc is strongly empirical and driver-bug-driven.

---

## `sources/gaming/vkd3d-proton/docs/single_dispatch_capture.md`

- **Purpose**: Document a workflow to isolate and replay a **single problematic compute dispatch** for performance/debug comparisons across drivers and implementations.
- **Key symbols/config**:
  - Profiling toggle: `-Denable_profiling=true`.
  - Runtime env: `VKD3D_TIMESTAMP_PROFILE=/tmp/game.csv`, shader extraction via `VKD3D_SHADER_DUMP_PATH`.
  - Analysis tool: `programs/vkd3d-timestamp-profile.py` (`--threshold`, `--count`, first/second CSV compare).
  - Export path: RenderDoc plugin (`rdoc-helper-utils` exporter) -> `capture.json` for `d3d12-replayer`.
- **Dependencies**:
  - External tools: RenderDoc, exporter plugin, `d3d12-replayer`, AgilitySDK DLL placement on Windows.
  - Requires new enough vkd3d-proton/dxil-spirv to embed non-semantic signature/root-signature metadata (`NonSemantic.dxil-spirv.signature` ops).
- **Integration role**:
  - Bridges in-game workload -> RenderDoc capture -> reproducible standalone replay for A/B testing (native D3D12 vs vkd3d-proton on Linux/Windows).
- **Risks/limitations**:
  - Timestamp profiling is coarse; barriers/timestamp overhead can perturb behavior.
  - Export replay quality depends on finding correct original DXIL and metadata fidelity.
  - Compute-focused by default; graphics coverage is possible but not first-class in this flow.
- **Study notes**:
  - Start with heavy-hitter identification (hash + RootSig), then isolate dispatch in RenderDoc.
  - Use high replay iterations/dispatch counts to saturate GPU before drawing conclusions.

---

## `sources/gaming/vkd3d-proton/docs/syncval.md`

- **Purpose**: Describe vkd3d-proton’s **instrumented synchronization hazard validation** using expect/assume plus a large Bloom-filter side buffer.
- **Key symbols/config**:
  - Enable path: `VKD3D_CONFIG=instruction_qa_checks`.
  - Hash filters: `VKD3D_QA_HASHES=...` with `sync` / `sync-compute`.
  - Bloom buffer sizing: `VKD3D_BLOOM_BUFFER_SIZE_LOG2` (runtime/perf tradeoff).
  - Per-invocation identity: `AllocateInvocationID()` + lock bits in top payload bits for false-positive suppression.
  - 64-bit payload layout tracks byte/word hazard classes (load/store/atomic/indirect-read).
- **Dependencies**:
  - dxil-spirv insertion of `OpAssumeTrueKHR` instrumentation and associated control/payload protocols.
  - GPU requirements: heavy atomic usage, large buffer clears (`vkCmdFillBuffer`), ReBAR-readable control block for CPU polling.
- **Integration role**:
  - Debug/QA feature for finding GPU-side sync bugs in real workloads where full formal validation is impractical.
  - Hooks into barrier events (`SHADER_READ/WRITE`) and breadcrumbs/dispatch IDs for triage.
- **Risks/limitations**:
  - Bloom-filter false positives are expected; lock-set heuristics can introduce false negatives.
  - 16-byte granularity misses cross-boundary accesses.
  - Very high runtime overhead (100+ MiB clears, many atomics), often only “barely interactive.”
  - Some hazard classes (indirect-read instrumentation) are noted as not fully implemented.
- **Study notes**:
  - Treat results probabilistically; reproduce with varied bloom sizes and targeted hash scopes.
  - Focus on pattern consistency across dispatch IDs to separate true cross-dispatch hazards from noise.

---

## `sources/gaming/vkd3d-proton/docs/workgraphs.md`

- **Purpose**: Specify an **emulated D3D12 Work Graphs** implementation in vkd3d-proton using conventional Vulkan compute/indirect dispatch pipelines, prioritizing debuggability and practical throughput.
- **Key symbols/config**:
  - Core push signature: `vkd3d_shader_node_input_push_signature` (multiple BDAs + node metadata).
  - Internal meta shaders:
    - `cs_workgraph_setup_gpu_input.comp`
    - `cs_workgraph_distribute_workgroups.comp`
    - `cs_workgraph_distribute_payload_offsets.comp`
  - Indirect command struct (`d3d12_workgraph_indirect_command`) with primary/secondary/expander dispatch triplet.
  - Feature assumptions: subgroup ops, 64-bit VA/BDA model, `VK_KHR_maximal_reconvergence`; optional `VK_EXT_device_generated_commands` and vendor-specific tuning flags.
- **Dependencies**:
  - Strong dxil-spirv cooperation (wrappers, specialization constants, metadata reflection, nonuniform usage).
  - Runtime queue/dispatch orchestration, barriers, payload expansion, and per-node specialization/ubershader paths.
- **Integration role**:
  - Enables Work Graph API behavior on Vulkan drivers lacking (or underperforming on) native WG implementations.
  - Keeps execution traceable in RenderDoc/breadcrumbs by decomposing graph behavior into explicit compute passes.
- **Risks/limitations**:
  - Memory pressure and scheduling complexity (ring/ping-pong buffers, amplification explosions, recursion depth).
  - Heuristic occupancy tuning for `NodeMaxDispatchGrid`; pathological graphs can still perform poorly.
  - Unimplemented/partial areas: `COLLECTION`, node overrides, full `IsValid`, multi-node GPU input robust handling.
  - Some paths are inherently “degenerate” to handle real demos (empty dispatch compaction, caps like <32k records for certain compaction heuristics).
- **Study notes**:
  - Understand four launch modes separately (thread/coalesced/broadcast/entry variants).
  - Follow dataflow in order: node emit -> counters -> workgroup distribution -> payload offset expansion -> node execution.
  - Performance section is empirical and valuable for driver-behavior expectations; don’t generalize without reproducing on target hardware/drivers.

