### Chunk Notes: [`oa-acmgt2.xml`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/perf/oa-acmgt2.xml) (chunk-31bf62da11e3-00008-of-00026)

**Purpose**
- This chunk defines Intel ACMGT2 OA metric sets for geometry pipeline and L1 cache behavior, plus a trailing piece of front-end command parser counters.
- It describes how raw OA/NOA register streams are converted into named performance counters for MDAPI/Perf tooling.

**Important symbols and configuration**
- Metric sets in view: `Geometry1`..`Geometry5`, `L1Cache1`..`L1Cache12` (with `L1Cache12` truncated at chunk end).
- Common counter metadata fields: `symbol_name`, `underscore_name`, `description`, `data_type`, `units`, `semantic_type`, `equation`, `availability`, `mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`.
- Reused base counters/formulas:
  - `GpuCoreClocks` via `GPU_CLOCK 0 READ`.
  - `GpuTime` via `GPU_TIME 0 READ ... $GpuTimestampFrequency UDIV`.
  - `AvgGpuCoreFrequency` derived from `$GpuCoreClocks / $GpuTime`.
- Equation DSL patterns:
  - Raw reads: `B n READ`, `C n READ`, `GPU_CLOCK`, `GPU_TIME`.
  - Math ops: `UADD`, `FADD`, `FDIV`, `UMUL`, `UDIV`.
  - Cross-counter refs: `$GpuCoreClocks`, `$GpuTime`, `$GpuMaxFrequency`.
- Hardware gating:
  - Slice/XeCore availability macros such as `$GtSlice2`, `$GtSlice5XeCore3`.
  - Distinct `hw_config_guid` per set.
- Register programming blocks:
  - `register_config type="NOA"` large mux/programming tables (mostly `0x00009884` / `0x00009888` sequences).
  - `register_config type="OA"` OA control/mask registers (`0xD900` family, `0x2B2C`, etc.).

**Dependencies**
- Depends on Intel OA metric evaluator understanding the equation DSL and symbolic references.
- Depends on platform topology symbols (`$GtSlice*`, `$GtSlice*XeCore*`) being provided by surrounding metric infrastructure.
- Depends on driver/runtime applying the register configs exactly as listed per set.

**Integration role**
- Supplies prebuilt ACMGT2 telemetry sets consumed by Mesa Intel perf collection paths and MDAPI-style reporting.
- Splits observability by subsystem:
  - Geometry sets: clipper/vertex fetch/stripsfan readiness and cull/output counts.
  - L1Cache sets: input-ready/output-ready percentages and L3 read/write traffic per XeCore grouping.

**Risks / review hotspots**
- High copy-paste risk across near-duplicate sets (`L1Cache1-12`): wrong slice/XeCore mapping can silently skew data.
- Availability-mask mismatches could expose counters on unsupported hardware partitions.
- Derived counters divide by time/clock references; very short or invalid samples can produce unstable values.
- Register tables are opaque and dense; small edit mistakes are hard to detect without hardware validation.
- Chunk boundaries show incomplete context:
  - Starts mid-counter block (`COMMAND_PARSER...` section).
  - Ends with truncated `L1Cache12` counter (`equatio...`), so this is not a complete XML fragment.

**Study notes**
- The file appears generated or heavily templated: same equation structure repeated across slices/XeCores with index shifts.
- A practical verification strategy is differential checks:
  - Compare per-slice set variants for only expected symbol/index changes.
  - Validate `availability` macro aligns with symbol naming (`XECOREn` -> correct slice group).
  - Confirm NOA/OA register blocks remain consistent with their paired set GUID and counter layout.
