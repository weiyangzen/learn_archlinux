# Research: sources/multimedia/v4l-utils/utils/edid-decode/parse-vtb-ext-block.cpp

Source group: `group-026304-9ebbadf2a0df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-scdc.cpp`

**Purpose**
Parses and prints HDMI SCDC register contents (status/config/test/error/manufacturer areas), including a compact 2-byte “update flags” form and the full register map view.

**Important symbols/configuration**
- `print_scdc_update(const unsigned char *scdc_update)`: decodes bitflags for update events.
- `edid_state::parse_scdc(const unsigned char *scdc, unsigned size)`:
  - Special case: `size == 2` => only update flags.
  - Decodes many fixed offsets (`0x01`, `0x03`, `0x10`, `0x20`, `0x30`, `0x40`, `0x50...0x5a`, `0xc0`, `0xd0...0xdd`).
  - `frl_rates[]` maps FRL rate nibble values to human-readable lane/rate modes.
  - `uses_4lanes` inferred from FRL rate nibble (`>= 3`) to decide CED checksum lane inclusion.
- CED checksum logic: sums CED bytes, does two’s-complement byte checksum check against `scdc[0x56]`.

**Dependencies**
- `edid-decode.h` for `edid_state`, `ARRAY_SIZE`, likely `memcpy` declarations/context.
- C stdio output via `printf`.
- Assumes caller provides valid SCDC buffer length for all indexed offsets in full parse mode.

**Integration role**
Acts as protocol-level diagnostics output for HDMI link training/status inside `edid-decode`, helping identify scrambling/FRL/LTP/CED/RS and vendor-specific state.

**Risks**
- No explicit bounds validation for full parse path; indexes up to `0xdd` are unconditional.
- Potentially trusts register semantics/versioning without guarding for partial dumps.
- Output-only parser: detects issues (e.g., checksum mismatch) but does not enforce recovery.

**Study notes**
- Register ranges naturally group by function: capabilities, TMDS config, FRL sink/source config, status/LTP requests, CED+RS counters, test read request, manufacturer area.
- Good reference for HDMI 2.x troubleshooting: especially FRL rate decode + CED checksum + RS correction counter visibility.

---

## FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-vtb-ext-block.cpp`

**Purpose**
Parses a VTB-EXT EDID extension block: version, then variable counts of DTD/CVT/Standard Timing entries, and validates trailing padding bytes.

**Important symbols/configuration**
- `edid_state::parse_vtb_ext_block(const unsigned char *x)`:
  - `x[1]` = version (expects `1`; otherwise `fail`).
  - `x[2]`, `x[3]`, `x[4]` = counts for DTD, CVT, ST.
  - `y = x + 0x7f` used as boundary marker near extension-block checksum byte.
  - Iterative parsing:
    - DTD entries: 18 bytes each via `detailed_timings`.
    - CVT entries: 3 bytes each via `detailed_cvt_descriptor`.
    - ST entries: 2 bytes each via `print_standard_timing(..., true)`.
  - Tracks `unused_bytes = y - x`; non-zero padding checked by `memchk`, errors reported via `fail`.

**Dependencies**
- `edid-decode.h` for parser methods, `fail`, `memchk`, shared state members (`unused_bytes`, `data_block`).
- Other internal decoders: `detailed_timings`, `detailed_cvt_descriptor`, `print_standard_timing`.

**Integration role**
Provides one EDID extension parser in the broader decode pipeline; transforms raw VTB-EXT bytes into structured timing descriptions and validates block integrity/padding discipline.

**Risks**
- Relies on caller to provide a valid 128-byte extension buffer.
- Error path reports and returns on truncation; downstream behavior depends on global `fail` handling policy.
- Boundary logic is pointer-based and compact; correctness depends on block layout assumptions (checksum byte excluded from payload).

**Study notes**
- The inline comment documents a known VTB-EXT example inconsistency (refresh encoding), useful when comparing against legacy/sample EDIDs.
- Good example of defensive length checks per entry type before each decode call.

