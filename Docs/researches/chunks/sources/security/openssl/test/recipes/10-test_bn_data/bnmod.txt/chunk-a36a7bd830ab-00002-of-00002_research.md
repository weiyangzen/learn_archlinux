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
