### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-ehl.xml` (chunk-b0fd86e3b0ed-00003-of-00003)

**Purpose**
- Defines EHL (Elkhart Lake) OA metric sets and hardware programming blocks used by Intel Mesa perf infrastructure.
- This chunk contains:
  - Tail of one large metric set (includes many pipeline/thread-dispatch counters plus NOA/OA/FLEX register configs).
  - Full `"Gpu Rings Busyness"` set (engine/ring utilization).
  - Full `"TestOa"` set (validation/test counters and synthetic config).

**Important symbols/configuration**
- Counter schema is consistent: `name`, `symbol_name`, `underscore_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, plus MDAPI metadata.
- Equation DSL examples:
  - Raw reads: `A 32 READ`, `B 0 READ`, `C 7 READ`
  - Derived rates/percent: `... 100 UMUL $GpuCoreClocks FDIV`
  - Time conversion: `GPU_TIME 0 READ 1000000000 UMUL $GpuTimestampFrequency UDIV`
- Thread dispatcher counters use per-subslice gating via `availability="$SubsliceMask ... AND"` and per-port symbols (`ThreadHeaderXXReadyPortY`).
- Register programming blocks:
  - `register_config type="NOA"`: long mux/program sequences via repeated writes to `0x00009888`, with selector/control via `0x00009884`.
  - `register_config type="OA"`: OA control registers (`0x2740`, `0x2710`, `0x2714`, `0x2720`, `0x2724`, and in some sets `0x2770+`).
  - `register_config type="FLEX"`: optional flex EU/perf routing registers (`0xE458`, `0xE558`, etc., and `0xE65C` in `TestOa`).
- Distinct set identities:
  - `symbol_name="GpuBusyness"` with `hw_config_guid="85254749-e937-4205-9b40-5df8847c9ee8"`.
  - `symbol_name="TestOa"` with `hw_config_guid="4cbcfaf7-3c0c-42b8-a324-b1e58329c732"`.

**Dependencies**
- Consumed by Mesa Intel perf metric generation/runtime (XML-driven OA metric registration and query programming).
- Depends on OA report field layout/banks (`A/B/C`, `GPU_TIME`, `GPU_CLOCK`) and platform constants (`$GpuCoreClocks`, `$GpuTimestampFrequency`, `$GpuMaxFrequency`, `$SubsliceMask`, `$EuSubslicesTotalCount`).
- MDAPI-facing metadata (`mdapi_*`) suggests interoperability with Intel Metrics Discovery / tooling layers.

**Integration role**
- `"Gpu Rings Busyness"` provides system-level engine occupancy (Render/Vdbox0/Vdbox1/Vebox/Blitter/AnyRing), useful for cross-engine bottleneck analysis.
- `"TestOa"` is a diagnostics/validation set to verify counter plumbing and equation correctness, not a workload-analytic production set.
- The preceding set tail shows deeper 3D/L3/EU/thread-dispatch observability integrated into the same OA configuration framework.

**Risks**
- Very high fragility: incorrect NOA/OA register ordering or values can silently corrupt metrics.
- Equation/field-index mismatch risk (`A/B/C` slot assumptions must match programmed mux and report format).
- Availability masking errors can expose invalid subslice counters on fused/disabled hardware.
- Duplicate/overlapping OA control values across sets can cause hard-to-debug misreads if set switching is mishandled.

**Study notes**
- Treat each metric set as an atomic tuple: counters + equations + NOA/OA/FLEX programming + `hw_config_guid`.
- For debugging, first validate base counters (`GpuTime`, `GpuCoreClocks`) before trusting derived percentages/frequencies.
- In this chunk, ring busy metrics are a compact reference for interpreting `C` bank fields; `TestOa` is the best entry point for verifying raw counter mapping end-to-end.
