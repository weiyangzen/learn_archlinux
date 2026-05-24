# Research: sources/security/openssl/crypto/rc2/rc2_local.h

Source group: `group-026907-54c5790f58ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/rc2/build.info`
- Purpose: Declares RC2 source files and how they are linked into OpenSSL libraries.
- Important symbols/config: `LIBS=../../libcrypto`, `$ALL` list of RC2 `.c` files, `SOURCE[../../libcrypto]=$ALL`, conditional `IF[...] SOURCE[../../providers/liblegacy.a]=$ALL`.
- Dependencies: OpenSSL unified build system variables/conditionals (`$disabled{...}` flags).
- Integration role: Ensures RC2 code is built into `libcrypto`; additionally injects RC2 objects into `liblegacy.a` when deprecated symbols are removed from `libcrypto` but legacy provider/static/shared conditions require direct inclusion.
- Risks: Build-flag combinations can accidentally omit RC2 from expected artifact; legacy/provider behavior depends on precise disabled-flag matrix.
- Study notes: This file is the policy switch for where RC2 symbols live during deprecation transitions.

## `sources/security/openssl/crypto/rc2/rc2_cbc.c`
- Purpose: Implements RC2 block primitive (`RC2_encrypt`, `RC2_decrypt`) and CBC mode wrapper (`RC2_cbc_encrypt`).
- Important symbols/config: `RC2_cbc_encrypt(...)` handles both encrypt/decrypt paths and partial tail bytes; 16-bit word math in `RC2_encrypt/RC2_decrypt`; zeroization of temporaries at end.
- Dependencies: `<openssl/rc2.h>` for `RC2_KEY`/API, `rc2_local.h` for byte-word macros (`c2l`, `c2ln`, `l2c`, `l2cn`), `internal/deprecated.h`.
- Integration role: Core RC2 algorithm implementation used by ECB/CFB/OFB wrappers and any higher-level EVP legacy plumbing.
- Risks: Legacy cipher (cryptographically weak), non-constant-time style operations/table-indexing, pointer/macro-heavy code is fragile for maintenance; CBC routine assumes caller-provided padding discipline.
- Study notes: Round structure uses 3 phases with “mixing” and “mashing” steps; decrypt mirrors encrypt in reverse key order.

## `sources/security/openssl/crypto/rc2/rc2_ecb.c`
- Purpose: Implements single-block ECB transform wrapper over RC2 core.
- Important symbols/config: `RC2_ecb_encrypt(const unsigned char *in, ... , int encrypt)`; loads 8-byte block into two `unsigned long` words, calls `RC2_encrypt` or `RC2_decrypt`.
- Dependencies: `<openssl/rc2.h>`, `rc2_local.h`, `internal/deprecated.h`.
- Integration role: Minimal mode adapter for raw RC2 block operation (mostly for compatibility/legacy APIs).
- Risks: ECB mode leaks patterns and is unsafe for structured plaintext; no IV/padding management.
- Study notes: Useful for understanding block packing/unpacking conventions shared across modes.

## `sources/security/openssl/crypto/rc2/rc2_local.h`
- Purpose: Local macro utilities for endian-aware byte/word conversion used throughout RC2 code.
- Important symbols/config: `c2l`, `c2ln`, `l2c`, `l2cn`; comments note whether pointer increments occur.
- Dependencies: None beyond C types; consumed by RC2 mode/core files.
- Integration role: Centralizes low-level serialization logic so all RC2 paths use consistent block formatting.
- Risks: Macro side effects and pointer mutation semantics are easy to misuse; behavior is tightly coupled to caller assumptions about buffer size/alignment.
- Study notes: `c2ln/l2cn` support non-full-block tails; this is key to CBC tail handling in legacy API behavior.

## `sources/security/openssl/crypto/rc2/rc2_skey.c`
- Purpose: Implements RC2 key schedule setup (`RC2_set_key`) including effective-key-bits reduction variant.
- Important symbols/config: `key_table[256]` permutation table; `RC2_set_key(RC2_KEY *key, int len, const unsigned char *data, int bits)` clamps `len<=128`, `bits` into `(0,1024]` defaulting to `1024`.
- Dependencies: `<openssl/rc2.h>`, `rc2_local.h`, `internal/deprecated.h`; optional MSVC ARM pragma optimization controls.
- Integration role: Produces `key->data[64]` expanded schedule consumed by encrypt/decrypt primitives.
- Risks: Supports legacy reduced effective key size behavior (interop-critical but security-weak by modern standards); incorrect `bits` expectations can cause compatibility bugs.
- Study notes: Schedule process is: copy key bytes -> expand to 128 bytes via `key_table` -> reduce by effective bits -> repack into 16-bit words in reverse fill order.

## `sources/security/openssl/crypto/rc2/rc2cfb64.c`
- Purpose: Implements RC2 CFB-64 stream-style mode (`RC2_cfb64_encrypt`) for encrypt/decrypt with byte-granular progress.
- Important symbols/config: `*num` tracks offset in current 8-byte keystream block; updates `ivec` in-place; encrypt/decrypt branches differ in feedback assignment.
- Dependencies: RC2 core (`RC2_encrypt`), `<openssl/rc2.h>`, `rc2_local.h`, `internal/deprecated.h`.
- Integration role: Legacy mode adapter used where CFB semantics are required without block padding.
- Risks: Stateful API (`ivec` + `num`) is error-prone across call boundaries; reuse/mismanagement of IV state breaks security and interoperability.
- Study notes: Both directions use block encryption for keystream generation (standard CFB property).

## `sources/security/openssl/crypto/rc2/rc2ofb64.c`
- Purpose: Implements RC2 OFB-64 mode (`RC2_ofb64_encrypt`) as symmetric stream transform.
- Important symbols/config: Uses `*num` byte position, local 8-byte `d` keystream buffer, `save` flag to decide when to write updated state back to `ivec`.
- Dependencies: RC2 core (`RC2_encrypt`), `<openssl/rc2.h>`, `rc2_local.h`, `internal/deprecated.h`.
- Integration role: Legacy OFB mode support for RC2 in compatibility code paths.
- Risks: Same statefulness pitfalls as CFB (`ivec`/`num` continuity required); OFB bit-flip malleability and no integrity protection.
- Study notes: OFB encrypt/decrypt are identical XOR operations; only keystream generation/state progression matters.

