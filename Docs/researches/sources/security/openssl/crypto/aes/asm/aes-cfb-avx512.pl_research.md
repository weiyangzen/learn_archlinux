# Research: sources/security/openssl/crypto/aes/asm/aes-cfb-avx512.pl

Source group: `group-026808-3ffe5d3726c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/aes/asm/aes-586.pl`

- **Purpose:** Perl/perlasm generator for IA-32 AES implementation (encrypt/decrypt, key schedule setup, CBC mode), with multiple codepaths (`x86`, `MMX/SSE`, compact vs non-compact table usage).
- **Important symbols/config:**
  - Entry points generated: `AES_encrypt`, `AES_decrypt`, `AES_cbc_encrypt`, `AES_set_encrypt_key`, `AES_set_decrypt_key`, plus internal `_x86_*`/`_sse_*` helpers.
  - Tunables: `$speed_limit=512` (CBC compact/non-compact switch), `$small_footprint`, `$vertical_spin` experimental path.
  - Static table labels: `AES_Te`, `AES_Td`, plus Te4/Td4 copies and `rcon`.
- **Dependencies:** `x86asm.pl` perlasm backend; CPU capability checks via `OPENSSL_ia32cap_P`; OpenSSL `AES_KEY` layout assumptions (round count at byte offset 240).
- **Integration role:** Legacy/highly tuned 32-bit backend used when AES-NI is unavailable/not selected; includes runtime dispatch for SSE in block/cbc flows and alias-avoidance stack/key placement logic.
- **Risks:** Table-based AES remains timing-sensitive in some environments; complexity/branching increases maintenance risk; correctness tightly coupled to ABI/register-save and `AES_KEY` binary layout.
- **Study notes:** Follow flow in this order: wrappers (`AES_encrypt`/`AES_decrypt`) → `_x86/_sse_*_compact` cores → CBC fast/slow paths → key schedule routines; comments document performance history and threat-model assumptions.

---

## `sources/security/openssl/crypto/aes/asm/aes-armv4.pl`

- **Purpose:** Perl generator for ARMv4 AES assembly implementing block encrypt/decrypt and key schedule generation (including enc->dec key transformation).
- **Important symbols/config:**
  - Exported functions: `AES_encrypt`, `AES_decrypt`, `AES_set_encrypt_key`, `AES_set_decrypt_key`, `AES_set_enc2dec_key`.
  - Internal cores: `_armv4_AES_encrypt`, `_armv4_AES_decrypt`, `_armv4_AES_set_encrypt_key`, `_armv4_AES_set_enc2dec_key`.
  - Handles `__thumb2__`, `__ARM_ARCH__`, and endian paths (`rev`/bytewise load-store).
- **Dependencies:** `arm-xlate.pl` translator; optional `arch/arm_arch.h`; OpenSSL AES key schedule layout (`rounds` at offset 240).
- **Integration role:** Software AES fallback for older ARM (pre-crypto extensions), with endian-neutral I/O and architecture-conditional assembly output.
- **Risks:** Table lookups imply cache-timing exposure vs constant-time hardware AES paths; heavy preprocessor/ISA branching complicates portability and verification.
- **Study notes:** Read data-table section (`AES_Te`/`AES_Td`) first, then wrapper/load-store endian handling, then `_armv4_*` round loops.

---

## `sources/security/openssl/crypto/aes/asm/aes-c64xplus.pl`

- **Purpose:** Perl generator for TI C64x+ DSP AES assembly, covering encrypt/decrypt, key setup, decrypt-key derivation, and CTR32 mode.
- **Important symbols/config:**
  - Exported symbols include `_AES_encrypt`, `_AES_decrypt`, `_AES_set_encrypt_key`, `_AES_set_decrypt_key`, `_AES_ctr32_encrypt` (with EABI alias handling).
  - Uses software-pipelined loops (`SPLOOPD`/`SPKERNEL`) and endian-dependent extraction/packing macros.
  - Embedded tables: `AES_Te`, `AES_Td`, `AES_Te4`, `AES_Td4`, `rcon`.
- **Dependencies:** TI assembler semantics/features, ABI mode (`__TI_EABI__`), DSP GF arithmetic register behavior (`GFPGFR`) for decrypt key transform.
- **Integration role:** Platform-optimized AES backend for TI DSP targets where this assembly is available, including stream mode acceleration (`ctr32`).
- **Risks:** Architecture-specific scheduling/banking assumptions may affect timing and reproducibility; code is hard to modify safely due to VLIW slot scheduling constraints.
- **Study notes:** Understand register aliases first, then `_AES_encrypt/_AES_decrypt` loop bodies, then key setup branches for 128/192/256-bit keys.

---

## `sources/security/openssl/crypto/aes/asm/aes-cfb-avx512.pl`

- **Purpose:** Perl generator for x86_64 AES-CFB128 VAES/AVX-512 encrypt/decrypt plus runtime eligibility probe.
- **Important symbols/config:**
  - Functions: `ossl_aes_cfb128_vaes_eligible`, `ossl_aes_cfb128_vaes_enc`, `ossl_aes_cfb128_vaes_dec`.
  - Toolchain capability detection in Perl (`gas`, `nasm`, `ml64`, `clang/icx`) controls whether real VAES code is emitted.
  - Decrypt path processes 16x/4x/1x blocks in parallel; encrypt remains effectively serial per CFB dependency.
- **Dependencies:** `x86_64-xlate.pl`, `OPENSSL_ia32cap_P` bit layout, VAES+AVX-512 ISA availability, OpenSSL `AES_KEY` round/key schedule layout.
- **Integration role:** High-performance CFB128 backend for modern Intel CPUs; provides explicit feature gate and fallback stub generation when assembler support is missing.
- **Risks:** If mock stubs are accidentally called, they execute `UD2` (intentional crash); correctness depends on exact cpucap interpretation and careful partial-block mask logic.
- **Study notes:** Start with eligibility function, then key-schedule preload helpers, then `enc` pre/mid/post flow, then `dec` parallel pipeline and IV chaining behavior.

---

## `sources/security/openssl/crypto/aes/asm/aes-ia64.S`

- **Purpose:** Handwritten IA-64 assembly implementing AES block encrypt/decrypt with integrated Te/Td/Te4/Td4 tables.
- **Important symbols/config:**
  - Internal cores: `_ia64_AES_encrypt`, `_ia64_AES_decrypt`; public wrappers: `AES_encrypt`, `AES_decrypt`.
  - Uses IA-64-specific rotating registers/predicates/software pipelining (`brp.loop.imp`, `ar.lc`, `ar.ec`).
  - Compile-time knobs/macros for endianness and key-schedule element size (`KSZ`, `LDKEY`).
- **Dependencies:** IA-64 ABI conventions, optional HP-UX and endian conditionals, OpenSSL AES key layout (round count load via fixed offset).
- **Integration role:** Legacy IA-64 optimized software AES backend with alignment-aware load/store paths and local table storage in `.text`.
- **Risks:** Table-based design still has timing side-channel surface; extremely architecture-specific scheduling makes maintenance/regression analysis difficult.
- **Study notes:** Wrapper handles alignment/endian marshaling; core routines perform round transforms; decrypt core is script-derived from encrypt (embedded generation note).

