## CHUNK: `sources/multimedia/ffmpeg/libavcodec/twinvq_data.h` (262144–524288)

### Purpose
This chunk is a pure static-data segment of TwinVQ decoder codebooks inside `tab` (the large `static const struct twinvq_data`). It contains no logic; it supplies quantization/codebook vectors used by runtime decode paths in `twinvqdec.c` for specific mode tuples (notably 22k and 44k families, plus shared FCB tables).

### Important symbols/configuration in this chunk
The chunk covers these initialized arrays (partial-to-full depending on offsets shown):

- `cb2220s0`, `cb2220s1`, `cb2220m0`, `cb2220m1`, `cb2220l0`, `cb2220l1`
- `cb2224s0`, `cb2224s1`, `cb2224m0`, `cb2224m1`, `cb2224l0`, `cb2224l1`
- `cb2232s0`, `cb2232s1`, `cb2232m0`, `cb2232m1`, `cb2232l0`, `cb2232l1`
- `cb4440s0`, `cb4440s1`, `cb4440m0`, `cb4440m1`, `cb4440l0`, `cb4440l1`
- `cb4448s0`, `cb4448s1`, `cb4448m0`, `cb4448m1`, `cb4448l0`, `cb4448l1`
- `fcb08l`, `fcb11l`, `fcb16l`, `fcb22l_1` (and corresponding `m/s` variants begin/continue in this region)

All are `int16_t` tables; values are signed fixed-point-like coefficients used by bark-envelope and spectrum reconstruction.  
In `twinvqdec.c`, these are selected via `TwinVQModeTab` entries for:

- `mode_22_20` → `fcb22*_1 + cb2220*`
- `mode_22_24` → `fcb22*_1 + cb2224*`
- `mode_22_32` → `fcb22*_2 + cb2232*` (this chunk includes the `cb2232*` part)
- `mode_44_40` → `fcb44* + cb4440*`
- `mode_44_48` → `fcb44* + cb4448*`

### Dependencies
- Type dependency: `<stdint.h>` (`int16_t`).
- Structural dependency: field order/sizes from `struct twinvq_data` in same header.
- Consumer dependency: `twinvqdec.c` mode tables reference these arrays by pointer (`tab.cb...`, `tab.fcb...`).
- Algorithm dependency: decode bit-widths and `cb_len_read` in mode tables must match exact table geometry/content.

### Integration role
This chunk is the data backbone for TwinVQ vector quantization at multiple bitrate/sample-rate modes. Decoder bitstream parsing yields indices; those indices dereference these tables to reconstruct bark envelopes/spectral components. Correct decode quality and bitstream compatibility rely on exact byte-for-byte values.

### Risks
- High regression risk if edited manually: one changed coefficient can subtly degrade decode quality without immediate crashes.
- Size/layout coupling risk: changing field sizes/order in `twinvq_data` would misalign all following designated initializers.
- Portability/perf risk is low (const static data), but binary size/cache footprint is significant.
- Fuzz/safety note: file comment indicates struct-based packing is intended to reduce malformed-bitstream segfault exposure via bounded array access patterns.

### Study notes
- Read this as generated/reference codec data, not maintainable hand-tuned logic.
- To understand effect, inspect `TwinVQModeTab` mapping in `twinvqdec.c` first, then trace where `cb0/cb1/bark_cb` pointers are dereferenced during frame reconstruction.
- Verification for any modification should be perceptual/bit-exact decode comparison, not unit tests alone.
