# Research: sources/security/openssl/test/recipes/10-test_bn_data/bnshift.txt

Source group: `group-027132-aeb05ec73695`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/10-test_bn_data/bnshift.txt`

- **Purpose**: Data-driven vectors for big-number shift operations in OpenSSL BN tests.
- **Key symbols/config**:
  - `Title = Lshift1 tests`: validates `A * 2 = LShift1`.
  - `Title = LShift tests`: validates `A * 2^N = LShift` with `N` in hex (`1`..`64`).
  - `Title = RShift tests`: validates `A / 2^N = RShift`, explicitly “rounding towards zero”.
  - Signed hex integers are used (`-...` allowed), plus zero cases.
- **Dependencies**: Consumed by OpenSSL’s BN recipe/test parser (name-value vector format used under `test/recipes/10-test_bn_data`).
- **Integration role**:
  - Exercises BN left/right shift primitives across sign, magnitude growth/shrink, nibble/word boundary crossings, and very large operand lengths.
  - Includes both patterned sequences and nontrivial random-looking values to catch implementation bugs not visible in small cases.
- **Risks / gotchas**:
  - Field-name casing inconsistency appears (`Rshift` once vs `RShift` elsewhere); parser behavior must be tolerant or this can silently drop/skip a case.
  - `N` is hex text, so consumers must parse as base-16 consistently.
  - Right-shift semantics for negatives are truncation toward zero, not arithmetic floor; incorrect assumption can break expected results.
- **Study notes**:
  - Trace these vectors against BN APIs for one-bit shift and variable-bit shift separately.
  - Pay attention to sign handling paths and normalization after shifting (especially when high limbs become zero).
  - Use this file as a regression oracle for boundary carries and cross-limb bit movement.

## `sources/security/openssl/test/recipes/10-test_bn_data/bnsum.txt`

- **Purpose**: Test vectors for BN addition/subtraction behavior via `A + B = Sum`.
- **Key symbols/config**:
  - Repeated triples: `Sum`, `A`, `B` (signed hex).
  - Mix of trivial identities (`+0`, additive inverse) and massive operands.
  - Long carry-propagation ladders: many `A = fff...`, `B = 1`, expecting `1` followed by zeros.
  - Complementary constructions where `Sum` is fixed and `A/B` vary (stress normalization/sign/carry correctness).
- **Dependencies**: Same OpenSSL BN data-file parser and BN arithmetic test harness.
- **Integration role**:
  - Validates core `BN_add`/`BN_uadd`/sign-resolution logic across positive/negative combinations.
  - Stresses carries/borrows over many limbs and exact transitions at powers of two.
  - Supports regression coverage for canonicalization bugs (extra leading zero limbs, wrong sign at zero).
- **Risks / gotchas**:
  - Very large constants make manual inspection hard; parser or conversion bugs can masquerade as arithmetic failures.
  - Correct zero-sign normalization is essential (`0` must not retain negative sign metadata).
  - Hex parsing must handle optional leading `-` and very long strings without truncation.
- **Study notes**:
  - Map failing vectors to operation class: same-sign add, opposite-sign subtract, full carry chain, boundary crossing.
  - Prioritize debugging around limb carry propagation and post-op normalization.
  - Use the power-of-two ladder near the end as a quick sanity suite for carry correctness across widths.

