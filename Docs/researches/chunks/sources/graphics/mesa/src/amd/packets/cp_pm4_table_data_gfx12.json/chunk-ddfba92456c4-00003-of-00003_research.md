## Chunk Notes: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json` (chunk 3/3)

### Purpose
This tail chunk defines GFX12 PM4 packet layouts (Type-3 commands) and the `execute_indirect_v2_structures` formats for both `pfp` and `mec`. It is a schema-style hardware interface map: per-command enums plus exact bit ranges for each dword/word variant.

### Important symbols and configuration
- **Synchronization / signaling packets**
  - `RELEASE_MEM`: richest control surface here (`event_type`, `event_index`, `gcr_cntl`, `dst_sel`, `int_sel`, `data_sel`, MES-related fields, optional compare/int context payload paths).
  - `WAIT_REG_MEM` and `WAIT_REG_MEM64`: polling predicates (`function`), source (`mem_space`), op mode (`operation`), ref/mask/poll interval.
  - `FENCE_WAIT_MULTI`: multi-fence polling with engine/cache policy.
- **Command stream control**
  - `INDIRECT_BUFFER`: IB base/size, chaining, VMID, privilege, temporal policy.
  - `REWIND`, `NOP`.
- **Register programming packets**
  - `SET_CONFIG_REG`, `SET_SH_REG`, `SET_SH_REG_INDEX`, `SET_UCONFIG_REG`, plus `*_PAIRS` / packed forms.
  - `LOAD_SH_REG_INDEX` for memory-driven shader-reg loading.
- **Memory/cache/TLB operations**
  - `WRITE_DATA`, `INVALIDATE_TLBS`, `PRIME_UTCL2`, `HDP_FLUSH`.
- **Instrumentation**
  - `PERF_COUNTER_WINDOW`, `PERFMON_CONTROL`, `TIMESTAMP`.
- **Indirect execution structure tables**
  - `execute_indirect_v2_structures` for `pfp` and `mec` include `InitMemcpy`, `UpdateMemcpy`, `Dispatch`, `Dispatch_TaskMesh`, and userdata/draw-related formats (with engine-specific differences).

### Dependencies
- Depends on PM4/GFX12 naming conventions and shared header semantics (`PM4_TYPE_3_HEADER`).
- Data dependency for packet-building/parsing layers that must match these bitfield definitions exactly.
- Cross-coupled with engine-specific paths (`pfp` vs `mec`) and indirect execution logic.

### Integration role
This chunk is the low-level contract between higher-level driver command emission and GPU firmware/hardware decode. It centralizes packet metadata so emit/validation/generation paths can remain table-driven instead of hardcoding bit positions in multiple places.

### Risks
- **Bitfield correctness risk:** many reserved bits and split address forms (`*_lo` with low-bit reservation) make off-by-one/shift bugs likely.
- **Semantic mismatch risk:** `WAIT_REG_MEM` vs `WAIT_REG_MEM64`, and `RELEASE_MEM` mode combinations (`dst_sel`/`int_sel`/`data_sel`) are easy to misuse.
- **Engine divergence risk:** `execute_indirect_v2` structs differ between `pfp` and `mec`; mixing layouts can corrupt indirect execution.
- **Forward-compat risk:** reserved values/fields may become meaningful later; writers must preserve defined reserved behavior.

### Study notes
- Read commands by functional clusters: sync/fence, register writes, memory/cache ops, indirect execution.
- For each packet, map:
  1. enum value space,
  2. word index,
  3. bit slices,
  4. mutually exclusive word variants (`a`/`b`/`c` paths).
- Pay special attention to address alignment encodings (`bits 31:2` / `31:3`) and to `temporal`/cache policy fields that can affect performance and ordering.
