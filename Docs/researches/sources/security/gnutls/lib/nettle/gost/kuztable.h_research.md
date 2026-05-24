# Research: sources/security/gnutls/lib/nettle/gost/kuztable.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnutls/lib/nettle/gost/kuztable.h`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnutls/lib/nettle/gost/kuztable.h/chunk-f4feaf37dd90-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/gnutls/lib/nettle/gost/kuztable.h/chunk-f4feaf37dd90-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/gnutls/lib/nettle/gost/kuztable.h/chunk-f4feaf37dd90-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/gnutls/lib/nettle/gost/kuztable.h/chunk-f4feaf37dd90-00004-of-00005_research.md` |
| 5 | 1048576-1227576 | `Docs/researches/chunks/sources/security/gnutls/lib/nettle/gost/kuztable.h/chunk-f4feaf37dd90-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f4feaf37dd90-00001-of-00005`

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

### Chunk 2: `chunk-f4feaf37dd90-00002-of-00005`

### `sources/security/gnutls/lib/nettle/gost/kuztable.h` (CHUNK `chunk-f4feaf37dd90-00002-of-00005`)

- **Purpose:** This chunk is table data, not control logic. It appears to hold precomputed byte lookup constants for the GOST Kuznyechik implementation (from filename/path context), likely for fast round transforms.

- **Important symbols/structure visible here:**
  - Tail of a large forward table section with row markers like `/* 11 */` … `/* 15 */`.
  - Start of inverse table declaration:  
    `static const uint8_t kuz_table_inv[16][256 * 16] = { ... }`
  - Each subtable is `4096` bytes (`256 * 16`), and there are `16` subtables.

- **Dependencies/configuration:** Uses `uint8_t` and static compile-time constants only. No runtime configuration or macros are visible in this chunk.

- **Integration role:** These tables are consumed by nearby cipher routines in the nettle GOST codepath to accelerate encryption/decryption (forward + inverse transforms) without recalculating per-byte/per-round mix operations.

- **Risks:**
  - Any byte corruption/edit silently breaks correctness and interoperability.
  - Forward/inverse table mismatch risk if regenerated/edited inconsistently.
  - Potential side-channel exposure if table indices are secret-dependent and executed on shared-cache systems.

- **Study notes:**
  - Treat as generated/reference data; avoid hand edits.
  - Confirm provenance/regeneration method elsewhere in repo.
  - Validate against known Kuznyechik test vectors and check callsites for constant-time expectations.

### Chunk 3: `chunk-f4feaf37dd90-00003-of-00005`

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

### Chunk 4: `chunk-f4feaf37dd90-00004-of-00005`

### CHUNK Notes — `sources/security/gnutls/lib/nettle/gost/kuztable.h` (bytes `786432-1048576`)

**Purpose**
- This chunk is almost entirely precomputed lookup-table data for the GOST Kuznyechik cipher.
- It includes the tail of one large table block and the start of:
  - `static const uint8_t kuz_table_inv_LS[16][256 * 16]`
- The data appears to encode fused transform results (likely byte-substitution + linear transform) to speed encryption/decryption rounds.

**Important symbols / structure**
- `kuz_table_inv_LS[16][256 * 16]`
  - 16 position-specific subtables (`/* 0 */`, `/* 1 */`, ...).
  - Each subtable stores `256 * 16` bytes, suggesting each byte input maps to a full 16-byte contribution vector.
- The preceding table fragment (ending around `/* 15 */`) indicates a matching forward-direction table exists in the same file (name not visible in this chunk).

**Dependencies**
- Uses `uint8_t` (so depends on fixed-width integer types being available from standard headers in the including unit).
- No runtime dependencies; this is static read-only data.

**Integration role**
- This header is part of Nettle’s GOST/Kuznyechik implementation under GnuTLS sources.
- Cipher round code likely indexes these tables with state bytes and XORs 16-byte vectors to compute round transforms quickly.
- The inverse table is expected to be used by decryption (or inverse round flow).

**Risks / caveats**
- Table lookups indexed by secret-dependent bytes can create cache-timing side-channel exposure on some platforms.
- Large table footprint increases binary/data-cache pressure.
- Byte ordering/layout is correctness-critical; accidental edits will silently break cryptographic behavior.
- If included in multiple translation units, `static const` tables may be duplicated in output size.

**Study notes**
- Treat this data as generated artifacts, not hand-maintained logic.
- For deeper understanding, inspect the consumer code that:
  - picks one of 16 subtables by byte position,
  - indexes by byte value,
  - XOR-combines 16-byte slices into state.
- Verify forward/inverse table behavior against Kuznyechik known-answer tests when auditing changes.

### Chunk 5: `chunk-f4feaf37dd90-00005-of-00005`

### `sources/security/gnutls/lib/nettle/gost/kuztable.h` (CHUNK `...00005-of-00005`)

**Purpose**
- This chunk is a **large precomputed constant table** for the GOST/Kuznyechik implementation (no executable logic shown).
- It appears to be the tail of the table data, with indexed sub-block markers like `/* 9 */` through `/* 15 */`.

**Important symbols/configuration observed**
- Only raw hex byte arrays are visible in this slice.
- Subtable separators/comments (`/* 9 */`, `/* 10 */`, …, `/* 15 */`) suggest multiple fixed-index lookup tables.
- Repeated runs of `0x00` and structured block lengths indicate fixed-size table entries/layout.
- In this chunk view, there are **no functions/macros/type declarations** visible (likely defined earlier in the file).

**Dependencies**
- Data-only dependency: requires C array/type declarations from earlier in the header.
- Functional dependency: consumed by Kuznyechik round/transform code elsewhere in the GOST/nettle implementation.
- Build/runtime dependency is mostly on compiler/linker handling of large static constants.

**Integration role**
- Serves as a lookup backbone for cipher transforms (likely substitution/linear-composition acceleration).
- This file is effectively a shared constants module used by encryption/decryption routines.

**Risks**
- **High fragility**: a single-byte change can silently break correctness.
- **Audit difficulty**: manual review of giant literal arrays is error-prone.
- **Side-channel concern** (general for table-driven crypto): if secret-dependent indexing is used in consumers, cache-timing leakage risk exists.
- **Portability risk** if consuming code assumes specific layout/endianness without explicit guarantees.

**Study notes**
- Confirm exact array declaration/dimensions in the beginning of `kuztable.h`.
- Trace all consumers to verify how indices map to cipher steps.
- Validate against official Kuznyechik/KAT vectors after any change.
- Prefer regenerating tables from a deterministic generator/spec mapping (if available) rather than hand-editing literals.
