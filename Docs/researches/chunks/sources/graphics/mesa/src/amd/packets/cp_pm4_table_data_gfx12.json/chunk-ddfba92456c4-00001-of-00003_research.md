## CHUNK Research Notes: `sources/graphics/mesa/src/amd/packets/cp_pm4_table_data_gfx12.json` (chunk `00001/00003`)

- **Purpose**
  - Declarative PM4 packet schema for AMD GFX12 command processor programming.
  - Encodes packet layouts (bitfields per dword) plus enum value maps for legal field values.
  - Appears to be table data used by tooling/codegen/validation rather than executable logic.

- **Important symbols/configuration in this chunk**
  - Top-level keys: `legal_notices`, `pm4_types`, `pm4_packets`.
  - `pm4_types` defines generic header formats by engine: `pfp`, `meg`, `mec`.
  - Packet body schema pattern: `word` -> `"1"`, `"2"`, ... with variant views (`a`, `b`, `c`, `d`) for alternative interpretations of same dword.
  - Frequent control packets covered here include: `ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_REG_MEM`, `WAIT_REG_MEM64`, `COPY_DATA`, `DMA_DATA`, `WRITE_DATA`, `EVENT_WRITE`, `INDIRECT_BUFFER`, `EXECUTE_INDIRECT`, `EXECUTE_INDIRECT_V2`, many draw/dispatch variants, and register load/set families.
  - Many enums model cache policy/temporal hints (`rt/nt/ht/lu`), engine routing (`micro_engine` vs `prefetch_parser`), synchronization/interrupt behavior, and indirect execution modes.

- **Dependencies and coupling**
  - Strongly coupled to GFX12 PM4 hardware spec and engine-specific packet semantics.
  - Coupled to consumers that interpret this JSON schema (likely Mesa AMD packet encode/decode helpers or generators).
  - Address field encodings rely on alignment conventions (`addr_lo` often starts at bit 2/3/4), so callers must pre-align addresses.

- **Integration role**
  - Serves as a central source-of-truth for packet structure metadata in the AMD backend.
  - Enables consistent packing/unpacking, validation, and possibly documentation emission across many packet types without hardcoding bitfields everywhere.
  - Bridges higher-level draw/dispatch/sync logic to low-level PM4 command streams.

- **Risks / sharp edges observed in this partial chunk**
  - High reserved-bit density: accidental nonzero writes can trigger undefined behavior on hardware.
  - Enum aliasing/overlap exists in places (e.g., multiple names mapping to same value), which can cause semantic ambiguity in tooling.
  - Inconsistent naming patterns (`num_dword` vs `num_dwords`, mixed `reserved` numbering) can cause parser assumptions to break if they expect strict naming.
  - Some fields share identical bit locations with different labels in alternate interpretations (expected but risky if consumer ignores variant context).
  - Chunk ends mid-`WRITE_DATA`; packet coverage is incomplete in this view, so conclusions are partial.

- **Study notes**
  - Treat `word[1]` as the PM4 type-3 header anchor almost everywhere; operation-specific payload starts at `word[2]`.
  - For each packet, decode path should be: select opcode -> select engine variant -> select dword variant (`a/b/c/...`) by mode bits (`src_sel`, `dst_sel`, etc.).
  - Sync/memory ordering behavior is spread across `ACQUIRE_MEM`, `RELEASE_MEM`, `WAIT_*`, `DMA_DATA`, and `COPY_DATA`; these should be studied together for barrier correctness.
  - Indirect execution packets (`INDIRECT_BUFFER`, `EXECUTE_INDIRECT*`, draw/dispatch indirect variants) are key for command processor-driven work amplification and deserve focused tracing in later chunks.
