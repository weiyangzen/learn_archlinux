## `sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h` (Chunk 1/2)

### Purpose
- Static data header for FFmpeg’s Canopus HQ/HQA decoder.
- Defines quantization matrices, AC VLC symbol/length tables, profile metadata, and per-profile permutation tables used at decode time.
- This chunk contains table-heavy core constants; it ends mid-`hq_perms` (Profile 7), so file coverage is partial.

### Important Symbols / Configuration
- `NUM_HQ_AC_ENTRIES=747`, `NUM_HQ_PROFILES=22`, `NUM_HQ_QUANTS=16`, `MAT_SIZE=64`.
- `QMAT00 ... QMAT4D`, `NUM_QMATS`: IDs for quant matrix variants.
- `qmats[NUM_QMATS][64]`: fixed-point quant matrices.
- `hq_quant_map[16][2][4]`: maps external quant index to 4 matrix IDs for two variants.
- `E(level, skip)`: packs `(level, run/skip)` into 16-bit-style symbol space.
- `HQ_AC_INVALID_RUN`, `INVALID_ENT`, `INV`: explicit invalid AC code handling.
- `hq_ac_sym[]` + `hq_ac_lens[]`: parallel VLC decode tables (symbols + code lengths), including one invalid entry.
- `HQProfile` struct: `{tab_offset, width, height, num_slices, tab_w, tab_h}`.
- `HQPROFILES(...)` macro list: canonical profile catalog; comment says case 0 defaults to case 11.
- `OFFSET`/enum-generated `PROFILE_*_OFFSET` and `PROFILE_*_LAST`: computed ranges into `hq_perms`.
- `hq_profile[]`: materialized profile metadata array.
- `hq_perms[]`: large packed per-profile permutation/table data; comments show per-profile element counts.

### Dependencies
- Direct includes: `<assert.h>`, `<stdint.h>`.
- Practical decoder dependency: consumed by HQ/HQA decoder logic (`hq_hqa.c`) and VLC initialization paths (uses `hq_ac_sym`/`hq_ac_lens`).

### Integration Role
- Acts as a single source of truth for:
- Quant selection (`hq_quant_map` -> `qmats`).
- AC entropy decode model (`hq_ac_sym`/`hq_ac_lens`).
- Profile geometry and slice/table layout (`hq_profile`, offsets, `hq_perms`).
- Decoder code can stay algorithmic while this header supplies codec-specific constants.

### Risks / Fragility
- Extremely high-risk manual edits: one off-by-one in any array silently corrupts decode behavior.
- Cross-table coupling is implicit (`sym` vs `lens`, profile offsets vs `hq_perms` payload size).
- `HQPROFILES` macro indirection can obscure ordering assumptions; order is explicitly marked important.
- Partial chunk means remaining `hq_perms` and trailing declarations/guards are not yet visible.

### Study Notes
- Verify invariants before touching data:
- `hq_ac_sym` length == `hq_ac_lens` length == `NUM_HQ_AC_ENTRIES`.
- Invalid symbol index aligns with `INV` code length entry.
- Profile comment sizes should match `tab_w * tab_h * 2`.
- `PROFILE_*_LAST` boundaries should not overlap and should span `hq_perms`.
- For comprehension, read together with decoder call sites that build runtime tables from these constants (`hq_hqa.c`, especially VLC setup and quant pointer mapping).
