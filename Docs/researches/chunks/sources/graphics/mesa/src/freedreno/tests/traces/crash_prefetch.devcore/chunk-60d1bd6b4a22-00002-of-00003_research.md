## `sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore` (chunk `262144-524288`)

- **Purpose (from this chunk):** This is a structured GPU crash/replay snapshot payload, not source code. The chunk is dominated by serialized register/memory state for a Freedreno/Adreno A6xx trace used by tests (`crash_prefetch`).
- **Important symbols/configuration:**  
  `regs-name` blocks like `CP_ROQ` (`dwords: 1024`) and `CP_MEMPOOL` (`dwords: 8288`), plus many `shader-blocks` entries (`A6XX_TP*_TMO_DATA`, `A6XX_TP*_SMO_DATA`, `A6XX_SP_INST_DATA`, `A6XX_SP_LB_*`, `A6XX_SP_CB_*`, `A6XX_HLSQ_*`, tags).  
  Each block has `bank` (0/1/2), `size`, and `data: !!ascii85`.
- **Data characteristics:** Large ASCII85 blobs with repeated patterns (`zz...`, `hQ=N\`, repeated tag payloads) indicate packed/encoded binary dumps and likely repeated/zero-like regions.
- **Dependencies:** Requires the Freedreno trace/crash parser and replay path in Mesa tests; content is tightly coupled to A6xx register/memory layout and expected decode rules for ASCII85 payloads.
- **Integration role:** Feeds regression/crash reproduction for `prefetch` behavior by restoring low-level CP/SP/HLSQ/TP state in replay tooling.
- **Risks:**  
  High fragility to manual edits; a single byte/size mismatch can break decode/replay.  
  Architecture-specific semantics are opaque here, so review-by-diff is weak.  
  Duplication across banks and large blobs make corruption hard to detect without validation.
- **Study notes:**  
  Treat this as binary fixture data.  
  Validate by parser/replay, not visual inspection.  
  If changes are needed, focus on block metadata consistency (`dwords`, `size`, bank count) and replay outcome rather than payload readability.
