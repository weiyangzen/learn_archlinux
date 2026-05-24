# Research: sources/gaming/wine/libs/mpg123/src/libmpg123/tabinit.c

Source group: `group-020175-fd4ec56afca9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/mpg123/src/libmpg123/tabinit.c`

**Purpose**
- Initializes core lookup tables used by mpg123 decode/output paths:
  - Synthesis/decode window tables (`decwin`, `decwin_mmx`, `decwins`) from `intwinbase`.
  - Optional 16-bit-to-8-bit conversion table (`conv16to8`) for multiple 8-bit encodings.
  - Exposes cosine table pointer set `INT123_pnts` (normally precomputed, optionally runtime-generated).

**Important symbols and configuration**
- `INT123_pnts[] = { cos64, cos32, cos16, cos8, cos4 }`
  - Built from `costabs.h`; mutability depends on `RUNTIME_TABLES`.
- `intwinbase[]`
  - Static synthesis window base coefficients used to build decode windows.
- `INT123_make_decode_tables(mpg123_handle *fr)`
  - Main decode-window initializer; scale derives from `fr->lastscale` or `fr->p.outscale` with `-0.5` factor.
  - Has fixed-point path (`REAL_IS_FIXED`) using `sat_mul32()` to reduce overflow risk.
  - Applies CPU-specific post-layout for vectorized decoders (`OPT_X86_64`, `OPT_SSE*`, `OPT_ALTIVEC`, `OPT_ARM`, `OPT_NEON*`, `OPT_AVX`).
- `INT123_make_decode_tables_mmx(mpg123_handle *fr)` under `OPT_MMXORSSE`
  - Either external asm path (`INT123_make_decode_tables_mmx_asm`) or C fallback (x86_64/neon/avx guards).
  - C fallback uses `rounded()` (C89-compatible C99 `round()` behavior) and saturates to int16 range.
- `INT123_make_conv16to8_table(mpg123_handle *fr)` (excluded by `NO_8BIT`)
  - Allocates 8192-byte buffer and centers pointer (`+4096`) for signed indexing `[-4096,4095]`.
  - Supports `MPG123_ENC_ULAW_8`, `MPG123_ENC_SIGNED_8`, `MPG123_ENC_UNSIGNED_8`, `MPG123_ENC_ALAW_8`.

**Dependencies**
- Internal headers: `mpg123lib_intern.h`, `../common/debug.h`.
- Cosine tables: `costabs.h`, optionally `init_costabs.h`.
- Math functions: `floor`, `ceil`, `log`.
- Heavy coupling to `mpg123_handle` fields (`lastscale`, `p.outscale`, `cpu_opts.type`, `decwin*`, `decwins`, `af.dec_enc`, error fields).

**Integration role**
- This file is a startup/prep stage for decoder state: it materializes architecture- and format-specific tables once per handle/configuration change.
- Correct table generation directly affects PCM output correctness, clipping behavior, and SIMD decoder compatibility.

**Risks / edge cases**
- Fixed-point amplification can exceed safe range; code warns about possible distortion but does not hard-clamp scale by default.
- MMX/int16 conversion paths perform manual clipping; behavior differences vs float paths may affect bit-exactness.
- `uLaw` transform uses legacy heuristic/commented uncertainty; quality/compatibility assumptions are historical.
- A-law mapping relies on handcrafted table logic and XOR step (`^ 0x55`); correctness is critical for telephony formats.
- Signed-index table design (`conv16to8[i]` for negative `i`) depends on centered allocation; any pointer misuse would be unsafe.

**Study notes**
- Trace call sites for `INT123_make_decode_tables*` to see when tables are rebuilt (init vs rescale events).
- Compare CPU-type branches with actual decoder backends to verify expected `decwin` layout contract per SIMD implementation.
- For format validation, cross-check `ULAW/ALAW` output against G.711 reference vectors.

