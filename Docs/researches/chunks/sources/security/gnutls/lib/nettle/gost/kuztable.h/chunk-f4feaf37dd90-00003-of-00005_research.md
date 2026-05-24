### Chunk Research Notes: `sources/security/gnutls/lib/nettle/gost/kuztable.h` (chunk `524288-786432`)

**Scope in this chunk**
- This byte range is inside `kuz_table_inv[16][256 * 16]` (the inverse precomputed table set).
- It spans the tail of index block `/* 4 */`, then full/partial blocks `/* 5 */` through `/* 14 */`, and starts into `/* 15 */` territory later.
- Content is raw precomputed `uint8_t` constants only; no logic in this chunk.

**Purpose**
- Provides lookup-table material for fast Kuznyechik inverse round transforms.
- Each `kuz_table_inv[i]` block encodes 256 entries of 16 bytes (4096 bytes per `i`), allowing byte-wise lookup plus XOR accumulation instead of computing inverse `S`/`L` algebra at runtime.

**Important symbols/configuration**
- Parent symbol: `static const uint8_t kuz_table_inv[16][256 * 16]`.
- Structure pattern visible in chunk:
  - comment markers `/* n */` for lane/index `n` in `[0..15]`.
  - long flat byte arrays where entry offset is `byte_value * 16`.
- Relevant compile-time sizing:
  - `16` lane tables × `256 * 16` bytes each = large static ROM footprint.
- Neighbor symbols in same file (context): `pi`, `pi_inv`, `kuz_key_table`, `kuz_table`, `kuz_table_inv_LS`.

**Dependencies**
- Consumed by `kuznyechik.c` inverse path via indexed loads and XOR chaining:
  - `memcpy(a, &kuz_table_inv[0][b[0] * 16], 16);`
  - repeated `memxor` with `kuz_table_inv[1..15][b[i] * 16]`.
- Depends on block-size convention `KUZNYECHIK_BLOCK_SIZE == 16` and deterministic table generation correctness.
- No external runtime dependencies in this chunk itself (data-only).

**Integration role**
- This chunk is a central data slab for decryption/inverse round acceleration in GOST Kuznyechik.
- The table enables constant-shape access patterns per byte position/lane and integrates with `memcpy`/`memxor`-based round composition in the cipher core.
- Works alongside forward table (`kuz_table`) and inverse-LS table (`kuz_table_inv_LS`) for different round/decryption formulations.

**Risks / maintenance concerns**
- **Silent corruption risk**: any single-byte edit breaks cryptographic correctness and may be hard to detect without vectors.
- **Auditability risk**: giant literal tables are difficult to review manually; provenance/regeneration script is essential.
- **Portability/size risk**: large `.rodata` footprint may matter on constrained targets.
- **Side-channel note**: table lookups are data-dependent memory accesses; timing/cache leakage considerations apply on some threat models.
- **Chunk-local limitation**: this fragment lacks generation comments; cannot verify derivation method from chunk alone.

**Study notes**
- Treat as generated artifact, not hand-edited code.
- For validation, pair with known-answer tests in Kuznyechik encrypt/decrypt paths.
- If refactoring, preserve exact indexing contract `table[lane][byte*16 + j]` used by `kuznyechik.c`.
- Good next inspection points: `kuznyechik.c` functions around lines ~90–156 where `kuz_table_inv` and `kuz_table_inv_LS` are consumed.
