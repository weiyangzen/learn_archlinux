## CHUNK Notes — `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx11.json` (chunk `...00003-of-00003`)

### Purpose
This chunk defines the **late portion of GFX11 PM4 packet metadata**: packet layouts (word-by-word bitfields), enum value maps, and auxiliary structure formats for `EXECUTE_INDIRECT_V2`. It is declarative schema data used to encode/decode/validate command stream packets.

### Important symbols/configuration
- Packet definitions include control/sync/memory/register operations:
  - `INDIRECT_BUFFER`, `INVALIDATE_TLBS`, `LOAD_SH_REG_INDEX`
  - `RELEASE_MEM`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `WRITE_DATA`
  - `SET_CONFIG_REG`, `SET_SH_REG`, `SET_SH_REG_INDEX`, `SET_UCONFIG_REG`
  - `TIMESTAMP`, `PERFMON_CONTROL`, `PERF_COUNTER_WINDOW`, `PRIME_UTCL2`, `NOP`, etc.
- Common enum knobs repeatedly used:
  - `cache_policy`: `lru/stream/noa/bypass`
  - wait/compare behavior: `function`, `operation`, `mem_space`
  - destination/interrupt/data routing: `dst_sel`, `int_sel`, `data_sel`, `mes_action_id`
- Bitfield detail is explicit per dword (`word -> a/b/c...` variants), including alignment constraints like low-bit reservation in addresses (`..._addr_lo` with reserved low bits).
- `execute_indirect_v2_structures.pfp` defines packed layouts for:
  - memcpy init/update tuples
  - SRD build offsets
  - user-data formats (graphics vs compute)
  - draw/dispatch/dispatch_mesh indirect argument mapping (`*_loc`, `offset`, `*_initiator`)

### Dependencies
- Depends on shared PM4 conventions:
  - `PM4_TYPE_3_HEADER` (referenced as header for each packet).
  - Existing parser/generator logic that understands this JSON schema shape (`enum`, `word`, bit ranges, alternative layout variants `a/b/c/...`).
- Implicitly tied to GFX11 packet semantics in surrounding Mesa AMD command submission code.

### Integration role
- Acts as a **single source of truth** for packet field encoding and decode tooling on GFX11.
- `EXECUTE_INDIRECT_V2` sub-structures bridge high-level indirect execution features to low-level packed memory layout used by PFP/firmware-facing paths.

### Risks
- High sensitivity to bit positions and enum values; a one-bit mismatch can cause GPU hangs, invalid memory writes, or silent synchronization bugs.
- Multiple layout variants (`a/b/c/d`) and many reserved fields increase risk of using wrong form for a given mode.
- Ambiguous or sparsely documented fields (`reserved*`, MES-related knobs, offload flags) may be misused without cross-checking hardware docs.

### Study notes
- Trace a few critical packets end-to-end (`RELEASE_MEM`, `WAIT_REG_MEM64`, `WRITE_DATA`) in code that emits PM4 to confirm how each variant is selected.
- Build a quick field map of synchronization primitives:
  - producer signal (`RELEASE_MEM`)
  - consumer wait (`WAIT_REG_MEM*`)
  - cache/TLB maintenance (`INVALIDATE_TLBS`, `PRIME_UTCL2`)
- For indirect execution, verify how `*_loc` byte fields map to argument buffer offsets in draw/dispatch command generation.
