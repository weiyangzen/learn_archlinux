# Research: sources/security/openssl/crypto/mdc2/mdc2_one.c

Source group: `group-026887-c202483a26e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/mdc2/build.info`
**Purpose**
- Declares how MDC2 sources are compiled into OpenSSL libraries.

**Important symbols/configuration**
- `LIBS=../../libcrypto`
- `SOURCE[../../libcrypto]=mdc2dgst.c mdc2_one.c`
- Conditional add to legacy provider archive:
  - `SOURCE[../../providers/liblegacy.a]=mdc2dgst.c mdc2_one.c`
  - Guard: `disabled{'deprecated-3.0'} && !disabled{module} && !disabled{shared}`

**Dependencies**
- OpenSSL build-system conditionals (`IF[...]`, `disabled{...}` flags).
- `liblegacy.a` packaging path under providers.

**Integration role**
- Normal case: MDC2 lives in `libcrypto`.
- Deprecated-symbols-removed case: explicitly pulls MDC2 objects into `liblegacy.a` so legacy provider can still contain/use them even if not exported from `libcrypto`.

**Risks**
- Build-flag-sensitive behavior can be easy to misread; MDC2 presence differs by config.
- Misconfiguration could cause missing MDC2 symbols in legacy/provider builds.

**Study notes**
- This file is the policy switch for where MDC2 code is linked, not algorithm logic itself.

---

### `sources/security/openssl/crypto/mdc2/mdc2_one.c`
**Purpose**
- Implements one-shot MDC2 digest helper: `MDC2(const unsigned char *d, size_t n, unsigned char *md)`.

**Important symbols/configuration**
- `MDC2_CTX c;`
- Static fallback output buffer: `static unsigned char m[MDC2_DIGEST_LENGTH];`
- Call chain: `MDC2_Init` → `MDC2_Update` → `MDC2_Final`
- Security cleanup: `OPENSSL_cleanse(&c, sizeof(c));`

**Dependencies**
- Internal deprecation header: `"internal/deprecated.h"`
- Internal crypto utilities: `"internal/cryptlib.h"` (for cleanse)
- Public MDC2 API: `<openssl/mdc2.h>`

**Integration role**
- Convenience wrapper over streaming API; used when caller wants digest in one call.
- Exposes classic OpenSSL pattern where `md == NULL` uses internal static storage.

**Risks**
- Static return buffer when `md == NULL` is not thread-safe/reentrant.
- Function assumes input pointers are valid; no defensive null checking for `d` when `n > 0`.
- MDC2 is legacy/obsolete class crypto; continued use is mainly compatibility.

**Study notes**
- Good entry point to understand high-level MDC2 API lifecycle and context cleansing expectations.

---

### `sources/security/openssl/crypto/mdc2/mdc2dgst.c`
**Purpose**
- Implements streaming MDC2 core: init, incremental update, finalization, and block transform.

**Important symbols/configuration**
- Public functions:
  - `int MDC2_Init(MDC2_CTX *c)`
  - `int MDC2_Update(MDC2_CTX *c, const unsigned char *in, size_t len)`
  - `int MDC2_Final(unsigned char *md, MDC2_CTX *c)`
- Internal worker: `static void mdc2_body(...)`
- Byte/word conversion macros:
  - `c2l` (bytes → `DES_LONG`)
  - `l2c` (`DES_LONG` → bytes)
- Context fields used: `num`, `pad_type`, `h`, `hh`, `data`
- Initialization constants:
  - `h` filled with `0x52`
  - `hh` filled with `0x25`
- DES-based transform path:
  - `DES_set_odd_parity`
  - `DES_set_key_unchecked`
  - `DES_encrypt1`

**Dependencies**
- C runtime: `<stdlib.h>`, `<string.h>`
- OpenSSL DES and MDC2 headers: `<openssl/des.h>`, `<openssl/mdc2.h>`
- OpenSSL crypto base header: `<openssl/crypto.h>`

**Integration role**
- Core MDC2 implementation used by both one-shot helper and any streaming callers.
- Produces 16-byte digest by concatenating `h` and `hh` blocks in `MDC2_Final`.

**Risks**
- Uses DES internals and unchecked key setup; strictly legacy cryptographic design.
- Padding behavior depends on mutable `pad_type`; nonstandard value handling is implicit.
- No runtime hardening around caller misuse (null pointers/context corruption).
- File comment says “MD2 low level APIs” though this is MDC2 code (likely copy/paste), which can mislead maintainers.

**Study notes**
- Algorithm structure is dual-state (`h`/`hh`) with per-block DES encryptions and XOR recombination.
- `MDC2_Update` buffering logic is standard: fill partial block, process aligned blocks, retain remainder.
- `MDC2_Final` applies optional `0x80` start padding only when `pad_type == 2`, otherwise zero-padding path.

