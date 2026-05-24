# Research: sources/security/openssl/test/recipes/10-test_bn_data/bnexp.txt

Source group: `group-027131-a778ae3badc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/10-test_bn_data/bnexp.txt`

- **Purpose**: Stanza-based fixture data for big-number exponentiation tests (`Exp = A ^ E`) in OpenSSL BN tests.
- **Important symbols/configuration**:
  - `Exp`: expected result.
  - `A`: base (hex, optional `-` sign format supported by parser generally, though this file uses positive bases).
  - `E`: exponent (hex integer).
  - Blank lines separate test stanzas; `#` lines are comments.
- **Dependencies**:
  - Consumed by `bntest` via `10-test_bn.t` (`bnexp.txt` is explicitly listed).
  - In `bntest.c`, `file_exp()` loads `A`, `E`, `Exp` and validates with `BN_exp(...)`.
  - Also aligns with `test/bntests.pl` stanza semantics.
- **Integration role**: Provides deterministic vectors to validate correctness of `BN_exp` across increasing operand sizes.
- **Risks**:
  - Any formatting break (missing separators, malformed hex) can cause parse/test failure.
  - Very large expected outputs increase runtime/memory pressure in CI.
- **Study notes**:
  - Values are hex without `0x`; parser treats them as hex.
  - Focus is pure exponentiation (not modular exponentiation), complementing `ModExp` vectors in other files.

---

## FILE: `sources/security/openssl/test/recipes/10-test_bn_data/bnmul.txt`

- **Purpose**: Core BN arithmetic fixture set covering:
  - squaring (`Square = A^2`),
  - multiplication (`Product = A * B`),
  - division (`Quotient`, `Remainder` for `A / B`).
- **Important symbols/configuration**:
  - Section markers via `Title = Square tests.` and `Title = Product tests`.
  - Keys used by dispatch in `bntest.c`: `Square`, `Product`, `Quotient`, with companion operands `A`, `B`, `Remainder`.
  - Includes explicit regression vectors (notably comments for `BN_sqr` overflow bugs).
- **Dependencies**:
  - Loaded by `bntest` from `10-test_bn.t`.
  - `bntest.c` handlers:
    - `file_square()` tests `BN_sqr`, cross-checks with `BN_mul`, and validates exact division by `A`.
    - `file_product()` tests `BN_mul` and exact divisibility by `A` and `B`.
    - `file_quotient()` tests `BN_div`, identity `Q*B + R = A`, plus `BN_div_word`/`BN_mod_word` and `BN_nnmod` paths when applicable.
  - `test/bntests.pl` documents/implements matching arithmetic expectations and truncated-division compatibility logic.
- **Integration role**: High-coverage arithmetic oracle for BN core operations, including sign behavior, word-sized fast paths, and huge-number stress cases.
- **Risks**:
  - **Semantic mismatch risk**: division here follows OpenSSL `BN_div` truncation semantics; tools assuming floored division will disagree.
  - Extremely large constants can make failures expensive to debug and can impact test time.
  - Stanza structure is strict; accidental key mixing can route to wrong test handler.
- **Study notes**:
  - Negative operands are heavily exercised to verify sign handling.
  - Quotient/remainder tail contains many large random-like edge vectors plus multiple `Quotient = 0` cases where `|A| < |B|`.
  - Good reference file for understanding OpenSSL BN division/modulo invariants under signed arithmetic.

