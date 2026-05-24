# Research: sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt/chunk-a36a7bd830ab-00001-of-00002_research.md` |
| 2 | 262144-383617 | `Docs/researches/chunks/sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt/chunk-a36a7bd830ab-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a36a7bd830ab-00001-of-00002`

## CHUNK Notes: `sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt` (chunk 1 of 2)

- **Purpose:** Data-only test vector file for OpenSSL BN modular multiplication validation. Header states invariant: `A * B = ModMul (mod M)` and `0 <= ModMul < M`.
- **Key symbols/format:**
  - `Title = ModMul tests`
  - Repeating triplets: `ModMul = <hex>`, `A = <hex or -hex>`, `B = <hex or -hex>`, `M = <hex>`.
  - Hex values are unprefixed (`0x` not used); negative operands are encoded with a leading `-`.
- **Configuration characteristics:**
  - Large-volume corpus with varied operand sizes and signs.
  - Long runs reuse one modulus `M` for many vectors, then switch to another modulus block (seen at least for moduli starting `c462...`, `8e2b...`, `b18a...`), likely to stress behavior under fixed-modulus workloads.
- **Dependencies:** Consumed by the OpenSSL BN test harness in recipe area `10-test_bn_data`; relies on parser support for key/value records and signed hex integers.
- **Integration role:** Feeds deterministic regression tests for bigint arithmetic internals (`BN_mod_mul`-style paths), including sign handling, normalization, and reduction correctness.
- **Risks if edited:**
  - Any typo in hex digits or sign flips silently invalidates expected results.
  - Record ordering/format deviations can break parser ingestion.
  - Chunk is partial; cross-record integrity must be checked against chunk 2 before making conclusions about file completeness.
- **Study notes:**
  - Good target for parser/loader robustness checks (negative inputs, very large operands, repeated modulus blocks).
  - Useful for tracing failures: each case is self-contained and can be replayed as `(A, B, M) -> ModMul`.

### Chunk 2: `chunk-a36a7bd830ab-00002-of-00002`

## CHUNK: `sources/security/openssl/test/recipes/10-test_bn_data/bnmod.txt` (chunk-a36a7bd830ab-00002-of-00002)

**Purpose**
- Data-only test vector corpus for OpenSSL `BN_*` modular arithmetic tests.
- This chunk is the latter half: tail of large `ModMul` vectors, then full `ModSqr`, `ModExp`, and `ModSqrt` sections with regression/edge-case coverage.

**Important symbols / configuration**
- `Title = ...` switches active test mode (`ModSqr tests`, `ModExp tests`, `ModSqrt`).
- `ModMul`, `ModSqr`, `ModExp`, `ModSqrt` are expected outputs.
- Inputs vary by mode:
- `A`, `B`, `M` for modular multiply.
- `A`, `M` for modular square.
- `A`, `E`, `M` for modular exponentiation.
- `A`, `P` for modular square root (`P` prime in positive cases).
- Negative operands appear with leading `-` and must be interpreted modulo `M`/`P`.
- `ModSqrt = -1` is used as an expected failure sentinel for negative tests.

**Dependencies**
- Consumed by OpenSSL BN test harness in recipe `10-test_bn_data` (parser-driven vector execution).
- Depends on parser support for:
- Big hex integers.
- Signed values.
- Section switching via `Title`.
- Very large operands (up to 4096-bit moduli in this chunk).

**Integration role**
- Verifies correctness and normalization (`0 <= result < modulus`) across BN modular ops.
- Exercises generic and optimized Montgomery exponentiation code paths, including architecture-sensitive paths.
- Encodes known regressions directly in fixtures (carry propagation, Montgomery reduction edge case, historical sqrt loop issue).

**Notable risk/edge coverage in this chunk**
- Explicit regression anchors:
- `https://github.com/openssl/openssl/issues/15587` in `ModSqr`.
- Carry propagation bug in `sqr8x_reduction` in `ModExp`.
- Edge case around “almost reduction” (refers to ePrint 2011/239).
- Constant-time precomputation scatter/gather coverage using crafted values with Montgomery representation `1`.
- Bitwidth sweep for `ModExp` (512, 1024, 1025, 1088, 1472, 1536, 2048, 3072, 4096) to hit both word-aligned and non-aligned paths.
- Semantic corner cases:
- `E = 0` (`A^0 mod M`) and paired `A = 0` cases.
- `ModExp = 00` vectors with maximal exponents.
- `ModSqrt` positive and negative cases, including an “infinite loop with unfixed implementation” guard.

**Study notes**
- Invariants are documented inline and should be treated as authoritative checks:
- `A*B mod M`, `A^2 mod M`, `A^E mod M`, and `(ModSqrt^2) mod P = A mod P`.
- Data is intentionally repetitive/large to stress parser and arithmetic engine, not human readability.
- For future edits, highest breakage risk is formatting/ordering drift; keep exact key names, section boundaries, and hex formatting stable.
