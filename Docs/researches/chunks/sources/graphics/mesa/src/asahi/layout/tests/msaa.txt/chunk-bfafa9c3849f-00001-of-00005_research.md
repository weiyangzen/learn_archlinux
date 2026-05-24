## CHUNK: `sources/graphics/mesa/src/asahi/layout/tests/msaa.txt` (bytes 0-262144)

### Purpose
This chunk is a generated golden-data table for Asahi texture layout validation under MSAA.  
Each row is one expected layout case consumed by `Generated.MSAA` in [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp).

### Important symbols / configuration
Row schema (from `struct msaatest`):
`{ format, width, height, depth, levels, samples, is_compressed, meta_offset, size }`

In this chunk:
- `format`: only `PIPE_FORMAT_R16G16B16A16_UNORM`
- `levels`: only `1`
- `samples`: `2` or `4`
- `depth`: `1` or `2`
- `is_compressed`: `0` and `1`
- `width` uses boundary-heavy values (`...31,32,33...`, up to `513`)
- `height` uses boundary-heavy values (`...1023,1024,1025...`, up to `4097`)
- `size` observed range: `0x80` to `0x8180000`
- `meta_offset` is present and varied for compressed cases

### Dependencies
- Included directly into `msaatests[]` via `#include "msaa.txt"` in [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp).
- Interpreted by `ail_make_miptree()` (from `layout.h`) during the `Generated.MSAA` gtest.
- Compared against `layout.size_B`, and for compressed cases also `layout.metadata_offset_B`.

### Integration role
This table is the expected-output oracle for driver layout math. It stress-tests page/tile boundary behavior and MSAA size/metadata computations with many near-threshold dimensions.

### Risks
- Very large hand-maintained/generated text table: hard to review and easy to break with formatting mistakes.
- Any schema mismatch with `msaatest` would silently invalidate many checks.
- Partial/chunked processing can see truncated rows (this chunk ends mid-file), so tooling must parse full-file boundaries.
- Coverage in this chunk is narrow in format/levels (single format, level 1 only), so full file likely carries additional coverage not visible here.

### Study notes
- Decode rows using `msaatest` field order from [test-generated.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/layout/tests/test-generated.cpp) before reasoning about values.
- Focus first on how `size` and `meta_offset` change across `(width,height)` boundary triplets (`N-1, N, N+1`) and sample count (`2` vs `4`).
- Treat `is_compressed=1` rows as metadata-bearing cases; these are key for `metadata_offset_B` validation.
