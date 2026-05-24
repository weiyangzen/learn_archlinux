# Research: sources/security/openssl/crypto/cast/asm/cast-586.pl

Source group: `group-026838-1ef789f172ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/crypto/cast/asm/cast-586.pl`

**Purpose**
- PerlAsm generator for 32-bit x86 CAST-128 block cipher routines in OpenSSL.
- Emits assembly for `CAST_encrypt`, `CAST_decrypt`, and wires CBC mode via `cbc.pl` (`CAST_cbc_encrypt`).

**Important symbols / configuration**
- `$ppro=1`: enables an alternate instruction sequence tuned for Pentium Pro/II/III (commented as faster there, slightly slower on Pentium).
- Register assignments:  
  - data halves: `$L=edi`, `$R=esi`  
  - key ptr: `$K=ebp`  
  - temps: `ecx/ebx/eax/edx`
- S-box labels: `CAST_S_table0..3` declared as externals.
- Round op patterns: `@F1/@F2/@F3` map to `add/xor/sub` permutations used by CAST round function.
- Short-key handling:
  - Reads flag at key offset `128` (`DWP(128,$K,...)`).
  - Encryption runs 12 rounds then conditionally 4 extra rounds; decryption conditionally skips corresponding top rounds.
  - Matches CAST-128 behavior (12 rounds for shorter keys, 16 for longer keys).

**Dependencies**
- `x86asm.pl`: assembler macro framework (`asm_init`, `function_begin_B`, instruction emitters, labels, etc.).
- `cbc.pl`: emits CBC wrapper function.
- External CAST S-box tables provided by other crypto objects.

**Integration role**
- Part of OpenSSL’s CAST implementation path for legacy 32-bit x86 builds.
- Produces low-level routines consumed by higher-level CAST EVP/crypto plumbing.
- Ensures both single-block and CBC-mode entry points are available in optimized assembly form.

**Risks / maintenance concerns**
- Highly architecture-specific and legacy (32-bit x86/Pentium-era tuning); easy to regress when refactoring.
- Perl-generated assembly is harder to audit than direct C for many contributors.
- Table-based S-box lookups are data-dependent memory accesses; historically relevant for side-channel considerations.
- Key-structure offset coupling (`+128` short-key flag) depends on stable CAST key layout assumptions.

**Study notes**
- `CAST_encrypt` subroutine emits both encrypt and decrypt by parameterizing round order.
- Core round logic is in `E_CAST`: load masking/rotation subkeys, combine with R half, split bytes A/B/C/D, perform 4 S-box fetches and arithmetic/xor mix, then `L ^= f(R, Km, Kr)`.
- Final store swaps halves (`out[0]=R`, `out[1]=L`) consistent with Feistel completion convention in this implementation.

