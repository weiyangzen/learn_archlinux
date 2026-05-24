## CHUNK `chunk-0b23199b4cf1-00002-of-00003`  
Source: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json` (bytes `262144-524288`)

### Purpose
- This chunk is a middle slice of the GFX11 PM4 packet metadata table.
- It defines Type-3 packet layouts (`PM4_TYPE_3_HEADER` + per-word bitfields) for many command processor packets.
- It covers late `gfx` packet definitions and begins the `mec` section (compute engine variants).

### Important Symbols / Configuration
- Core schema pattern:
  - `enum`: symbolic values for bitfield choices.
  - `word`: per-DWORD layout (`"1"`, `"2"`, …), often with alternative interpretations (`a`/`b`/`c`/`d`/`e`) based on enum-selected mode.
  - Bit metadata uses `bits`, `bits_str`, `bits_int`.
- Major packet families in this slice:
  - Memory/atomic/sync: `ATOMIC_GDS`, `ATOMIC_MEM`, `ACQUIRE_MEM`, `RELEASE_MEM`, `WRITE_DATA`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `FENCE_WAIT_MULTI`, `INVALIDATE_TLBS`, `HDP_FLUSH`.
  - Copy/DMA: `COPY_DATA`, `DMA_DATA`, `DMA_DATA_FILL_MULTI`.
  - Register state load/set/rmw: `LOAD_*_REG`, `LOAD_*_REG_INDEX`, `SET_*_REG`, `SET_*_REG_INDEX`, `SET_SH_REG_OFFSET`, `REG_RMW`, `CONTEXT_REG_RMW`, `CONTEXT_CONTROL`.
  - Dispatch/draw/event: `DISPATCH_*`, `DRAW_*`, `EVENT_WRITE`, `EVENT_WRITE_ZPASS`, `TIMESTAMP`, `STRMOUT_BUFFER_UPDATE`, `COND_WRITE`.
- Notable control enums:
  - Cache policy (`lru/stream/noa/bypass`) appears repeatedly.
  - Address mode/select enums (`src_sel`, `dst_sel`, `mem_space`, `write_space`, `index`, `data_format`) drive alternative word interpretation.
  - Synchronization/interrupt knobs in `RELEASE_MEM` and wait packets are richly parameterized.

### Dependencies
- Depends on shared PM4 packet semantics and opcode-to-structure mapping defined elsewhere in the same JSON and consumers.
- This chunk alone does not show consuming code, but it is clearly designed for tooling/runtime that parses or emits CP PM4 command streams.

### Integration Role
- Acts as a machine-readable contract between software command emitters/parsers and GFX11 hardware packet format.
- Provides both graphics (`gfx`) and compute (`mec`) command variants, enabling engine-specific packet emission with different legal fields/enums.

### Risks / Pitfalls
- Reserved-bit density is high; writing nonzero reserved fields can cause undefined behavior.
- Same bit labeled with two names in places (example in `DMA_DATA` word7 bit31: `dis_wc` and `disable_wr_confirm`) can confuse generators.
- Many packets overload the same word with multiple layouts (`a`/`b`/`c` variants); wrong branch selection can corrupt addresses/data.
- Alignment-sensitive address fields (`addr_lo` starting at bit2/bit3) require correct low-bit zeroing.
- `gfx` vs `mec` definitions are similar but not identical (enum sets/flags differ), so cross-engine reuse without gating is risky.

### Study Notes
- Best reading strategy: packet-by-packet, first decode word2 control bits, then select the correct downstream word variants.
- Compare `gfx` and `mec` versions of the same packet (`COPY_DATA`, `DMA_DATA`, `EVENT_WRITE`, `ATOMIC_*`) to identify engine-specific deltas.
- Pay special attention to synchronization packets (`RELEASE_MEM`, `WAIT_*`, `FENCE_WAIT_MULTI`) since they combine cache, interrupt, and ordering behavior in compact bitfields.
