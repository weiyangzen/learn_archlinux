## Chunk Notes: `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (chunk-8a055b81cb26-00011-of-00011)

### Purpose
- This tail chunk defines multiple **MTLGT3 OA metric sets** (`Ext604`, `Ext1000`–`Ext1007`, `Ext1010`) used for Intel GPU performance collection.
- It focuses on **Xe Vector Engine (XVE)** activity/stall/instruction breakdowns, plus one 3D/sampler/output-merger set (`Ext1010`).
- It also contains hardware programming blocks (`register_config`) for `OA`, `NOA`, and `FLEX` to mux the right counters into OA reports.

### Important symbols and configuration
- Common baseline counters repeated in each set:
  - `GpuTime` from `GPU_TIME`
  - `GpuCoreClocks` from `GPU_CLOCK`
  - `AvgGpuCoreFrequency = GpuCoreClocks * 1e9 / GpuTime`
- Set IDs and binding:
  - Each set has `chipset="MTLGT3"` and unique `hw_config_guid`.
  - `mdapi_supported_apis="VK OGL OCL IO"` signals intended cross-API exposure.
- Equation style:
  - Stack/RPN-like equations (`READ`, `UMUL`, `UDIV`, `FDIV`) convert raw OA slots (`A n`, `B n`, `C n`) into events/percentages.
- Notable set themes:
  - `Ext604`: threadgroup dispatch queue active cycles by per-XE-core lanes (`B`/`C` slots), with slice/core availability gates.
  - `Ext1000`: aggregate XVE activity/stall/threads occupancy and ALU0/ALU1/XMX/SEND/CONTROL utilization.
  - `Ext1001`: ALU0/ALU1 instruction execution split by shader stage (VS/HS/DS/FS/CS/async CS).
  - `Ext1002`: ray-tracing shader class split (AHS/CHS/MS) for ALU0/ALU1/SEND.
  - `Ext1003`: XVE active cycles split by stage families (VS/HS/DS/PS/CS/async/MS/TS/RT).
  - `Ext1004`: XVE stall cycles split by same stage families.
  - `Ext1005`: numeric datatype mix (FP16/FP32/FP64/INT16/INT32/MATH, XMX BF16/FP16/INT8).
  - `Ext1006`: SEND instruction split by stage (VS/PS/GS/HS/DS/CS/async/MS/TS + total).
  - `Ext1007`: GS/MS/TS-focused active/stall and ALU0/ALU1 execution.
  - `Ext1010`: sampler/raster/output counters (`SAMPLER_2X2_READ`, `PIXEL_WRITE`, `PIXEL_BLEND`, raster sample output, post-PS fail).

### Dependencies
- Relies on globally defined metric variables/macros from the full XML context:
  - `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$EuCoresTotalCount`, `$VectorEngineTotalCount`, `$VectorEngineThreadsCount`.
- Depends on OA/NOA/FLEX register programming support in Intel perf infrastructure and kernel driver interfaces.
- Availability guards (example: `$GtSlice0XeCore*`) depend on platform topology detection.

### Integration role
- This chunk is effectively a **catalog of selectable metric sets** consumed by Mesa Intel perf tooling and MDAPI-compatible clients.
- `hw_config_guid` + register programming define the hardware mux state; counter equations define how user tools interpret report fields.
- Repeated OA config blocks imply consistent report format while FLEX/NOA blocks specialize the measured signal group per set.

### Risks and gotchas
- Wrong FLEX/NOA programming can silently remap signals, yielding plausible-but-wrong metrics.
- Stage naming aliases (`FS` symbol uses `PS` in some symbols/underscore names) can confuse downstream mapping.
- Percent metrics normalized by `$GpuCoreClocks` and `$EuCoresTotalCount` require correct device constants; bad constants distort utilization.
- Some sets omit NOA/FLEX (or only OA), so expected depth varies by set.
- This is a partial chunk; full-file cross-check is needed before changing slot indices (`A/B/C n`) or GUID associations.

### Study notes
- Pattern to learn: most sets provide both **raw event counters** and corresponding **utilization percentages** from the same OA slot.
- Useful mental map:
  - `A` slots: main programmable signals (XVE/stage/datatype focus).
  - `B/C` slots in this chunk: per-core dispatch detail (`Ext604`).
  - `OA` block: stable report control/reset-style config across sets.
- For debugging, compare pairs like `XVE_*` event vs `XVE_*_UTILIZATION`; mismatches often indicate normalization/config issues rather than workload behavior.
