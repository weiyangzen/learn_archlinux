### CHUNK: `sources/graphics/mesa/src/intel/perf/oa-tglgt2.xml` (chunk `...00003-of-00003`)

**Purpose (from visible slice)**  
This tail chunk defines Intel TGLGT2 OA metric-set data in XML: one partially visible metric set ending, plus a full `Metric set TestOa`. It maps human-facing counters to OA/NOA/FLEX register programming and counter equations used by Mesa Intel perf tooling.

**Important symbols / configuration**
- Metric set metadata:
  - `name="Metric set TestOa"`, `chipset="TGLGT2"`, `symbol_name="TestOa"`, `underscore_name="test_oa"`.
  - `mdapi_supported_apis="VK OGL OCL IO"`.
  - `hw_config_guid="6607f034-d053-40d1-8215-67c07f3041bb"`.
- Core counters in `TestOa`:
  - `GpuTime`: `GPU_TIME 0 READ ... $GpuTimestampFrequency UDIV` (ns conversion).
  - `GpuCoreClocks`: `GPU_CLOCK 0 READ`.
  - `AvgGpuCoreFrequency`: derived from `$GpuCoreClocks` and `$GpuTime`; capped by `$GpuMaxFrequency`.
- Test counters:
  - `Counter0..Counter7` read from `B 0..7`.
  - `Counter8`, `Counter9` read from `C 0..1`, with descriptions indicating expected validation behavior in IOStream/OAG/query modes.
- Register programming blocks:
  - `register_config type="NOA"`: long sequence writing mux/control values via `0x9884/0x9888` and setup registers like `0x0D04`, `0x9840`.
  - `register_config type="OA"`: OA unit control/filter programming (`0xD900`-`0xDC3C` ranges), including masks/compare fields.
  - `register_config type="FLEX"`: per-set FLEX config (`0xE65C = 0xFFFFFFFF` in `TestOa`; earlier set shows two FLEX writes).

**Dependencies**
- Depends on Mesa Intel perf metric XML schema and expression evaluator (`READ`, `UMUL`, `UDIV`, variable refs like `$GpuTimestampFrequency`).
- Hardware-specific dependency on Tiger Lake GT2 OA/NOA/FLEX register interface and counter slots (`B`/`C` domains).
- MDAPI-related metadata suggests interoperability expectations with external profiling ecosystems.

**Integration role**
- Acts as declarative source data for generated/runtime metric definitions: selecting this set should program listed registers, then expose counters with equations/units/semantics to profiling clients.
- `TestOa` appears to be a validation/bring-up-oriented set rather than workload KPI set (explicit “TestCounter*” naming and expected-value notes).

**Risks / correctness concerns**
- Highly brittle to register value mistakes: wrong mux/mask values can silently yield invalid counters.
- Mode-sensitive counters (`Counter8/9`) can confuse users if queried outside expected OA modes.
- Repeated writes to the same NOA address (`0x9888`) imply ordered command stream semantics; reordering or partial application would break behavior.
- Chunk-only visibility: cannot confirm surrounding set names, file-level invariants, or whether shared variables are defined elsewhere.

**Study notes**
- Cross-check these OA/NOA/FLEX tuples against generator scripts or Intel perf docs to understand field meanings, not just raw hex.
- Trace how `B n READ` / `C n READ` indices map to OA report layout in Mesa’s Intel perf code.
- Validate `TestOa` behavior by comparing expected `Counter8/9` values across IOStream, OAG query, and regular query paths.
