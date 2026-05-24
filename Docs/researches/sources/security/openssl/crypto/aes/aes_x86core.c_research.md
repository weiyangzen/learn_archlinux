# Research: sources/security/openssl/crypto/aes/aes_x86core.c

Source group: `group-026807-ecd993669914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_cbc.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_cbc.c)
- **Purpose:** Thin CBC-mode adapter around generic mode helpers.
- **Important symbols/config:** `AES_cbc_encrypt(...)`; branches on `enc`; uses `CRYPTO_cbc128_encrypt/decrypt` with function pointers to `AES_encrypt/AES_decrypt`.
- **Dependencies:** `<openssl/aes.h>`, `<openssl/modes.h>`, `internal/deprecated.h`.
- **Integration role:** Keeps deprecated low-level AES CBC API alive while delegating block processing to shared mode code.
- **Risks:** No padding/authentication; caller must manage IV and block alignment semantics correctly; deprecated API surface.
- **Study notes:** Good example of OpenSSL’s “mode wrapper + block primitive callback” pattern.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_cfb.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_cfb.c)
- **Purpose:** CFB wrappers for 128-bit, 1-bit, and 8-bit segment variants.
- **Important symbols/config:** `AES_cfb128_encrypt`, `AES_cfb1_encrypt`, `AES_cfb8_encrypt`; `*num` carries streaming state; CFB1 expects MSB-first packed bits.
- **Dependencies:** `<openssl/aes.h>`, `<openssl/modes.h>`, `internal/deprecated.h`.
- **Integration role:** Deprecated API compatibility layer over `CRYPTO_cfb*` helpers.
- **Risks:** Mismanaging `num`/IV across calls breaks stream continuity; CFB1 bit-order mistakes are easy.
- **Study notes:** All paths use `AES_encrypt` only (normal for CFB enc/dec keystream generation).

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_core.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_core.c)
- **Purpose:** Main software AES implementation and key schedule logic for low-level APIs, with multiple compile-time variants.
- **Important symbols/config:**
  - `OPENSSL_AES_CONST_TIME && !AES_ASM`: constant-time style algebraic S-box/round ops (`SubLong`, `InvSubLong`, `MixColumns`, `Cipher`, `InvCipher`, `KeyExpansion`).
  - `!AES_ASM` (table path): classic `Te*`/`Td*` lookup-table AES, optional `FULL_UNROLL`.
  - `AES_ASM`: C key schedule support path used with assembly-enabled builds.
  - Public low-level entry points: `AES_set_encrypt_key`, `AES_set_decrypt_key`, `AES_encrypt`, `AES_decrypt` (availability depends on branch/build).
- **Dependencies:** `aes_local.h`, `<openssl/aes.h>`, `<openssl/crypto.h>`, `internal/deprecated.h`, `assert`.
- **Integration role:** Core primitive backing mode wrappers and legacy callers; also supports provider/libcrypto builds via shared sources.
- **Risks:** Table-based branches are faster but classically more sensitive to cache-timing leakage than constant-time algebraic paths; complexity and macro branching increase audit difficulty.
- **Study notes:** Track which branch is compiled for a target (`AES_ASM`, `OPENSSL_AES_CONST_TIME`, `FULL_UNROLL`) before reasoning about behavior/perf/security.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ecb.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ecb.c)
- **Purpose:** One-block ECB wrapper.
- **Important symbols/config:** `AES_ecb_encrypt`; asserts valid `enc`; dispatches to `AES_encrypt`/`AES_decrypt`.
- **Dependencies:** `aes_local.h`, `<openssl/aes.h>`, `internal/deprecated.h`, `assert`.
- **Integration role:** Minimal compatibility API for deprecated ECB call sites.
- **Risks:** ECB mode is structurally unsafe for most data patterns; no IV/padding/authentication handling.
- **Study notes:** Function is intentionally tiny; semantics are entirely in core encrypt/decrypt.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ige.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ige.c)
- **Purpose:** Implements deprecated IGE and biIGE modes.
- **Important symbols/config:**
  - `UNALIGNED_MEMOPS_ARE_FAST`, `aes_block_t`, `load_block/store_block` choose fast unaligned casts vs memcpy path.
  - `AES_ige_encrypt`: IV is **2 blocks**, mutates `ivec` for chaining.
  - `AES_bi_ige_encrypt`: IV is **4 blocks**.
  - Explicit comment: biIGE historically uses only one key despite `key2` argument (backward-compat bug preserved).
- **Dependencies:** `internal/cryptlib.h`, `aes_local.h`, `<openssl/aes.h>`, `internal/deprecated.h`.
- **Integration role:** Legacy-mode support gated by build option (`deprecated-3.0` in build file).
- **Risks:** Nonstandard/deprecated modes; strict block-multiple requirement; complex in-place behavior; preserved biIGE key-usage bug can surprise auditors.
- **Study notes:** The in/out alias and alignment branches are critical for correctness/perf; test with overlap and IV update expectations.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_local.h](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_local.h)
- **Purpose:** Internal AES utility header (types, endian helpers, compile knobs).
- **Important symbols/config:** `GETU32/PUTU32`, `SWAP` (MSVC x86/x64 fast path), typedefs `u8/u16/u32/u64`, `MAXNR=14`, `FULL_UNROLL` currently undefined.
- **Dependencies:** `<openssl/e_os2.h>`, libc headers.
- **Integration role:** Shared low-level glue across AES C files.
- **Risks:** `GETU32/PUTU32` cast-based path can be alignment-sensitive on some platforms; macro behavior changes across compilers/targets.
- **Study notes:** This file explains byte-order assumptions that drive table layout in core implementations.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_misc.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_misc.c)
- **Purpose:** Small metadata helper for legacy API.
- **Important symbols/config:** `AES_options()` returns `"aes(full)"` or `"aes(partial)"` based on `FULL_UNROLL`; compiled only when deprecated 3.0 APIs are enabled.
- **Dependencies:** `<openssl/opensslv.h>`, `<openssl/aes.h>`, `aes_local.h`.
- **Integration role:** Introspection/string reporting, not crypto logic.
- **Risks:** Low; mostly build-flag reporting.
- **Study notes:** Useful for verifying which loop-unroll style got compiled in legacy builds.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ofb.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_ofb.c)
- **Purpose:** OFB-128 wrapper.
- **Important symbols/config:** `AES_ofb128_encrypt`; forwards to `CRYPTO_ofb128_encrypt` with `AES_encrypt` callback and streaming `*num`.
- **Dependencies:** `<openssl/aes.h>`, `<openssl/modes.h>`, `internal/deprecated.h`.
- **Integration role:** Legacy OFB API bridge to shared mode engine.
- **Risks:** Caller must preserve IV/num state across chunks; no integrity protection.
- **Study notes:** Mirrors CFB/OFB wrapper style exactly.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_wrap.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_wrap.c)
- **Purpose:** AES key-wrap/unwrap API wrappers.
- **Important symbols/config:** `AES_wrap_key`, `AES_unwrap_key`; call `CRYPTO_128_wrap` / `CRYPTO_128_unwrap`; optional IV passthrough.
- **Dependencies:** `<openssl/aes.h>`, `<openssl/modes.h>`, `internal/cryptlib.h`, `internal/deprecated.h`.
- **Integration role:** Exposes RFC-style key wrapping via legacy AES_KEY interface.
- **Risks:** Input length/IV semantics must match wrap algorithm expectations; deprecated low-level interface.
- **Study notes:** Unlike CBC/CFB/OFB, return value is status/length from wrap helpers, so error handling matters.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_x86core.c](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/aes_x86core.c)
- **Purpose:** Experimental x86/x86_64 C AES core emphasizing little-endian, unaligned access, and cache-time mitigation experiments.
- **Important symbols/config:**
  - `AES_COMPACT_IN_OUTER_ROUNDS` / `AES_COMPACT_IN_INNER_ROUNDS` trade speed vs table footprint.
  - `prefetch256()` touches table lines ahead of use.
  - Overrides `GETU32` for little-endian direct loads; defines `ROTATE` via compiler/asm intrinsics.
  - Contains full `AES_set_*_key`, `AES_encrypt`, `AES_decrypt` using compact/expanded table strategies.
- **Dependencies:** `<openssl/aes.h>`, `aes_local.h`, `assert`.
- **Integration role:** Specialized reference/experimental implementation for x86-family contexts; from this snippet, it is not listed in this directory’s `build.info` source list.
- **Risks:** Architecture assumptions (unaligned + little-endian) reduce portability; table-based operations still need side-channel scrutiny.
- **Study notes:** Valuable for understanding OpenSSL’s historical perf/security tradeoff experiments in C before/alongside asm paths.

### FILE: [/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/build.info](/home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/aes/build.info)
- **Purpose:** Build orchestration for AES sources across libcrypto and provider libraries, with per-architecture asm selection.
- **Important symbols/config:**
  - Base `$AESASM=aes_core.c aes_cbc.c`; overridden by arch-specific asm bundles when asm is enabled.
  - Defines arch macros like `AES_ASM`, `VPAES_ASM`, `BSAES_ASM`, `AES_CTR_ASM`, `AES_XTS_ASM`.
  - `SOURCE[../../libcrypto]` includes mode wrappers (`aes_cfb.c`, `aes_ofb.c`, `aes_wrap.c`); `aes_ige.c` only when deprecated-3.0 is enabled.
  - Mirrors selected defines into `libcrypto`, `libfips`, `libdefault`, and sometimes `liblegacy`.
  - Extensive `GENERATE[...]` rules for perlasm-produced assembly.
- **Dependencies:** OpenSSL unified build system variables/conditions (`$target{asm_arch}`, `$disabled{...}`).
- **Integration role:** Decides which AES implementation variant is compiled and where it is linked; central to behavior/perf/security profile.
- **Risks:** High configuration complexity; wrong define/source combinations can silently change constant-time/performance characteristics.
- **Study notes:** For any target-specific analysis, start here to determine actual compiled AES path before reading C/asm internals.

