# Research: sources/multimedia/sof/tools/topology/topology1/platform/imx/imx8.m4

Source group: `group-026189-8daedf91e2ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/topology/topology1/platform/imx/imx8.m4`

**Purpose**
- Platform-specific M4 configuration for i.MX8QXP in SOF topology generation.
- Defines memory capability macros and scheduler MIPS tuning tokens for different pipeline classes (low-latency, media, DAI IRQ-driven).

**Important symbols / configuration**
- `include(\`memory.m4')`: pulls in memory capability helper macros/constants.
- Memory capability defines:
  - `PLATFORM_DAI_MEM_CAP` = `MEM_CAP_RAM | MEM_CAP_DMA | MEM_CAP_CACHE`
  - `PLATFORM_HOST_MEM_CAP` = `MEM_CAP_RAM | MEM_CAP_DMA | MEM_CAP_CACHE`
  - `PLATFORM_PASS_MEM_CAP` = `MEM_CAP_RAM | MEM_CAP_DMA | MEM_CAP_CACHE`
  - `PLATFORM_COMP_MEM_CAP` = `MEM_CAP_RAM | MEM_CAP_CACHE` (not DMA-capable)
- Scheduler vendor tuples:
  - `pipe_ll_schedule_plat_tokens`: `SOF_TKN_SCHED_MIPS "50000"`
  - `pipe_media_schedule_plat_tokens`: `SOF_TKN_SCHED_MIPS "100000"`
  - `pipe_dai_schedule_plat_tokens`: `SOF_TKN_SCHED_MIPS "5000"`
- `W_DATA(...)` wraps each tuple set for later topology object emission.

**Dependencies**
- Direct: `memory.m4` and M4/topology helper macros (`MEMCAPS`, `W_VENDORTUPLES`, `W_DATA`, `LIST`, `sof_sched_tokens`).
- Indirect: SOF topology build system consuming these platform tokens into final firmware topology blobs.

**Integration role**
- Serves as i.MX8 platform override layer used by topology templates/pipelines.
- Provides platform defaults consumed when generating pipeline scheduling metadata and component/buffer memory placement constraints.

**Risks / caveats**
- Hardcoded MIPS values may be stale for new workloads or firmware behavior; mis-tuning can cause underruns or excess power use.
- `PLATFORM_COMP_MEM_CAP` excludes DMA; components requiring DMA-capable buffers could fail if assumptions diverge.
- Token formatting/spacing is macro-sensitive in M4; subtle syntax changes can break generated topology silently until build/runtime validation.

**Study notes**
- Compare with other platform `*.m4` files to identify i.MX8-specific deltas in MIPS and memcaps.
- Trace where `pipe_*_schedule_plat` objects are referenced in pipeline definitions to understand effective scheduling policy.
- Validate runtime impact by correlating these MIPS settings with XRUN/perf logs on i.MX8 targets.

