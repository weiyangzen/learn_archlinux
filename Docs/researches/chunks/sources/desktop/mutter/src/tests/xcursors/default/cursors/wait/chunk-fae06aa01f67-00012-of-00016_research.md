### `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait` (chunk `00012/00016`, bytes `2883584-3145728`)

- **Purpose (inferred):** Binary asset data for the `wait` cursor in Mutter’s test cursor theme (`xcursors/default`), not source code.
- **What this chunk contains:** Mostly non-text binary with highly repetitive numeric/raster-like patterns and repeated blocks; consistent with encoded cursor image frames and/or multiple size variants.
- **Important symbols/configuration:** No readable identifiers, constants, or textual config keys are present in this chunk. Any metadata is binary-encoded.
- **Dependencies:** Likely consumed through Xcursor loading paths (theme/cursor parsing) used by Mutter test infrastructure; exact parser calls are not visible in this chunk.
- **Integration role:** Test fixture input for cursor rendering/lookup behavior; this file is part of expected runtime data rather than executable logic.
- **Risks:**  
  - Binary corruption is hard to review in diffs.  
  - Format/endian mismatches can silently break cursor loading.  
  - Accidental recompression/re-encoding may change behavior without obvious textual diffs.
- **Study notes:**  
  - Treat as opaque fixture unless regenerating from a known-good toolchain.  
  - For deeper analysis, inspect with binary/Xcursor tooling (`xxd`, `file`, Xcursor-specific dump/conversion tools) to extract frame count, sizes, hotspots, and timing metadata.
