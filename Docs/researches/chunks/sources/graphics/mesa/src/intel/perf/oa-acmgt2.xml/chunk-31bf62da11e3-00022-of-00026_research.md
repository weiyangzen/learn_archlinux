## CHUNK: `sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml` (`chunk-31bf62da11e3-00022-of-00026`)

### Purpose
This chunk defines a large block of Intel ACMGT2 OA metric sets for the `ThreadDispatcher` domain. It maps low-level OA/NOA register programming to high-level per-counter metrics exposed through MDAPI-style metadata.

### Important symbols and configuration
- **Set series covered:** tail of one prior set, then `ThreadDispatcher21` through `ThreadDispatcher36` (set 36 is partial in this chunk).
- **Common set metadata:**
  - `chipset="ACMGT2"`
  - `mdapi_supported_apis="VK OGL OCL IO"`
  - unique `hw_config_guid` per set.
- **Shared base counters in nearly every set:**
  - `GpuTime` (`GPU_TIME ... $GpuTimestampFrequency`)
  - `GpuCoreClocks` (`GPU_CLOCK`)
  - `AvgGpuCoreFrequency` (`$GpuCoreClocks / $GpuTime`, capped by `$GpuMaxFrequency`)
- **Thread-dispatch counters rotate by XeCore/slice availability:**
  - Task shader throughput/event counters (`TASK_THREADGROUP_COUNT_*`, `TASK_THREAD_EXIT_COUNT_*`)
  - Stall/utilization percentages (`THREADGROUP_DISPATCH_RESOURCE_STALL_*`, `THREAD DISPATCH STALL *`)
  - Queue visibility counters (`THREADGROUP DISPATCH QUEUE0/QUEUE1 INPUT AVAILABLE *`)
  - Queue-active counters (`THREAD DISPATCH QUEUE0 ACTIVE *`)
- **Availability gating:** pervasive predicates like `$GtSlice5XeCore3` bind each counter to valid HW instances.
- **Register programming:**
  - Large `register_config type="NOA"` blocks (mostly `0x00009884/0x00009888` sequences).
  - `register_config type="OA"` blocks program mux/control registers (`0xD900+` etc.), with notable per-set differences (e.g., richer OA mask programming in set 35).

### Dependencies
- Intel OA infrastructure in Mesa that parses this XML and emits metric/query definitions.
- Hardware-specific OA/NOA register semantics for ACMGT2.
- Equation runtime symbols (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`) provided by the perf query pipeline.
- MDAPI/driver consumers expecting stable symbol names, groups, and GUIDs.

### Integration role
These sets provide **selectable hardware configurations** for profiling thread-dispatch behavior at per-XeCore granularity. Tooling chooses a set by GUID, programs OA/NOA registers, collects raw counters, then applies XML equations to produce user-facing metrics.

### Risks
- **Copy/paste drift risk:** many near-duplicate sets with index-shifted names/availability/equations; easy to misalign XeCore index vs predicate/register select.
- **Silent semantic errors:** incorrect `equation` source slot (`B n`/`C n`) can yield plausible but wrong percentages.
- **Register fragility:** tiny NOA/OA value changes can invalidate an entire metric set.
- **Partial-chunk limitation:** set 36 is truncated here, so full validation of that set is not possible from this chunk alone.

### Study notes
- Sets `21–32` mostly cycle task/exit/resource-stall coverage across XeCore groups.
- Sets `33–34` introduce queue input-availability families (queue0 then queue1) across many XeCores.
- Sets `35+` shift to queue-active and dispatch-stall style counters with more complex OA mask programming, suggesting a different mux strategy than earlier sets.
