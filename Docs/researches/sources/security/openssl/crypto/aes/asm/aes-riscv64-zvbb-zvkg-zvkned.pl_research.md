# Research: sources/security/openssl/crypto/aes/asm/aes-riscv64-zvbb-zvkg-zvkned.pl

Source group: `group-026809-f6da235f7b50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/aes/asm/aes-mips.pl`
- **Purpose:** Perl generator for MIPS AES assembly: block encrypt/decrypt plus key schedule (`AES_encrypt`, `AES_decrypt`, `AES_set_encrypt_key`, `AES_set_decrypt_key`).
- **Important symbols/config:** `$flavour` selects ABI/pointer width (`o32`, `n32`, `64`, `nubi32`, `nubi64`); conditional paths for `__mips_smartmips`, `MIPS32R2/R6`; endian handling via `$big_endian` and synthetic ops (`_xtr`, `_ins`, `_ror`, `_bias`) rewritten at emit time.
- **Dependencies:** Includes `arch/mips_arch.h`; depends on compiler/preprocessor macros and `CC` env for endianness probing; emits PIC prologues (`.cpload/.cpsetup`) ABI-specific.
- **Integration role:** Provides architecture-optimized AES primitive backend using OpenSSL `AES_KEY` layout (round count read from offset `240`).
- **Risks:** Heavy preprocessor/ABI branching increases maintenance risk; table-based AES (`AES_Te`, `AES_Td`, `Te4/Td4`) has cache-timing exposure profile vs constant-time designs; correctness sensitive to endian/unaligned-load rewrites.
- **Study notes:** Core pattern is T-table rounds + special last round; decryption key setup does round-key reversal plus inverse mixcolumn transform in software.

### `sources/security/openssl/crypto/aes/asm/aes-parisc.pl`
- **Purpose:** Perl generator for PA-RISC AES encrypt/decrypt assembly with integrated tables.
- **Important symbols/config:** `$flavour` controls 32/64-bit (`$LEVEL`, stack frame, save/restore ops); entry points `AES_encrypt`, `AES_decrypt`, internals `_parisc_AES_encrypt/_decrypt`.
- **Dependencies:** Optional GNU assembler adaptation via `$ENV{CC} -Wa,-v`; transliterates pseudo-ops (`_ror`, `_srm`) into PA-RISC instruction forms and GNU-as syntax tweaks.
- **Integration role:** Supplies PA-RISC-specific AES backend with local `Te/Td/Te4/Td4` tables and PIC-style table addressing labels.
- **Risks:** Assembly dialect conversion path is fragile; table lookups are non-constant-time; large hand-scheduled loops are hard to verify/refactor.
- **Study notes:** Notable emphasis on aligned/unaligned input-output handling and software pipelining in loop bodies; comments indicate lineage from SPARC implementation.

### `sources/security/openssl/crypto/aes/asm/aes-ppc.pl`
- **Purpose:** Perl + `ppc-xlate.pl` generator for PowerPC AES encrypt/decrypt, including “compact” and non-compact round implementations.
- **Important symbols/config:** `$flavour` selects 32/64 and little-endian variants; wrapper functions `.AES_encrypt/.AES_decrypt` handle alignment/page-crossing-safe loads/stores; internal `Lppc_AES_*` and `*_compact`.
- **Dependencies:** Requires `ppc-xlate.pl` from perlasm tree; embeds full `Te/Td/Te4/Td4` data in output.
- **Integration role:** Architecture backend for single-block AES; comments note compact routines are preferred in practice for security reasons.
- **Risks:** Dual fast/compact codepaths increase behavioral complexity; table-based and compact S-box math have different perf/security tradeoffs; endian conversion logic is dense.
- **Study notes:** Strong focus on unaligned and cross-page-safe byte assembly/disassembly; decrypt compact path includes explicit GF(2^8) arithmetic to avoid large Td tables in rounds.

### `sources/security/openssl/crypto/aes/asm/aes-riscv32-zkn.pl`
- **Purpose:** RV32 scalar-crypto (`Zkne/Zknd`, optional `Zbkb`) AES backend generator for encrypt/decrypt and key schedule creation.
- **Important symbols/config:** Manual instruction encoders (`aes32esi/esmi/dsi/dsmi`, optional `rori`) emitted as `.word`; register tracking helpers (`use_reg/save_regs/load_regs`) auto-build prologue/epilogue.
- **Dependencies:** Requires CPUs/toolchains supporting relevant Zk* extensions; key schedule assumes OpenSSL `AES_KEY` rounds at offset `240`.
- **Integration role:** Exposes `rv32i_zkne_encrypt`, `rv32i_zknd_decrypt`, plus set-key variants including `zbkb`-accelerated versions.
- **Risks:** Raw opcode emission is brittle if ISA encodings/toolchain expectations drift; many generated schedule paths (128/192/256, enc/dec, zbkb/non-zbkb) are correctness-sensitive.
- **Study notes:** Decrypt key expansion uses explicit inverse-mixcolumn transformation (`invm4`) to match `aes32dsmi` round semantics.

### `sources/security/openssl/crypto/aes/asm/aes-riscv64-zkn.pl`
- **Purpose:** RV64 scalar-crypto AES generator using perlasm `riscv` helpers for block encrypt/decrypt and key setup.
- **Important symbols/config:** Uses `aes64es/esm`, `aes64ds/dsm`, `aes64ks1i/ks2`, `aes64im`; shared `AES_set_common` dispatch for key size and return codes.
- **Dependencies:** `use riscv;` from local perlasm libs; requires RV64 with Zk crypto instructions.
- **Integration role:** Provides `rv64i_zkne_encrypt`, `rv64i_zknd_decrypt`, `rv64i_zkne_set_encrypt_key`, `rv64i_zknd_set_decrypt_key`.
- **Risks:** Assumes scalar crypto extension presence at build/runtime integration layer; key schedule/decrypt schedule transformations must stay aligned with OpenSSL `AES_KEY` memory layout.
- **Study notes:** Cleaner than RV32 version since instructions are symbolic via helper macros, reducing `.word`-encoding risk.

### `sources/security/openssl/crypto/aes/asm/aes-riscv64-zvbb-zvkg-zvkned.pl`
- **Purpose:** Vectorized RV64 AES-XTS encrypt/decrypt backend using `V + Zvbb + Zvkg + Zvkned`.
- **Important symbols/config:** Requires `VLEN >= 128` and misaligned load/store support (`Zicclsm` comment); mode-specific helpers (`compute_xts_iv0`, `init_first_round`, ciphertext-stealing handlers).
- **Dependencies:** `riscv` perlasm macros for vector ops (`vaes*`, `vgmul`, `vbrev8`, `vsetvli`); uses two AES keys (`key1` data, `key2` tweak).
- **Integration role:** Implements XTS data path, including tweak generation via AES on IV and GF(2^128) multiplication for per-block tweaks.
- **Risks:** High algorithmic complexity around tail handling/ciphertext stealing; strict dependency on multiple vector crypto extensions limits portability.
- **Study notes:** Cleverly precomputes tweak lanes in vector form and advances them with `vgmul` to process multiple blocks per iteration.

### `sources/security/openssl/crypto/aes/asm/aes-riscv64-zvkb-zvkned.pl`
- **Purpose:** Vector RV64 CTR32 multi-block encrypt backend with `Zvkb + Zvkned`.
- **Important symbols/config:** Entry `rv64i_zvkb_zvkned_ctr32_encrypt_blocks`; separate 128/192/256 routines; vector mask/`viota` logic builds lane-wise counter sequence.
- **Dependencies:** Vector AES + vector bit-manipulation instructions; uses key round count at offset `240`.
- **Integration role:** High-throughput CTR keystream generation and XOR with input blocks, with big-endian counter byte-reversal handling.
- **Risks:** Counter-lane construction is subtle (endianness + lane mask); incorrect ctr increment logic would silently break interoperability.
- **Study notes:** Good example of vectorizing CTR by splatting IV and adding per-lane counters in one register group.

### `sources/security/openssl/crypto/aes/asm/aes-riscv64-zvkned.pl`
- **Purpose:** General vector RV64 AES backend (`Zvkned`) covering ECB/CBC encrypt/decrypt, single-block encrypt/decrypt, and key setup.
- **Important symbols/config:** Shared helpers for loading round keys and performing AES rounds; runtime dispatch by rounds (`10/12/14`) to 128/192/256 variants; failure path returns `-2`.
- **Dependencies:** `riscv` perlasm macros; requires vector AES instructions (`vaesz/vaesem/vaesef/vaesdm/vaesdf`) and key schedule ops (`vaeskf*`).
- **Integration role:** Main RISC-V vector AES primitive provider for multiple modes in OpenSSL’s AES asm layer.
- **Risks:** Wide surface area (many mode/key-size variants) increases regression risk; CBC decrypt has specialized multi-block path (128-bit case) that is performance-tuned but harder to audit.
- **Study notes:** Key setup supports 128/256 here (not 192), while data-path supports 192; worth tracing higher-level fallback/selection logic to confirm full coverage.

