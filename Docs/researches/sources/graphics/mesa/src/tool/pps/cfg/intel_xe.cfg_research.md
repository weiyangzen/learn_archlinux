# Research: sources/graphics/mesa/src/tool/pps/cfg/intel_xe.cfg

Source group: `group-021765-ca7a373b0022`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/tool/pps/cfg/amd.cfg`

- **Purpose**: AMD-focused short Perfetto trace preset for Mesa GPU stage timing plus Mesa userspace trace events.
- **Important config/symbols**:
  - `buffers.size_kb: 16384`, `fill_policy: RING_BUFFER`
  - Data sources: `gpu.renderstages.amd`, `track_event` with `mesa.default` and `mesa.slow`
  - Capture/output: `duration_ms: 2000`, `write_into_file: true`, `file_write_period_ms: 500`, `flush_period_ms: 500`
- **Dependencies**: Perfetto tracing runtime, Mesa tracepoint categories (`mesa.default`, `mesa.slow`), AMD renderstage producer support.
- **Integration role**: Vendor-specific lightweight preset for quick AMD render pipeline investigations.
- **Risks**: No GPU counter/ftrace sources, so kernel scheduling/fence correlation is limited; short 2s window can miss intermittent issues.
- **Study notes**: Good “fast triage” config; expand with counters/ftrace when bottleneck cause is unclear.

## FILE: `sources/graphics/mesa/src/tool/pps/cfg/gpu.cfg`

- **Purpose**: Minimal multi-driver GPU counter sampling preset.
- **Important config/symbols**:
  - `buffers.size_kb: 1024` with `RING_BUFFER`
  - Counter sources: `gpu.counters.i915`, `gpu.counters.panfrost` at `1_000_000_000 ns`; `gpu.counters.v3d` at `100000 ns`
  - `duration_ms: 16000`
- **Dependencies**: Perfetto GPU counter producers for i915/panfrost/v3d; driver/kernel support per platform.
- **Integration role**: Generic counter-only profile intended to run across different GPU backends with whichever source exists.
- **Risks**: Very small buffer for a 16s run; mixed sampling periods reduce comparability; no explicit file flushing/writing settings here.
- **Study notes**: Check whether `v3d` high-frequency sampling is intentional; align periods before cross-platform comparisons.

## FILE: `sources/graphics/mesa/src/tool/pps/cfg/intel.cfg`

- **Purpose**: Intel (i915) focused, short but deep trace combining kernel ftrace, GPU counters, renderstages, and Mesa track events.
- **Important config/symbols**:
  - `buffers.size_kb: 16384`, `RING_BUFFER`
  - `linux.ftrace` with large event set (DRM, dma_fence, scheduler, cpufreq_interactive, etc.), `buffer_size_kb: 65536`, `drain_period_ms: 1000`
  - `gpu.counters.i915` at `100000 ns`
  - `gpu.renderstages.intel`
  - `track_event` categories: `mesa.default`, `mesa.slow`
  - `duration_ms: 1200`, periodic write/flush enabled at `500 ms`
- **Dependencies**: Tracefs/ftrace availability and permissions, i915 counter support, Mesa instrumentation categories.
- **Integration role**: Correlates GPU stage timing with kernel scheduling/fence activity for Intel performance debugging.
- **Risks**: High event volume in short window can still drop data; some ftrace events may not exist on all kernels/configs.
- **Study notes**: Strong for causality analysis (userspace + kernel), but expensive; prune ftrace events for lower perturbation.

## FILE: `sources/graphics/mesa/src/tool/pps/cfg/intel_xe.cfg`

- **Purpose**: Intel Xe variant of the Intel tracing preset.
- **Important config/symbols**:
  - Same ftrace/track_event/renderstage structure as `intel.cfg`
  - Key change: `gpu.counters.xe` (not i915), `counter_period_ns: 100000`
  - Same output cadence and `duration_ms: 1200`
- **Dependencies**: Xe GPU counter producer support, kernel ftrace events, Mesa Intel renderstage instrumentation.
- **Integration role**: Drops into Xe stacks while preserving the same correlation model used in i915 profiling.
- **Risks**: Same high-overhead/trace-drop risks as `intel.cfg`; kernel event availability still platform-dependent.
- **Study notes**: Useful A/B companion to `intel.cfg` when migrating or comparing i915 vs Xe environments.

## FILE: `sources/graphics/mesa/src/tool/pps/cfg/system.cfg`

- **Purpose**: Broad “system-wide” Perfetto profile that combines multi-vendor GPU telemetry with kernel/process tracing.
- **Important config/symbols**:
  - File/flush behavior documented inline: `write_into_file: true`, `file_write_period_ms: 500`, `flush_period_ms: 2000`
  - `duration_ms: 7000`
  - Main buffer: `size_kb: 65536`, `fill_policy: DISCARD`
  - GPU sources for msm/intel/amd/panfrost/v3d: counters, renderstages, plus `gpu.memory.msm`
  - Two `track_event` entries (one mostly empty/commented, one enabling `mesa.default`/`mesa.slow`)
  - Large `linux.ftrace` event list + `linux.process_stats` + `perfetto.metatrace`
  - `producers` tuning for `perfetto.traced_probes` shared memory/page size
- **Dependencies**: Broad kernel tracepoint coverage, multiple driver producers, process stats + metatrace support, traced_probes producer.
- **Integration role**: Master diagnostic profile for heterogeneous systems and cross-layer GPU/CPU/system investigations.
- **Risks**: Highest overhead among these configs; potential event loss/selection bias under `DISCARD`; duplicate `track_event` blocks can be confusing to maintain.
- **Study notes**: Treat as a superset template; derive narrower task-specific configs by pruning data sources/events and tuning sampling/flush cadence.

