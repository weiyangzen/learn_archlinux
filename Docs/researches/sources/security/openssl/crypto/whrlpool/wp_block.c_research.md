# Research: sources/security/openssl/crypto/whrlpool/wp_block.c

Source group: `group-026937-15a9b8aac53a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/whrlpool/build.info`
- **Purpose**: OpenSSL build recipe for Whirlpool sources, selecting C vs arch-specific assembly and wiring objects into `libcrypto` (and sometimes `liblegacy.a`).
- **Important symbols/config**
  - `LIBS=../../libcrypto`
  - `$WPASM` defaults to `wp_block.c`; may switch to `wp-mmx.S`/`wp-x86_64.s` based on `asm` enablement and `target{asm_arch}`.
  - `$WPDEF_*` sets `WHIRLPOOL_ASM` for asm-enabled variants.
  - `SOURCE[../../libcrypto]=wp_dgst.c $WPASM`, `DEFINE[../../libcrypto]=$WPDEF`.
  - Conditional legacy export path: when deprecated 3.0 symbols are kept out of shared/module exports, same sources are added to `../../providers/liblegacy.a`.
  - Asm generation: `wp-mmx.S` from `asm/wp-mmx.pl` (depends on `../perlasm/x86asm.pl`), `wp-x86_64.s` from `asm/wp-x86_64.pl`.
- **Dependencies**: OpenSSL build system conditionals (`$disabled`, `$config`, `$target`) and perlasm scripts.
- **Integration role**: Central switchboard deciding which Whirlpool block implementation gets compiled and where symbols are available.
- **Risks**
  - Build/packaging regressions if asm arch mapping or conditional export logic drifts.
  - Legacy-provider condition is subtle and easy to break during deprecation cleanup.
- **Study notes**
  - Verify actual `asm_arch` values used by current targets.
  - Cross-check generated asm symbol names match `whirlpool_block` linkage expectations.

## `sources/security/openssl/crypto/whrlpool/wp_block.c`
- **Purpose**: Low-level Whirlpool compression function implementation (`whirlpool_block`) over one or more 512-bit blocks.
- **Important symbols/config**
  - `ROUNDS=10`.
  - Architecture/ABI tuning macros: `STRICT_ALIGNMENT`, `ROTATE`, `SMALL_REGISTER_BANK`, `GO_FOR_MMX`, `WHIRLPOOL_ASM`, `OPENSSL_SMALL_FOOTPRINT`.
  - Core lookup-table machinery via `C0..C7` macros and static `Cx` table + round constants `RC`.
  - `whirlpool_block(WHIRLPOOL_CTX *ctx, const void *inp, size_t n)` processes `n` full blocks and updates `ctx->H`.
- **Dependencies**
  - `internal/deprecated.h`, `internal/cryptlib.h`, `wp_local.h`, `string.h`.
  - Uses `OPENSSL_ia32cap_P` for runtime MMX dispatch on 32-bit x86.
- **Integration role**: Performance-critical primitive called by higher-level update/final logic in `wp_dgst.c`.
- **Risks**
  - Heavy macro indirection and arch-specific branches are hard to audit/modify safely.
  - Alignment/aliasing assumptions (`u64_a1`, `u64_aX`) are compiler-sensitive.
  - Large static table and dual code paths (`SMALL_FOOTPRINT` vs full) increase maintenance/test matrix.
- **Study notes**
  - Read alongside Whirlpool spec and trace one round (`K`, `S`, `L*` transforms) to confirm mental model.
  - Compare C path with generated asm paths for behavior parity.
  - Validate endianness/unaligned-load behavior on non-x86 targets.

## `sources/security/openssl/crypto/whrlpool/wp_dgst.c`
- **Purpose**: Public/deprecated Whirlpool digest API layer: init, update (byte/bit), final padding/length encoding, and one-shot helper.
- **Important symbols/config**
  - API functions: `WHIRLPOOL_Init`, `WHIRLPOOL_Update`, `WHIRLPOOL_BitUpdate`, `WHIRLPOOL_Final`, `WHIRLPOOL`.
  - `WHIRLPOOL_Update` chunks very large inputs before forwarding to bit-update path.
  - `WHIRLPOOL_BitUpdate` maintains 256-bit bit counter (`c->bitlen[]`) and supports non-byte-aligned input.
  - `WHIRLPOOL_Final` applies `0x80` bit padding, appends big-endian bit length, emits digest, cleanses context.
  - One-shot `WHIRLPOOL()` uses static fallback buffer `m` if caller passes `md == NULL`.
- **Dependencies**
  - `internal/deprecated.h`, `openssl/crypto.h` (`OPENSSL_cleanse`), `wp_local.h`, `string.h`.
  - Calls `whirlpool_block`.
- **Integration role**: Stateful EVP-adjacent low-level implementation boundary between caller-facing Whirlpool API and compression primitive.
- **Risks**
  - Bit-level update logic is complex (`bitoff/bitrem/inpgap`, `goto reconsider`) and bug-prone for edge cases.
  - Static output buffer in one-shot helper is not thread-safe/reentrant when `md == NULL`.
  - Deprecated low-level API status implies long-term removal/compatibility pressure.
- **Study notes**
  - Test vectors should include non-byte-aligned lengths and boundary cases around block/padding transitions.
  - Confirm overflow behavior of `bitlen` increment across platforms with varying `size_t`.

## `sources/security/openssl/crypto/whrlpool/wp_local.h`
- **Purpose**: Internal Whirlpool-local header exposing the block primitive to sibling C files.
- **Important symbols/config**
  - Include guard: `OSSL_LIBCRYPTO_WHRLPOOL_WP_LOCAL_H`.
  - Includes `<openssl/whrlpool.h>` for `WHIRLPOOL_CTX`.
  - Declares `void whirlpool_block(WHIRLPOOL_CTX *, const void *, size_t);`.
- **Dependencies**: Public Whirlpool header for context/type definitions.
- **Integration role**: Minimal internal contract between `wp_dgst.c` and `wp_block.c`.
- **Risks**
  - Very low; main risk is signature drift if implementation changes without header sync.
- **Study notes**
  - Keep this header narrow; avoid leaking extra internals to reduce coupling.

