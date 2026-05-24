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
