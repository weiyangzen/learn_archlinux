# Research: sources/security/openssl/crypto/rc4/asm/rc4-c64xplus.pl

Source group: `group-026909-a0781397b559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/rc4/asm/rc4-586.pl`

- **Purpose**: Perl/perlasm generator for IA-32 RC4 assembly, including `RC4`, `RC4_set_key`, and `RC4_options`, with multiple CPU-tuned paths (IALU, MMX/SSE-assisted, and compressed-byte schedule path).
- **Important symbols/config**:
  - `RC4_loop` and `$RC4_loop_mmx` generate hot-loop bodies.
  - Runtime CPU feature checks via `OPENSSL_ia32cap_P` (notably bit 20 and bit 26/SSE2).
  - Compressed schedule detection in `RC4` via `cmp DWP(256,$dat),-1`.
  - `RC4_set_key` writes compressed marker `DWP(256,$out) = -1` for P4-oriented char schedule.
  - `$x86only` flag changes emitted path selection.
- **Dependencies**:
  - `x86asm.pl` from perlasm toolchain.
  - OpenSSL global capability vector `OPENSSL_ia32cap_P`.
  - RC4 key layout assumptions: `x`, `y`, then 256-entry state.
- **Integration role**: Architecture-specific backend used by OpenSSL RC4 implementation on 32-bit x86; key setup and stream generation are coordinated through shared key structure and capability probing.
- **Risks**:
  - Very microarchitecture-sensitive scheduling; small edits can regress specific CPUs heavily.
  - Dual schedule formats (`int` vs compressed `char`) increase correctness risk across set/encrypt boundaries.
  - RC4 itself is legacy/insecure for modern cryptographic use.
- **Study notes**:
  - Trace the state invariants for `x/y` around loop unrolling (`inc`/final `dec` compensation).
  - Verify compressed schedule handshake between `RC4_set_key` and `RC4`.
  - Useful as a case study in pre-AVX era CPU-specific assembly dispatch.

---

## `sources/security/openssl/crypto/rc4/asm/rc4-c64xplus.pl`

- **Purpose**: Emits TI C64x+ assembly for RC4 (`_RC4`, `_RC4_set_key`, `_RC4_options`) optimized for software-pipelined loops and L1D bank-conflict avoidance.
- **Important symbols/config**:
  - Register mapping constants (`$KEY/$LEN/$INP/$OUT`, `$XX/$YY/$TX/$TY` etc.).
  - `SPLOOP`/`SPLOOPD` kernels for RC4 stream and KSA loops.
  - EABI handling (`__TI_EABI__`) and symbol aliasing (`RC4` vs `_RC4`).
  - Endianness-dependent constants in `RC4_set_key` initialization.
- **Dependencies**:
  - TI assembler semantics (`.asmfunc`, `SPLOOP`, predicate syntax).
  - ABI/toolchain version checks (`.ASSEMBLER_VERSION`, EABI mode).
- **Integration role**: Target-specific RC4 engine for DSP-oriented builds/platforms using TI C64x+ toolchains.
- **Risks**:
  - Heavily tied to TI ISA and assembler behavior; portability is minimal.
  - Software pipeline scheduling is brittle; instruction reordering can break throughput assumptions.
  - RC4 legacy-security concerns remain.
- **Study notes**:
  - Focus on one-memory-access-per-cycle design rationale in the loop.
  - Compare `_RC4_set_key` second loop against canonical RC4 KSA to confirm index wrap logic.

---

## `sources/security/openssl/crypto/rc4/asm/rc4-md5-x86_64.pl`

- **Purpose**: Generates x86_64 assembly for stitched RC4+MD5 (`rc4_md5_enc`) and can optionally emit standalone RC4 or MD5 block routines via script toggles.
- **Important symbols/config**:
  - Mode toggles: `($rc4,$md5)` plus `$D` (benchmark/debug stitched-with-discard mode).
  - MD5 constants in `@K`; round emitters `R0..R3` interleave RC4 steps with MD5 rounds.
  - `MOD` controls RC4 unroll/chunk behavior (set to 32 here).
  - Windows-specific SEH emission when NASM/Mingw-like flavor is selected.
- **Dependencies**:
  - `x86_64-xlate.pl` perlasm translator.
  - x86_64 SIMD/SSE instructions (`movdqu`, `pinsrw`, `pxor`, `psllq`).
  - MD5 context layout compatibility (`0..3` state words).
- **Integration role**: Performance-oriented combined primitive for workloads needing RC4 encryption and MD5 hashing over aligned block streams.
- **Risks**:
  - High complexity from dual-algorithm interleaving; harder to audit/maintain.
  - Build-time mode switches can change emitted ABI/symbol set.
  - Legacy crypto combination (RC4 + MD5) is obsolete for secure new designs.
- **Study notes**:
  - Read with generated assembly output side-by-side; Perl templating and post-substitution (`#md5#/#rc4#`) is dense.
  - Validate register-liveness across round boundaries before modifying scheduling.

---

## `sources/security/openssl/crypto/rc4/asm/rc4-parisc.pl`

- **Purpose**: Perl generator for PA-RISC RC4 assembly with 4x unrolled core loop plus folded-byte tail, supporting PA1.0 (32-bit) and PA2.0W (64-bit) flavors.
- **Important symbols/config**:
  - Flavor-dependent ABI/stack macros (`$SIZE_T`, `$PUSH/$POP`, frame layout).
  - Runtime/config-time schedule width choice via `opensslconf.h` `RC4_INT` parse (`$SZ` -> `char` vs `int` table accesses).
  - Code builders `unrolledloopbody` and `foldedloop`.
  - GNU assembler compatibility rewrites at output stage.
- **Dependencies**:
  - PA-RISC assembler syntax and calling conventions.
  - Optional dependency on `../../opensslconf.h` for `RC4_INT` setting.
  - Environment CC probe to detect GNU assembler dialect adjustments.
- **Integration role**: Backend emitter for PA-RISC OpenSSL builds, adapting emitted instructions to toolchain and word-size variant.
- **Risks**:
  - Multiple dialect/transformation layers can hide subtle assembly mismatches.
  - Conditional `RC4_INT/RC4_CHAR` behavior tied to config parsing; misconfig can impact performance/correctness expectations.
  - RC4 cryptographic obsolescence.
- **Study notes**:
  - Track how `$MKX/$LDX/$ST` abstract over char/int schedule formats.
  - Inspect final post-processed output for GNU as to ensure branch/instruction rewrites are valid.

---

## `sources/security/openssl/crypto/rc4/asm/rc4-s390x.pl`

- **Purpose**: Emits s390x (and s390 31-bit flavor) assembly for `RC4`, `RC4_set_key`, and `RC4_options`, with an 8-byte unrolled fast loop and byte tail.
- **Important symbols/config**:
  - Flavor switch (`3[12]`) sets `$SIZE_T` and instruction suffix `$g` (`stm` vs `stmg`, etc.).
  - `RC4` uses `.Loop8` unroll with register rotation arrays `@XX/@TX`.
  - `RC4_set_key` implements KSA with explicit key/data index wrap logic.
  - Options string reports `"rc4(8x,char)"`.
- **Dependencies**:
  - z/Architecture instruction set (`llgc`, `stc`, `brctg`, `larl`).
  - ABI differences between 31-bit and 64-bit builds.
- **Integration role**: Platform-specific RC4 primitive for IBM Z targets, including legacy 31-bit compatibility path.
- **Risks**:
  - 31-bit/64-bit mixed handling increases maintenance/test surface.
  - Tight AGI-sensitive scheduling can regress with “cleanup” edits.
  - RC4 is legacy crypto.
- **Study notes**:
  - Confirm state save/restore (`key[0]=x`, `key[1]=y`) around `inc`/`ahi -1`.
  - Compare KSA loop against standard RC4 permutation update for boundary correctness.

---

## `sources/security/openssl/crypto/rc4/asm/rc4-x86_64.pl`

- **Purpose**: Main x86_64 RC4 perlasm generator for `RC4`, `RC4_set_key`, `RC4_options`, with runtime CPU dispatch across int/char schedules and Intel-vs-non-Intel tuned loops.
- **Important symbols/config**:
  - Capability-driven branching via `OPENSSL_ia32cap_P`:
    - bit 20 selects char schedule behavior in key setup/options,
    - bit 30 selects Intel-specific stream loop.
  - Multiple loop bodies: `.Loop8`, `.Loop16`, `.Lloop1`, `.Lcloop8/.Lcloop1`, `.LRC4_CHAR`.
  - `RC4_set_key` has separate `w*` (word/int) and `c*` (char/compressed) KSA loops and marks compressed with `256($dat)=-1`.
  - Optional Win64 SEH handlers emitted for NASM/Mingw outputs.
- **Dependencies**:
  - `x86_64-xlate.pl` translator.
  - OpenSSL CPU capability global `OPENSSL_ia32cap_P`.
  - RC4 key layout compatibility with other RC4 modules.
- **Integration role**: Core high-performance RC4 backend for x86_64 OpenSSL, interoperating with C-level dispatch and shared key structure.
- **Risks**:
  - Extremely microarchitecture-specific partial-register tactics; naive refactors can break performance or correctness.
  - Several divergent code paths must all preserve identical RC4 state semantics.
  - Legacy cipher with known security weaknesses.
- **Study notes**:
  - Start from `RC4_set_key` marker semantics, then map each `RC4` branch consuming that format.
  - For maintenance, verify with per-CPU regression benchmarks plus known-answer RC4 vectors across all paths.

