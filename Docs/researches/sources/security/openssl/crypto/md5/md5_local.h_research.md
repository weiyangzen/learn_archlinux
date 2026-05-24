# Research: sources/security/openssl/crypto/md5/md5_local.h

Source group: `group-026885-4dea2b0ce271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/md5/build.info`
- **Purpose**: OpenSSL unified-build recipe for MD5 sources, including C fallback, arch-specific assembly, and legacy-provider linkage behavior.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `$MD5ASM_*` per-arch assembly selection (`x86`, `x86_64`, `aarch64`, `loongarch64`, `riscv64`, `sparcv9`)
  - `MD5_ASM` define via `$MD5DEF` when assembly path is active
  - Conditional dual inclusion into `../../libcrypto` and `../../providers/liblegacy.a`
  - `GENERATE[...]` rules for asm-perl generated `.S/.s` files
- **Dependencies**:
  - Build-time perl asm generators under `asm/`
  - OpenSSL target metadata (`$target{asm_arch}`), feature toggles (`disabled{asm,module,shared}`)
- **Integration role**:
  - Central switchboard deciding whether `md5_block_data_order` comes from C or assembly.
  - Handles subtle provider/libcrypto composition to avoid duplicate symbols in no-shared/no-deprecated combinations.
- **Risks**:
  - Mis-set feature flags can cause duplicate/undefined MD5 symbols across `libcrypto`/`liblegacy`.
  - Arch detection gaps can silently fall back to slower C path.
  - RISC-V path mixes C dispatcher + asm variants; packaging omissions break runtime dispatch.
- **Study notes**:
  - Read alongside provider build rules to understand why legacy and default provider both need MD5 objects.
  - Trace `MD5_ASM` into `md5_local.h` macro remapping.

## `sources/security/openssl/crypto/md5/md5_dgst.c`
- **Purpose**: Core MD5 state init and portable block transform implementation (when asm override is absent).
- **Important symbols/config**:
  - `MD5_Init()` initializes RFC1321 IV constants (`A/B/C/D`).
  - `md5_block_data_order()` implements 64-step MD5 compression (R0-R3 rounds).
  - `#ifndef md5_block_data_order` allows asm remap to replace this implementation.
- **Dependencies**:
  - `md5_local.h` for round macros (`R0..R3`, `HOST_c2l`, types)
  - `internal/deprecated.h` (API deprecation handling)
- **Integration role**:
  - Baseline digest engine used by `MD5_Update/Final` plumbing from `md32_common.inc` inclusion path.
  - Fallback for architectures without enabled asm.
- **Risks**:
  - MD5 is cryptographically broken (collision-prone); safe only for legacy/non-security-sensitive compatibility use.
  - Macro-heavy code is hard to audit; endian/load macros are correctness-critical.
- **Study notes**:
  - Map each round constant/order to RFC1321 for verification.
  - Compare with asm outputs to understand optimization equivalence.

## `sources/security/openssl/crypto/md5/md5_local.h`
- **Purpose**: MD5 private header wiring algorithm macros, asm symbol remapping, and generic md32 framework integration.
- **Important symbols/config**:
  - `MD5_ASM`-gated alias: `md5_block_data_order -> ossl_md5_block_asm_data_order` on supported arches.
  - Hash framework bindings: `HASH_*` macros used by `crypto/md32_common.inc`.
  - MD5 boolean functions/macros: `F/G/H/I`, round ops `R0..R3`.
  - `DATA_ORDER_IS_LITTLE_ENDIAN`.
- **Dependencies**:
  - Public headers: `<openssl/md5.h>`, `<openssl/e_os2.h>`
  - Shared hashing template: `"crypto/md32_common.inc"`
- **Integration role**:
  - Glue layer connecting MD5-specific logic to common update/final/transform machinery.
  - Single place where build-time `MD5_ASM` define changes runtime implementation binding.
- **Risks**:
  - Preprocessor arch conditions can drift from build system arch selection.
  - Macro side effects/typing assumptions can introduce subtle UB/perf issues across compilers.
- **Study notes**:
  - Track where `ROTATE`, `HOST_l2c`, `MD32_REG_T` are defined in md32 common stack.
  - Validate arch predicates match `build.info` assembly targets.

## `sources/security/openssl/crypto/md5/md5_one.c`
- **Purpose**: One-shot convenience API `MD5(data,len,out)` wrapper around init/update/final.
- **Important symbols/config**:
  - `MD5()` returns caller buffer or internal static buffer `m[MD5_DIGEST_LENGTH]` when `md==NULL`.
  - `CHARSET_EBCDIC` path converts input via `ebcdic2ascii` in chunks.
  - `OPENSSL_cleanse(&c, sizeof(c))` clears stack context after use.
- **Dependencies**:
  - `<openssl/md5.h>`, `<openssl/crypto.h>`, optional `<openssl/ebcdic.h>`
- **Integration role**:
  - Legacy compatibility API used by callers that want a single function rather than streaming API.
- **Risks**:
  - Static internal output buffer is not thread-safe/reentrant when `md==NULL`.
  - Continues exposing MD5 usage surface despite deprecation.
- **Study notes**:
  - Prefer explicit output buffer + EVP APIs in modern code.
  - Check call sites for unsafe reliance on static return buffer.

## `sources/security/openssl/crypto/md5/md5_riscv.c`
- **Purpose**: RISC-V runtime dispatcher selecting best asm MD5 block routine based on Zbb capability.
- **Important symbols/config**:
  - Exports `ossl_md5_block_asm_data_order(...)`
  - Dispatches to:
    - `ossl_md5_block_asm_data_order_zbb` when `RISCV_HAS_ZBB()`
    - `ossl_md5_block_asm_data_order_riscv64` otherwise
- **Dependencies**:
  - `arch/riscv_arch.h` for feature detection macro
  - Companion asm objects generated by build rules
- **Integration role**:
  - Allows single symbol binding from `md5_local.h` while preserving runtime CPU feature optimization.
- **Risks**:
  - Feature detection mismatch vs actual CPU/ABI can select wrong path.
  - Requires both asm variants linked correctly; missing object yields link/runtime failure.
- **Study notes**:
  - Inspect `RISCV_HAS_ZBB()` implementation (compile-time vs runtime probe).
  - Confirm symbol names match generated asm exports exactly.

## `sources/security/openssl/crypto/md5/md5_sha1.c`
- **Purpose**: Combined MD5+SHA1 context operations, mainly for legacy TLS/SSLv3 handshake digest behavior.
- **Important symbols/config**:
  - `ossl_md5_sha1_init/update/final` run both hash states in lockstep.
  - `ossl_md5_sha1_ctrl(..., EVP_CTRL_SSL3_MASTER_SECRET, ...)` implements SSLv3-specific finished-hash transform.
  - Uses `padtmp` values `0x36` and `0x5c`; enforces `mslen == 48`.
- **Dependencies**:
  - `prov/md5_sha1.h` (`MD5_SHA1_CTX`)
  - `<openssl/evp.h>` for control command constant
  - MD5/SHA1 low-level APIs + `OPENSSL_cleanse`
- **Integration role**:
  - Compatibility primitive for obsolete protocol flows (SSLv3 client auth hashing per RFC 6101 reference comment).
- **Risks**:
  - Tied to deprecated/insecure digest algorithms and SSLv3 legacy semantics.
  - Control path returns `-2` for unsupported cmd, which callers must handle correctly.
- **Study notes**:
  - Useful to understand historical TLS stack behavior and provider legacy boundaries.
  - Review call graph from EVP/PKEY methods to see where this control path is still reachable.

