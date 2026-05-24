# Research: sources/gaming/wine/libs/tomcrypt/src/misc/burn_stack.c

Source group: `group-020215-604b4f9e8e34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/misc/adler32.c`
- **Purpose:** Incremental Adler-32 checksum implementation (`init`/`update`/`finish`/`test`) gated by `#ifdef LTC_ADLER32`.
- **Important symbols/config:**
  - `_adler32_base = 65521` (largest 16-bit prime used by Adler-32).
  - `adler32_state.s[0]` (`s1`) starts at `1`, `s[1]` (`s2`) starts at `0`.
  - `adler32_finish` supports truncated output via `size` and switch fallthrough.
- **Dependencies:** `tomcrypt.h`, `LTC_ARGCHKVD`, `compare_testvector`, `strlen`, `CRYPT_*` status codes.
- **Integration role:** Utility checksum API in LibTomCrypt misc layer; usable in streaming contexts.
- **Risks/edge cases:**
  - `update` rejects `input == NULL` even when `length == 0`; stricter than some APIs.
  - Mod reduction is periodic; correctness relies on bounded chunk processing logic.
  - `finish` byte order is fixed and truncation semantics may surprise callers expecting little-endian output.
- **Study notes:** Unrolled 8-byte loop is for speed; stored state is 16-bit limbs but accumulated in `unsigned long`.

### `sources/gaming/wine/libs/tomcrypt/src/misc/burn_stack.c`
- **Purpose:** Overwrite stack memory recursively to reduce residual sensitive data.
- **Important symbols/config:** `burn_stack(unsigned long len)` uses 32-byte local buffer and recurses until `len` consumed.
- **Dependencies:** `zeromem()` from misc utilities, `tomcrypt.h`.
- **Integration role:** Cleanup helper likely used after sensitive operations.
- **Risks/edge cases:**
  - Recursive strategy can itself consume stack; large `len` could deepen recursion.
  - Effectiveness depends on compiler behavior and call optimization settings.
- **Study notes:** Simple pattern: burn fixed chunk repeatedly instead of variable-size local array.

### `sources/gaming/wine/libs/tomcrypt/src/misc/crc32.c`
- **Purpose:** Incremental CRC-32 implementation with precomputed lookup table and self-test.
- **Important symbols/config:**
  - Guarded by `#ifdef LTC_CRC32`.
  - `_CRC32_NEGL = 0xffffffffUL` used for init/final xor.
  - Endianness-dependent macros `CRC32_INDEX` / `CRC32_SHIFTED`; compile-time `#error` if endianness unknown.
  - `crc32_m_tab[256]` has separate little/big-endian tables.
- **Dependencies:** `tomcrypt.h`, endianness defines (`ENDIAN_LITTLE`/`ENDIAN_BIG`), `LTC_ARGCHKVD`, `compare_testvector`.
- **Integration role:** Fast table-driven checksum utility in misc layer, exposed as stateful streaming API.
- **Risks/edge cases:**
  - Build breaks if platform endianness macros are not set correctly.
  - `finish` truncates to max 4 bytes and emits bytes via object representation indexing; caller must match expected ordering.
- **Study notes:** Core recurrence is standard table-driven CRC update: table lookup XOR shifted CRC per input byte.

### `sources/gaming/wine/libs/tomcrypt/src/misc/mem_neq.c`
- **Purpose:** Constant-time equality check primitive (returns `0` if equal, `1` if not equal).
- **Important symbols/config:** `ret |= *pa ^ *pb` across all bytes, then bit-folding to canonical `0/1`.
- **Dependencies:** `tomcrypt.h`, `LTC_ARGCHK`.
- **Integration role:** Side-channel-resistant compare for cryptographic outputs (MACs, signatures, derived keys).
- **Risks/edge cases:**
  - Constant-time intent is source-level; final timing properties still depend on compiler/architecture.
  - Only supports equal-length comparisons (`len` provided externally).
- **Study notes:** Unlike `memcmp`, this does not reveal ordering or first-difference position.

### `sources/gaming/wine/libs/tomcrypt/src/misc/pk_get_oid.c`
- **Purpose:** Map public-key algorithm IDs to ASN.1 OIDs.
- **Important symbols/config:**
  - Guarded by `#ifdef LTC_DER`.
  - Static OID constants for RSA (`1.2.840.113549.1.1.1`) and DSA (`1.2.840.10040.4.1`).
  - `pk_get_oid(int pk, oid_st *st)` handles `PKA_RSA`, `PKA_DSA`; else `CRYPT_INVALID_ARG`.
- **Dependencies:** `tomcrypt.h`, `oid_st`, `XMEMCPY`, `PKA_*`, `CRYPT_*`.
- **Integration role:** DER/ASN.1 encoding support for key algorithm identifiers.
- **Risks/edge cases:**
  - No null-check on `st` in this function; relies on caller discipline.
  - Limited algorithm coverage (only RSA/DSA in this unit).
- **Study notes:** Straight lookup/copy helper; extensibility point for more PK algorithm OIDs.

### `sources/gaming/wine/libs/tomcrypt/src/misc/zeromem.c`
- **Purpose:** Explicitly zero memory, including sensitive material.
- **Important symbols/config:** `zeromem(volatile void *out, size_t outlen)` writes byte-by-byte through volatile pointer.
- **Dependencies:** `tomcrypt.h`, `LTC_ARGCHKVD`.
- **Integration role:** Base sanitization primitive used by other cleanup helpers (e.g., `burn_stack`).
- **Risks/edge cases:**
  - Byte loop is simple and portable but may be slower than optimized secure memset primitives.
  - Volatile helps prevent optimization removal, but guarantees are toolchain-dependent.
- **Study notes:** This is the project’s internal secure-clear fallback rather than libc `memset`.

