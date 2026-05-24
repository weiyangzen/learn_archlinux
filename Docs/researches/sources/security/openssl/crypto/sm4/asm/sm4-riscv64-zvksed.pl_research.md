# Research: sources/security/openssl/crypto/sm4/asm/sm4-riscv64-zvksed.pl

Source group: `group-026928-f71183d053ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/sm4/asm/sm4-armv8.pl`

**Purpose**
- PerlAsm generator for AArch64 SM4 using Armv8 Crypto SM4 instructions (`sm4e`, `sm4ekey`).
- Emits key schedule plus block/ECB/CBC/CTR routines under `sm4_v8_*`.

**Important symbols/config**
- Prefix: `sm4_v8`.
- Constants: `.Lck` (CK table), `.Lfk` (FK table).
- Key APIs: `sm4_v8_set_encrypt_key`, `sm4_v8_set_decrypt_key`.
- Data APIs: `sm4_v8_encrypt/decrypt`, `sm4_v8_ecb_encrypt`, `sm4_v8_cbc_encrypt`, `sm4_v8_ctr32_encrypt_blocks`.
- Endianness helpers: `rev32`, output word reordering via `rev64` + `ext`.
- `.arch armv8-a+crypto`; includes `arch/arm_arch.h` macros (`AARCH64_VALID_CALL_TARGET`, PAC/BTI related call-target hardening).

**Dependencies**
- `arm-xlate.pl` translator (or fallback path).
- Arm assembler acceptance of `sm4*` mnemonics; has manual opcode emission (`unsm4`) fallback using `.inst`.

**Integration role**
- Hardware fast-path backend for SM4 on Armv8 Crypto-capable CPUs.
- Provides multi-block vectorized loops (4/8 blocks) used by mode wrappers (ECB/CBC/CTR) for throughput.

**Risks**
- Endianness and lane-order logic is dense (`rev32/rev64/ext`) and easy to regress.
- CBC/CTR loop boundaries assume block-aligned lengths; callers must enforce mode contract.
- Opcode fallback logic must stay aligned with instruction encodings.

**Study notes**
- Track one path end-to-end: load → `rev32` → 32 rounds (`enc_blk`/`enc_4blks`) → reorder/store.
- Compare decrypt-key generation vs encrypt-key storage order to understand reuse of same round primitive.

---

## `sources/security/openssl/crypto/sm4/asm/sm4-riscv64-zvksed.pl`

**Purpose**
- PerlAsm-style generator for RV64 SM4 using RISC-V Vector Crypto (`Zvksed`, `Zvkb`) and vector ISA `V`.
- Implements SM4 key schedule + CBC/ECB-like block ops + CTR-related primitives with vector instructions.

**Important symbols/config**
- ISA assumptions in header: `RV64I`, `V` (VLEN ≥ 128), `Zvkb`, `Zvksed`.
- Prefixes/symbols: `rv64i_zvksed_sm4_*`.
- Helpers: `enc_load_key`, `dec_load_key`, `enc_blk`, `dec_blk`, `dec_4blks`.
- Reversed word-order load/store helpers: `reverse_order_L/S` using strided vector memory ops.
- Constants: `FK` table; `.Lreverse_index` for vector gather order.

**Dependencies**
- Perl module `riscv` (from local `perlasm` path).
- Assembler/toolchain with vector-crypto instruction support.
- No external xlate script; instruction strings are emitted via `riscv` helper functions.

**Integration role**
- RISC-V hardware acceleration backend for SM4 modes (notably CBC enc/dec and single-block/key APIs).
- Handles block batching (4/8 blocks) to amortize vector setup cost.

**Risks**
- Heavy reliance on element-order reversal and `vrev8`/strided memory semantics; portability risk across toolchains if encoding/support differs.
- Correctness depends on caller passing valid block-multiple lengths for CBC.
- Vector length assumptions (`vsetivli ... 4x e32`) are explicit; non-conforming cores are incompatible.

**Study notes**
- Validate key-order expectations: `set_encrypt_key` stores forward, `set_decrypt_key` stores reversed for direct `dec_load_key`.
- Map CBC decrypt pipeline carefully: ciphertext snapshot, decrypt, XOR chain, IV update per block.

---

## `sources/security/openssl/crypto/sm4/asm/sm4-x86_64.pl`

**Purpose**
- x86_64 generator for Intel SM4 instructions (`vsm4key4`, `vsm4rnds4`) with runtime generation fallback for older assemblers.
- Exposes `hw_x86_64_sm4_*` key/encrypt/decrypt routines.

**Important symbols/config**
- Prefix: `hw_x86_64_sm4`.
- Toolchain capability probes:
  - GNU as version checks (`>=2.22` for translated use, `>=2.42` native mnemonics).
  - NASM and LLVM version checks for equivalent support.
- Constants: `SM4_FK`, `SM4_CK`, shuffle masks `IN_SHUFB`, `OUT_SHUFB`.
- Fallback path emits `ud2` stubs if unsupported config.
- Optional binary translation function `sm4op` emits `.byte` encodings when mnemonic support is absent.

**Dependencies**
- `x86_64-xlate.pl` perlasm translator.
- Host toolchain/version discoverability through `$ENV{CC}`/`nasm -v`.

**Integration role**
- Intel hardware path for single-block SM4 key setup/encrypt/decrypt.
- Build-time adaptability: same source works across assemblers with/without native SM4 syntax.

**Risks**
- Toolchain-detection heuristics can misclassify unusual build environments.
- Byte-encoding fallback (`sm4op`) is brittle if instruction forms expand or assembler syntax changes.
- Unsupported build path intentionally traps (`ud2`); higher-level dispatch must prevent accidental execution.

**Study notes**
- Decrypt path uses reversed round-key order via `vpshufd $27`; compare with encrypt’s forward key use.
- Review how this file separates “can assemble” from “can execute” concerns (build-time vs runtime CPU dispatch elsewhere).

---

## `sources/security/openssl/crypto/sm4/asm/vpsm4-armv8.pl`

**Purpose**
- AArch64 ASIMD software SM4 implementation (table/S-box based), not using Arm SM4 instructions.
- Provides broad mode coverage: key setup, block, ECB/CBC/CTR, and XTS (including `_gb` variant).

**Important symbols/config**
- Prefix: `vpsm4`.
- Large `.rodata` tables: full SM4 S-box, CK/FK, shuffle constants, XTS magic.
- Core helpers:
  - `sbox`, `sbox_double`, `sbox_1word`.
  - `sm4_1blk`, `sm4_4blks`, `sm4_8blks`.
  - `transpose` for lane/block layout transforms.
- XTS-specific helpers: tweak computation in scalar/vector forms, ciphertext stealing paths.
- Endianness handling: `rev32`, `rev32_armeb`, optional `rbit` behavior for `_gb`.

**Dependencies**
- `arm-xlate.pl`.
- `arch/arm_arch.h` macros for call-target/PAC handling.
- NEON/ASIMD instruction availability (`.arch armv8-a`).

**Integration role**
- Software-vector fallback/alternative on Arm64 when dedicated SM4 instructions are unavailable or not selected.
- Covers both standard block modes and storage-oriented XTS flows.

**Risks**
- Very complex control flow, especially XTS tail handling and tweak swapping in decrypt.
- Many register aliases/reuse points; high maintenance risk for subtle data hazards.
- Table-driven S-box and byte-order transforms are correctness-sensitive and hard to audit casually.

**Study notes**
- Study in layers: (1) round primitive, (2) 1/4/8-block wrappers, (3) mode wrappers, (4) XTS tail logic.
- XTS remainder handling (`remain`, last two-block swap/steal) deserves dedicated test-vector tracing.

---

## `sources/security/openssl/crypto/sm4/asm/vpsm4_ex-armv8.pl`

**Purpose**
- Enhanced Arm64 ASIMD SM4 implementation using `AESE`-assisted affine/matrix trick to accelerate SM4 S-box.
- Functional scope mirrors `vpsm4-armv8.pl` (key/block/ECB/CBC/CTR/XTS), with optimized S-box pipeline.

**Important symbols/config**
- Prefix: `vpsm4_ex`.
- `.arch armv8-a+crypto` (requires AES instruction support).
- New constants in `.Lsbox_magic`: masks and affine matrices (`Mask`, `TAH/TAL`, `ATAH/ATAL`, `ANDMask`) for S-box transform.
- `mul_matrix` + `aese` sequence replaces table-only S-box work in `sbox`/`sbox_double`/`sbox_1word`.
- Mode and XTS structure remains largely parallel to non-`_ex` file.

**Dependencies**
- `arm-xlate.pl`, `arch/arm_arch.h`.
- CPU/assembler support for AESE/crypto extension.

**Integration role**
- Higher-performance Arm software path where AES instructions exist but SM4-specific instructions may not be used.
- Drop-in API-compatible backend relative to `vpsm4`.

**Risks**
- Affine-transform constants must exactly match SM4↔AES S-box mapping; any corruption breaks correctness silently.
- Same complexity risks as `vpsm4` for multi-mode and XTS tail code.
- Requires careful endianness treatment (`__AARCH64EB__` branches) due to matrix/table layout dependence.

**Study notes**
- Best comparative study is diff vs `vpsm4-armv8.pl`: isolate only S-box/key-schedule changes first, then confirm identical mode logic.
- Verify with known-answer tests across LE/BE and XTS partial-block cases since this path mixes algebraic transforms + mode complexity.

