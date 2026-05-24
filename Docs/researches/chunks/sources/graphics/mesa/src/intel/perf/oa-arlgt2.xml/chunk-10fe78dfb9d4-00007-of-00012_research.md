## `sources/graphics/mesa/src/intel/perf/oa-arlgt2.xml` (CHUNK `chunk-10fe78dfb9d4-00007-of-00012`)

**Purpose**
- Defines ARLGT2 OA/NOA performance metric sets (`Ext128` through `Ext163` visible here) for Mesa Intel perf.
- Encodes how raw OA report slots (`A/B/C ... READ`) map to derived counters via equation DSL (`UADD`, `UMUL`, `FDIV`), plus hardware register programming needed to collect them.

**Important symbols/configuration**
- Common baseline counters repeated in each set: `GpuTime`, `GpuCoreClocks`, `AvgGpuCoreFrequency`.
- Per-set identity and integration keys: `name="ExtNNN"`, `symbol_name`, `underscore_name`, `hw_config_guid`, `chipset="ARLGT2"`.
- Common metadata: `mdapi_supported_apis="VK OGL OCL IO"`, `oa_format="256B_GENERIC_NOA16"`.
- Availability gates used heavily: `$GtSlice0`, `$GtSlice1`, `$GtSlice*XeCore*`.
- Register programming blocks:
  - `register_config type="NOA"`: long sequences on `0x9884/0x9888` plus setup/teardown writes.
  - `register_config type="OA"`: mux/control writes around `0xD900` family and sometimes `0xD940+` pairs.

**Counter families visible in this chunk**
- `Ext128-129`: URB read/write/cross-slice read (slice0 vs slice1 variants).
- `Ext130-133`: `EARLY_DEPTH_STENCIL_TEST_FAIL_P_ZPIPE{0..3}`.
- `Ext134-141`: HiZ ambiguous counters (`AMBIG_NP` and `AMBIG_P`) across zpipes/slices.
- `Ext142-149`: HiZ fail counters (`FAIL_NP`, `FAIL_P`) across zpipes/slices.
- `Ext150-153`: HiZ pass counters (`PASS_P`) across zpipes/slices.
- `Ext154`: HiZ/IZ subspan latency FIFO-full and IZ output-ready percentages for zpipe0..3.
- `Ext155`: command parser engine busy percentages and dispatch/draw/flush event counts.
- `Ext158`: RT input message and traversal input ray counts per XeCore0..7.
- `Ext159-160`: RT closest-hit thread ray dispatch counts (slice0 then slice1 XeCores).
- `Ext161-162`: RT miss-thread ray dispatch counts (slice0 then slice1 XeCores).
- `Ext163` begins RT any-hit dispatch (truncated in this chunk).

**Dependencies and integration role**
- Depends on Intel OA hardware report layout and NOA mux programming semantics.
- Consumed by Mesa Intel perf metric generation/runtime (XML-driven metric definitions).
- Designed for MDAPI-style exposure (groups, usage flags, hw unit types), enabling tools/profilers to query consistent metric sets per chipset.

**Risks / review hotspots**
- High copy/paste risk: many near-identical sets differ by tiny address/value/equation changes.
- Slice/pipe remapping errors are easy to introduce (`B` vs `C` slots swap patterns across slice0/slice1 variants).
- Throughput counters labeled `bytes` are weighted bucket sums; semantic interpretation should be validated against HW spec.
- This chunk is partial (starts mid-set and ends mid-`Ext163`), so full set completeness/cross-file consistency cannot be confirmed here.

**Study notes**
- Validate symmetry by pairing slice0/slice1 sets and zpipe0..3 variants.
- Track each metric family by `Ext` range; this file is effectively a catalog of small, specialized OA profiles.
- When auditing changes, diff both `equation` and `NOA/OA` register blocks together; either side alone is insufficient.
