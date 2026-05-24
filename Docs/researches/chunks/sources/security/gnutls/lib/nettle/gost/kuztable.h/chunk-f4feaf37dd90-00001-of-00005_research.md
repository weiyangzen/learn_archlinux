## Chunk Notes — `sources/security/gnutls/lib/nettle/gost/kuztable.h` (partial: bytes `0-262144`)

### Purpose
This chunk is a **data-only header** for the GOST/Kuznyechik implementation in nettle (vendored under GnuTLS).  
It defines precomputed lookup tables used to speed up core cipher operations.

### Important symbols and visible configuration
- `static const uint8_t pi[256]`  
  - 256-byte S-box table (nonlinear substitution).
- `static const uint8_t pi_inv[256]`  
  - inverse S-box table for decryption/inverse transforms.
- `static const uint8_t kuz_key_table[32][16]`  
  - 32 blocks of 16-byte constants, consistent with Kuznyechik key-schedule round constants (`C1..C32` style data).
- `static const uint8_t kuz_table[16][256 * 16]`  
  - very large precomputed transform table(s), likely fused round-transform data for faster block processing.
- Type dependency: `uint8_t` (so this header relies on an upstream `stdint.h` include path in the compilation unit).

No runtime/config macros are visible in this chunk; it is static constant data.

### Dependencies and integration role
- This header is meant to be **included by Kuznyechik implementation code** (likely nearby `.c` sources in the same `gost` subtree).
- It provides low-level constants shared by encryption/decryption and key schedule logic.
- `static const` implies each including translation unit gets internal-linkage copies unless inclusion is controlled to a single TU.

### Risks / maintenance concerns
- **Table integrity risk**: any single-byte error breaks correctness; values should be generated/verified from canonical specs.
- **Side-channel risk**: table-driven ciphers can leak via cache timing on some platforms if used in sensitive contexts without mitigations.
- **Binary size / cache pressure**: `kuz_table` is large and can impact instruction/data locality.
- **Duplication risk**: if included in multiple TUs, `static const` can duplicate storage.
- This chunk ends mid-table (`kuz_table`), so full structural closure cannot be validated from this piece alone.

### Study notes / next checks
- Verify `pi`/`pi_inv`/key constants against official Kuznyechik constants (e.g., RFC 7801 / GOST references).
- Confirm where `kuztable.h` is included and whether inclusion is restricted to one TU.
- Inspect consumer code to see whether `kuz_table` is used for encryption only or both directions, and whether constant-time alternatives exist.
- In later chunks, confirm full `kuz_table` dimensions and array termination match declarations.
