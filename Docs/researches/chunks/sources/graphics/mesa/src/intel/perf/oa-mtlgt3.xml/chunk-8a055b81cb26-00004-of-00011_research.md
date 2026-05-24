### CHUNK Notes — `sources/graphics/mesa/src/intel/perf/oa-mtlgt3.xml` (`chunk-8a055b81cb26-00004-of-00011`)

**Purpose**
- This chunk defines many MTLGT3 OA metric `set`s (`Ext61` through `Ext96`, partial), each bundling:
  - logical counters (name, equation, units, availability)
  - low-level `register_config` programming for `NOA` and `OA`.
- It maps hardware counter wiring into user-facing metrics for GPU profiling.

**Important symbols / configuration**
- Repeated base counters in almost every set:
  - `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Per-set identity/metadata:
  - `name`, `symbol_name`, `underscore_name`, `hw_config_guid`, `mdapi_supported_apis`.
- Counter equation language uses ops like:
  - `READ`, `UADD`, `FADD`, `UMUL`, `FDIV`, `UDIV`.
- Hardware mux programming is dominated by:
  - `NOA` writes to `0x00009884` / `0x00009888` (+ `0x00000D04` setup),
  - `OA` control/mask writes to `0x0000D9xx`, `0x0000DC40`, `0x0000DD40`, `0x00002B2C`.
- Availability gates partition counters by XeCore topology:
  - `$GtSlice0XeCore[0-3]`, `$GtSlice1XeCore[0-3]`.

**Metric families appearing in this chunk**
- XVE SLM fence / atomic message counts.
- Dataport input-available and output-ready percentages.
- Dataport byte read / byte write volumes.
- Dataport texture cache access / hit counts.
- XVE Dataport read/write/atomic message counts.
- Dataport register response counts.

**Dependencies**
- Depends on Mesa Intel perf metric ingestion/generation pipeline (XML parser + OA metric compiler).
- Depends on MDAPI naming/metadata conventions (`mdapi_group`, `mdapi_usage_flags`, `mdapi_hw_unit_type`).
- Depends on correct MTLGT3 hardware register semantics for OA/NOA mux programming.

**Integration role**
- Serves as a chipset-specific metric catalog used by runtime profiling tools.
- `ExtNN` sets appear to split a larger metric space into selectable hardware-programmable bundles, often separating slice0 vs slice1 and XeCore subsets.

**Risks / review hotspots**
- High copy/paste risk in large hex register sequences; subtle lane/slice swaps are easy to introduce.
- Mixed numeric semantics across similar counters (`uint64` vs `float`, `U*` vs `F*`) can cause consistency bugs.
- OA masks differ across sets; incorrect mask bits can silently zero or alias counters.
- Availability predicates must match equation channel mapping (`B`/`C` lanes), otherwise counters can report wrong-core data.
- This is a partial chunk (ends mid-`Ext96` `register_config`), so structural completeness cannot be validated here.

**Study notes**
- Read sets in pairs/groups: many are mirrored between slice0 and slice1 with channel remaps.
- Validate each counter family by tracing:
  1. equation lanes (`B n`/`C n`)
  2. availability gate
  3. corresponding NOA mux writes.
- Treat `hw_config_guid` as stable external contract IDs when comparing revisions.
