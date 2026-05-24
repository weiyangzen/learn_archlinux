# Research: sources/security/openssl/crypto/bn/asm/x86_64-mont.pl

Source group: `group-026833-07b09984a89a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/bn/asm/x86_64-mont.pl`

- **Purpose:** Perl/perlasm generator for x86_64 Montgomery arithmetic assembly, producing baseline and optimized paths for big-number modular multiply/square used by OpenSSL BN.
- **Important symbols/configuration:** Exports `bn_mul_mont`, `bn_mul4x_mont`, `bn_sqr8x_mont`, and (when enabled) `bn_mulx4x_mont`. Runtime dispatch depends on `num`, `ap==bp` (square fast path), and CPU capability bits from `OPENSSL_ia32cap_P`. Build-time feature gating uses assembler/compiler version probes to set `$addx` (MULX/ADOX/ADCX path).
- **Dependencies:** `x86_64-xlate.pl` translator; toolchain binaries via `$ENV{CC}`, `nasm`, `ml64`; external symbols `OPENSSL_ia32cap_P`, `bn_sqr8x_internal` and optionally `bn_sqrx8x_internal` (from mont5 module); Win64 uses `RtlVirtualUnwind`.
- **Integration role:** Core non-constant-time/general Montgomery backend for x86_64 BN operations, with specialized loop-unrolled paths for lengths divisible by 4/8 and optimized squaring handoff; includes conditional subtraction/copy post-reduction and temporary buffer cleansing.
- **Risks:** Very high complexity in carry/borrow choreography and manual stack/page-walk logic; platform-specific unwind metadata/handlers can break exception unwinding if labels drift; feature-detection heuristics may mis-detect atypical toolchains; maintenance regression risk is high due to duplicated near-assembly patterns.
- **Study notes:** Track algorithm phases as `mul/sqr accumulate -> Montgomery reduction -> conditional subtract/copy`; map label families (`.L1st/.Linner/.Louter/.Lsub/.Lcopy`) to those phases; verify fast-path equivalence (`mul4x`, `mulx4x`, `sqr8x`) against `bn_mul_mont` reference behavior for edge `num` values and Win64 unwind correctness.

### FILE: `sources/security/openssl/crypto/bn/asm/x86_64-mont5.pl`

- **Purpose:** Companion perlasm generator focused on constant-time exponentiation support (window-5 scatter/gather tables) plus Montgomery multiply/square/power routines tuned for cache-neutral access patterns.
- **Important symbols/configuration:** Exports `bn_mul_mont_gather5`, `bn_mul4x_mont_gather5`, `bn_mulx4x_mont_gather5` (if `$addx`), `bn_power5`, `bn_powerx5`, `bn_get_bits5`, `bn_scatter5`, `bn_gather5`, and internal helpers `bn_sqr8x_internal` / `bn_sqrx8x_internal` with post-processing helpers. Uses 5-bit window table stride (`2^5 * 8`) and SIMD mask generation from index argument.
- **Dependencies:** Same translator/toolchain probing model as `x86_64-mont.pl`; runtime CPU feature bits (`OPENSSL_ia32cap_P`); comments explicitly tie table format to `BN_mod_exp_mont_consttime` / `bn_exp.c`; Win64 SEH uses `RtlVirtualUnwind`.
- **Integration role:** Constant-time modular exponentiation engine path: gathers selected precomputed base powers without secret-dependent memory branches, performs repeated squaring (`power5/powerx5`), then Montgomery multiply; also provides scatter/gather utilities so table layout/tuning can be changed without bn_exp source edits.
- **Risks:** Constant-time safety is subtle and depends on table layout, mask logic, and correct caller use of `idx`; dual codepaths (legacy vs ADX/BMI) increase drift risk; heavy inline assembly with manual stack alias-avoidance and page walking is fragile; SEH metadata must stay synchronized with label structure.
- **Study notes:** First understand table interleaving contract (`b[i]` at `idx + i*2^5` lanes), then follow one complete pipeline: `bn_get_bits5 -> bn_gather5 -> bn_power5/bn_powerx5 -> mul*_gather5`. Pay special attention to comments about interleaved modulus form for multiples-of-8 inputs and to post-condition routines (`__bn_post4x_internal` / `__bn_postx4x_internal`) that finalize reduced outputs.

