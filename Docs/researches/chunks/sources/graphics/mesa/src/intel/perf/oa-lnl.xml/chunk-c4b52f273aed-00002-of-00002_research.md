### `sources/graphics/mesa/src/intel/perf/oa-lnl.xml` (CHUNK `chunk-c4b52f273aed-00002-of-00002`)

**Purpose**
- Defines Intel LNL OA metric sets near file end, especially `VectorEngineProfile` and `VectorEngineStalls`.
- Encodes both metric metadata (`counter` entries) and low-level programming (`register_config` for `OA`/`FLEX`) needed to collect those counters.

**Important symbols/configuration**
- Set-level identifiers:
  - `chipset="LNL"`, `oa_format="576B_PEC64LL"`, `mdapi_supported_apis="VK OGL OCL IO"`.
  - Stable IDs via `hw_config_guid` per set.
- Core counters repeated across sets:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`, `GPU_BUSY`.
- `VectorEngineProfile` focus:
  - Instruction/cache activity (`ICACHE_HIT/MISS`, many `XVE_INST_EXECUTED_*` variants).
  - Pipe utilization (`XVE_MULTIPLE_PIPE_ACTIVE`, `XVE_PIPE_ALU0_AND_ALU1_ACTIVE`, etc.).
  - Memory/cache/front-end signals (`L3_*`, command parser busy/dispatch, memory byte read/write/rate, `TLB_MISS`).
- `VectorEngineStalls` focus:
  - Stall taxonomy (`XVE_STALL_*`: `ALUWR`, `BARRIER`, `CONTROL`, `INSTFETCH`, `PIPESTALL`, `SBID`, `SENDWR`, etc.).
  - Queue pressure and resource stall counters for thread dispatch queues.
- Equation language:
  - Stack/RPN-like ops (`READ`, `UMUL`, `UDIV`, `FDIV`) over `PEC <idx>` streams and variables like `$EuCoresTotalCount`, `$XeCoreTotalCount`, `$GpuCoreClocks`, `$GpuTime`.
- Register programming:
  - Dense `OA` mux setup at `0x13000..0x130FC` plus replicated blocks `0x133xx/0x135xx/0x137xx`.
  - `FLEX` register writes (`0xE458`, `0xE558`, `0xE658`, `0xE758`, etc.), sometimes all zeroed depending on set.

**Dependencies**
- Depends on platform constants/variables resolved outside this chunk (`$GpuTimestampFrequency`, `$VectorEngineThreadsCount`, `$VectorEngineTotalCount`, etc.).
- Depends on OA counter infrastructure understanding `PEC` indices and applying this register mux config correctly.
- Depends on MDAPI consumers honoring declared groups/usage flags/unit semantics.

**Integration role**
- This XML is declarative input for Intel/Mesa perf metric generation and runtime OA query setup on Lunar Lake.
- Each set couples human-facing metric names/descriptions to exact hardware selector programming and normalization formulas.

**Risks**
- `PEC` index or register-address mismatches silently corrupt derived metrics.
- Percent metrics normalize by topology variables; wrong device enumeration (`EuCores`, `XeCore`, engine counts) skews all rates.
- Unit interpretation risk (e.g., `gbps` equations rely on `$GpuTime` scaling conventions defined elsewhere).
- Chunk begins mid-line, so one preceding register entry/context is truncated in this view.

**Study notes**
- Read these sets as: `counter equation -> required PEC slot -> OA register map selecting that slot`.
- Compare `VectorEngineProfile` vs `VectorEngineStalls` to separate throughput/utilization diagnosis from stall root-cause diagnosis.
- The repeated `0x133/0x135/0x137` patterns suggest multi-slice/engine programming symmetry; verify with full-file earlier sets for mapping conventions.
