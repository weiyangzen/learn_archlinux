# Research: sources/security/openssl/crypto/md2/md2_dgst.c

Source group: `group-026883-6f383473a9ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/md2/build.info`
- **Purpose:** Declares MD2 source inclusion in OpenSSL build targets.
- **Important symbols/configuration:**
  - `LIBS=../../libcrypto`
  - `SOURCE[../../libcrypto]=md2_dgst.c md2_one.c`
  - Conditional block: when `deprecated-3.0` is **not** disabled and `module/shared` are disabled, MD2 objects are also added to `../../providers/liblegacy.a`.
- **Dependencies:** OpenSSL build system conditionals (`$disabled{...}` flags) and provider/archive target layout.
- **Integration role:** Ensures MD2 code is available both in `libcrypto` and, for certain static/non-module builds, in `liblegacy.a` so legacy digest symbols remain linkable.
- **Risks:** Build-flag combinations can accidentally exclude MD2 from expected artifacts; legacy/static provider linkage behavior is easy to misread.
- **Study notes:** Track this file together with global provider/deprecation policy to understand when MD2 is surfaced via legacy provider vs core crypto library.

### `sources/security/openssl/crypto/md2/md2_dgst.c`
- **Purpose:** Core MD2 algorithm implementation (RFC1319-style) for init/update/final and block transform.
- **Important symbols/configuration:**
  - Static substitution table `S[256]` (algorithm constant).
  - `MD2_options()`, `MD2_Init()`, `MD2_Update()`, `MD2_Final()`.
  - Internal worker `md2_block()` performs state/checksum update and 18-round mixing.
  - Uses `OPENSSL_cleanse` on temporary state and final context.
- **Dependencies:**
  - `internal/deprecated.h` (API deprecated externally but retained internally).
  - `<openssl/md2.h>` for `MD2_CTX`, `MD2_INT`, constants like `MD2_BLOCK`.
  - `<openssl/crypto.h>` for cleansing.
- **Integration role:** Supplies low-level digest primitives that higher-level one-shot wrapper (`MD2()`) and legacy exposure depend on.
- **Risks:**
  - MD2 is cryptographically obsolete/insecure for modern security use.
  - Uses legacy C patterns (`register`, manual buffer handling), so maintenance/readability risk is higher.
  - One-shot consumers must respect deprecated status and migration paths.
- **Study notes:** Focus on data flow in `MD2_Update` buffering and `MD2_Final` padding+checksum-finalization; those are critical for correctness and interoperability.

### `sources/security/openssl/crypto/md2/md2_one.c`
- **Purpose:** One-shot convenience wrapper `MD2()` around init/update/final lifecycle.
- **Important symbols/configuration:**
  - `unsigned char *MD2(const unsigned char *d, size_t n, unsigned char *md)`.
  - Uses static fallback buffer `m[MD2_DIGEST_LENGTH]` when caller passes `md == NULL`.
  - `#ifndef CHARSET_EBCDIC` fast path; EBCDIC path converts chunks via `ebcdic2ascii`.
  - Final `OPENSSL_cleanse(&c, sizeof(c))`.
- **Dependencies:**
  - `internal/cryptlib.h` for EBCDIC conversion macro/function path.
  - `<openssl/md2.h>` and low-level MD2 functions from `md2_dgst.c`.
- **Integration role:** Public-style ergonomic entry point for legacy callers; wraps stateful API.
- **Risks:**
  - Static internal output buffer is not thread-safe/reentrant if `md == NULL`.
  - Continues exposure of deprecated algorithm through easy-to-call API.
- **Study notes:** Verify call sites for `md == NULL` usage and concurrency assumptions; prefer explicit caller-provided output buffers in multithreaded code.

