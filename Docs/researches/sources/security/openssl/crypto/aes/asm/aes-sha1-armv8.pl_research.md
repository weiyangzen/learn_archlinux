# Research: sources/security/openssl/crypto/aes/asm/aes-sha1-armv8.pl

Source group: `group-026810-69c947f04ab0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/aes/asm/aes-riscv64.pl`

- **Purpose:** Perl code generator that emits RISC-V64 assembly for `AES_encrypt`, `AES_decrypt`, `AES_set_encrypt_key`, and `AES_set_decrypt_key`, plus AES tables/constants.
- **Key symbols:** `use_reg/use_regs/save_regs/load_regs`, `do_lookup`, `do_lookup_byte`, `do_lookup_Td4`, `do_enc_lookup`, `do_dec_lookup`; exported asm symbols `AES_encrypt`, `AES_decrypt`, `AES_set_encrypt_key`, `AES_set_decrypt_key`.
- **Configuration/ABI assumptions:** CLI `$flavour/$output`; hardcoded `AES_KEY` layout (`rounds` at offset `240`); explicit callee/caller-saved register tracking; stack alignment to 16 bytes.
- **Dependencies:** OpenSSL build/perlasm flow, RISC-V assembler, AES T-table data (`AES_Te*`, `AES_Td*`, `AES_Td4`, `AES_rcon`) embedded in `.rodata`.
- **Integration role:** Architecture-specific backend used by OpenSSL’s AES implementation on RISC-V64 when this generated asm is selected.
- **Notable behavior:** Table-walk rounds for encrypt/decrypt; special final-round byte lookups; decrypt key setup calls encrypt key setup first, then inverts/mixes round keys.
- **Risks:** Table-based AES can be cache-timing sensitive; correctness tightly coupled to key-struct offsets and table alignment math (`~0xFFF` masking); decrypt path notes BE key schedule expectation.
- **Study notes:** Verify round-count handling (10/12/14), final-round packing logic, and key schedule branch structure for 128/192/256-bit keys.

## `sources/security/openssl/crypto/aes/asm/aes-s390x.pl`

- **Purpose:** Perl generator for s390x AES assembly covering single-block AES, key schedule, and block modes (`CBC`, `CTR32`, `XTS`) with software and hardware-assisted paths.
- **Key symbols:** `AES_encrypt/decrypt`, `_s390x_AES_encrypt/decrypt`, `AES_set_encrypt_key`, `AES_set_decrypt_key`, `AES_cbc_encrypt`, `AES_ctr32_encrypt`, `AES_xts_encrypt/decrypt`, `_s390x_xts_km`.
- **Configuration/feature gating:** `$flavour` controls 31/64-bit codegen (`$SIZE_T`, `$g` suffix); `$softonly` toggle; runtime capability checks via `OPENSSL_s390xcap_P` and function-code fields.
- **Dependencies:** `arch/s390x_arch.h`; s390 crypto instructions (`km`, `kmc`, `kma`, optional `kmctr` path scaffolded); embedded Te/Td tables + Te4/Td4 + rcon.
- **Integration role:** High-performance s390x provider for AES primitives and common modes in OpenSSL, selecting hardware acceleration when available.
- **Notable behavior:** `key->rounds` is overloaded as software-rounds or hardware function code; decrypt setup may set a decrypt flag bit for hardware use.
- **Risks:** Very high complexity and many mode-specific tails/truncation paths; subtle behavior depends on CPU capability bits and exact ABI mode; software fallback is table-based (side-channel profile differs from hardware path).
- **Study notes:** Track control split by hardware/software first, then per-mode tail handling (partial blocks, ciphertext stealing, counter handling), then key schedule semantics.

## `sources/security/openssl/crypto/aes/asm/aes-sha1-armv8.pl`

- **Purpose:** Generates AArch64 assembly for fused AES-CBC + HMAC-SHA1 routines for encrypt/auth and auth/decrypt workloads.
- **Key symbols:** Helper emitters `aes192_aes256_handle` and `aes192_aes256_dec_handle`; exported functions `asm_aescbc_sha1_hmac` and `asm_sha1_hmac_aescbc_dec`.
- **Configuration/struct contract:** Uses `arm-xlate.pl`; requires `CIPH_DIGEST` offsets (`CIPHER_KEY`, `CIPHER_KEY_ROUNDS`, `CIPHER_IV`, `HMAC_IKEYPAD`, `HMAC_OKEYPAD`) to match C layout.
- **Dependencies:** ARMv8 Crypto extensions (`AESE/AESD/AESMC/AESIMC`, `SHA1*` instructions); OpenSSL arch header `arch/arm_arch.h`; precomputed SHA round constants `.Lrcon`.
- **Integration role:** Specialized fast path for combined cipher+MAC processing (notably IPsec-like packet layout assumptions) to reduce memory traffic and improve throughput.
- **Notable behavior:** Heavy unrolling with long/short-case thresholds; interleaves AES and SHA pipelines; supports AES-128/192/256 round handling in shared templates.
- **Risks:** Strict input constraints (e.g., `clen % 16 == 0`, digest length relations) are documented as required; violating them gives undefined results; large hand-unrolled control flow is hard to audit.
- **Study notes:** Focus on dataflow staging between AES blocks and SHA message schedule, then verify final HMAC construction (inner digest completion + outer hash).

