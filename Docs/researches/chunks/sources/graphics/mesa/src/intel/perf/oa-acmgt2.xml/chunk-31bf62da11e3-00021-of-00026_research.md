## `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (chunk `31bf62da11e3-00021-of-00026`)

### Purpose (observed in this chunk)
- Defines Intel ACMGT2 OA metric sets for Mesa/MDAPI export, focused on:
  - Per-XeCore sampler cache miss counting (`SAMPLER_TEXTURE_CACHE_MISS_XECORE0..15`).
  - Large family of `ThreadDispatcher*` sets (`ThreadDispatcher1` through start of `ThreadDispatcher20`) for compute/task-dispatch telemetry.
- Each set combines counter formulas plus low-level `NOA` and `OA` register programming blocks.

### Important symbols/configuration
- Common base counters repeated per set:
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency UDIV`)
  - `GpuCoreClocks` (`GPU_CLOCK 0 READ`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks * 1e9 / $GpuTime`, capped by `$GpuMaxFrequency`)
- Per-unit counter gating:
  - `availability="$GtSlice*XeCore*"` controls when a counter exists.
- Thread dispatcher counter variants seen:
  - `GPGPU_THREADGROUP_COUNT_*`
  - `ASYNC_GPGPU_THREADGROUP_COUNT_*`
  - `ASYNC_GPGPU_THREAD_EXIT_COUNT_*`
  - `TASK_THREADGROUP_COUNT_*`, `TASK_THREAD_EXIT_COUNT_*`
  - `THREADGROUP_DISPATCH_RESOURCE_STALL_*` (float percent: `B 0 READ 100 UMUL $GpuCoreClocks FDIV`)
- MDAPI metadata fields are consistently populated:
  - `mdapi_group="GPU|Sampler|ThreadDispatcher"`
  - `mdapi_usage_flags="Tier1 ... Frame Batch Draw"`
  - `mdapi_hw_unit_type="gpu|dualsubslice"`
  - Per-set `hw_config_guid` is unique.

### Dependencies
- Symbol/equation runtime depends on predefined variables/macros:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$GtSlice*XeCore*`.
- Hardware programming dependencies:
  - Repeated writes to `0x00009884/0x00009888` in `NOA` configs.
  - OA mux/control registers (`0x0000D900+`, plus filter/mask words like `0xD940..0xD954`).
- Consumer side depends on Intel perf query pipeline parsing these XML sets and equations exactly.

### Integration role
- This chunk is the hardware-to-metric mapping layer for ACMGT2 perf queries:
  - Converts OA/NOA raw streams into named counters exposed to profiling clients (Vulkan/OpenGL/OpenCL/IO via MDAPI metadata).
  - Uses many near-identical per-XeCore sets to provide topology-localized dispatch visibility.

### Risks / quality concerns
- High copy-paste surface: many almost-identical `ThreadDispatcherN` blocks with small lane/index changes; easy to miswire one XeCore mapping or register word.
- Equation robustness: formulas dividing by `$GpuTime` or `$GpuCoreClocks` can be sensitive when measurement windows are extremely small/idle.
- Availability correctness is critical: wrong `$GtSlice*XeCore*` guard would expose invalid counters on unsupported slices.
- Register block ordering is dense and opaque; accidental reordering would silently skew metrics.

### Study notes
- Pattern to verify in adjacent chunks: `ThreadDispatcherN` appears to rotate XeCore roles across slices (dispatch/async/exit) with corresponding NOA payload variants.
- `ThreadDispatcher17+` introduces task-shader-specific telemetry and resource-stall percentage; treat as a functional subgroup distinct from earlier pure GPGPU dispatcher sets.
- For audit/debug, diff `ThreadDispatcherN` blocks structurally (counter names, availability macros, `0x9888` payload sequences) rather than line-by-line manually.
