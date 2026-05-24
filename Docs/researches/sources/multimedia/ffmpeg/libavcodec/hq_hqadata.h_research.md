# Research: sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h/chunk-de57ee6c6195-00001-of-00002_research.md` |
| 2 | 262144-522422 | `Docs/researches/chunks/sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h/chunk-de57ee6c6195-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-de57ee6c6195-00001-of-00002`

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

### Chunk 2: `chunk-de57ee6c6195-00002-of-00002`

### `sources/multimedia/ffmpeg/libavcodec/hq_hqadata.h` (chunk `...00002-of-00002`)

**Purpose**
- This chunk is the tail of a large static lookup table (`hq_perms`) used by FFmpeg’s HQ/HQA codec path.
- It contains precomputed, profile-specific permutation data rather than executable logic.

**Important symbols / configuration seen**
- Designated offsets into the same array:
  - `[PROFILE_8_OFFSET]` … `[PROFILE_21_OFFSET]`
- Per-profile size comments, e.g.:
  - `/* Profile 9 - 2400 elements */`
  - `/* Profile 10 - 600 elements */`
  - ...
- Consistency guard:
  - `static_assert(sizeof(hq_perms) == NUM_HQ_PERMS, "Inconsistent offsets");`
- File terminates with include-guard close.

**Dependencies**
- Relies on macros/constants defined earlier in this header (or included context), especially:
  - `PROFILE_*_OFFSET`
  - `NUM_HQ_PERMS`
- Likely consumed by HQ/HQA decode/transform routines elsewhere in `libavcodec` that index this table by profile.

**Integration role**
- Acts as immutable data backing for profile-dependent permutation/mapping behavior.
- The table is structured so code can jump directly to a profile’s block via offset constants.

**Risks / maintenance concerns**
- High risk of silent semantic breakage if any numeric sequence is edited incorrectly.
- `static_assert` only checks total byte size, not correctness of each profile’s boundaries/content.
- Large embedded table increases review difficulty and makes diffs noisy.

**Study notes**
- Treat this file as generated/reference data unless there is strong evidence it should be hand-edited.
- To fully understand usage, trace references to `hq_perms` and `PROFILE_*_OFFSET` in the HQ/HQA codec implementation files.
- If changes are required, add tooling/tests that validate per-profile span lengths and offset monotonicity, not just total size.
