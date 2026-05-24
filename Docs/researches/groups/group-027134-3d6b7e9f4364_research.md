### `p1024_q160_t1862.pem`
- **Purpose:** Valid DSA parameter fixture for a 1024/160 domain set.
- **Important symbols/config:** PEM `DSA PARAMETERS` (ASN.1 DSS-Parms: `p`, `q`, `g`); filename suggests `L=1024`, `N=160`, `t1862` (inferred from name only).
- **Dependencies:** OpenSSL PEM/ASN.1 decoder, DSA parameter validation path, test recipe loader.
- **Integration role:** Baseline positive sample in `15-test_dsaparam_data/valid`.
- **Risks:** Legacy-strength tuple (`1024/160`) is weak by modern policy; could still be accepted for compatibility.
- **Study notes:** Compare with `_gind1` sibling to isolate generator-derivation handling.

### `p1024_q160_t1862_gind1.pem`
- **Purpose:** Valid 1024/160 fixture with explicit `gind1` variant.
- **Important symbols/config:** Same DSS-Parms triplet; `gind1` likely denotes a generator index mode (inferred, not encoded in filename-independent metadata).
- **Dependencies:** Same parser/validator stack as above.
- **Integration role:** Positive case for alternate generator construction path.
- **Risks:** If code ignores generator-mode distinctions, this and non-`gind1` may collapse to same behavior.
- **Study notes:** Pairwise diff target vs `p1024_q160_t1862.pem`.

### `p1024_q160_t1864.pem`
- **Purpose:** Valid 1024/160 fixture for `t1864` variant.
- **Important symbols/config:** PEM DSS-Parms; filename marks `t1864` variant (exact semantic not present in file body).
- **Dependencies:** DSA param decode + validation in test harness.
- **Integration role:** Covers second “t” branch for same `L/N`.
- **Risks:** Ambiguity if test logic does not actually branch on `t1862` vs `t1864`.
- **Study notes:** Check expected behavior differences against `t1862` at same sizes.

### `p1024_q160_t1864_gind1.pem`
- **Purpose:** Valid 1024/160 fixture combining `t1864` and `gind1`.
- **Important symbols/config:** `p,q,g` only in payload; variant semantics are filename-driven.
- **Dependencies:** Same OpenSSL test plumbing.
- **Integration role:** Completes 2x2 matrix for `L=1024,N=160` (`t` x `gind1`).
- **Risks:** Matrix coverage can be superficial if assertions only test parse success.
- **Study notes:** Useful for permutation completeness checks.

### `p1024_q224_t1862.pem`
- **Purpose:** Valid 1024/224 DSA parameter sample.
- **Important symbols/config:** DSS-Parms; filename indicates larger `q` size (`N=224`) with `t1862`.
- **Dependencies:** BIGNUM parsing/validation for non-160 `q`.
- **Integration role:** Extends coverage beyond classic `q=160`.
- **Risks:** 1024-bit `p` remains legacy despite larger `q`.
- **Study notes:** Confirms handling of mixed legacy `p` + newer `q` lengths.

### `p1024_q224_t1862_gind1.pem`
- **Purpose:** Valid 1024/224 fixture with `gind1`.
- **Important symbols/config:** Same `p,q,g`; filename carries variant knobs.
- **Dependencies:** Same decoder and DSA checks.
- **Integration role:** Generator-variant companion to previous file.
- **Risks:** Potential false confidence if no checks verify generator provenance.
- **Study notes:** Compare acceptance path vs non-`gind1` file.

### `p1024_q256_t1862.pem`
- **Purpose:** Valid 1024/256 sample for parser/validator coverage.
- **Important symbols/config:** DSS-Parms; `N=256` case from filename.
- **Dependencies:** ASN.1 integer handling for larger `q`.
- **Integration role:** Highest `q` size in 1024-bit group.
- **Risks:** Policy mismatch: some builds may reject `L=1024` regardless of `N`.
- **Study notes:** Good candidate for policy-vs-syntax separation tests.

### `p1024_q256_t1862_gind1.pem`
- **Purpose:** Valid 1024/256 `gind1` variant sample.
- **Important symbols/config:** `p,q,g`; filename-based generator variant.
- **Dependencies:** Same DSA parameter import path.
- **Integration role:** Completes 1024-bit coverage for `N=256` with generator variant.
- **Risks:** Duplicate behavior risk if generator index is ignored downstream.
- **Study notes:** Pair with previous file for branch-sensitivity checks.

### `p2048_q160_t1862.pem`
- **Purpose:** Valid 2048/160 fixture.
- **Important symbols/config:** Larger `p` (`L=2048`), classic `q=160`, `t1862`.
- **Dependencies:** Big-number parsing at 2048-bit domain size.
- **Integration role:** Crosses into stronger `p` while retaining legacy `q`.
- **Risks:** Some compliance modes may disallow this combo.
- **Study notes:** Useful for compatibility matrix against stricter profiles.

### `p2048_q160_t1862_gind1.pem`
- **Purpose:** Valid 2048/160 with `gind1`.
- **Important symbols/config:** Same tuple plus generator variant by name.
- **Dependencies:** Same decode/validate flow.
- **Integration role:** Generator-path counterpart for 2048/160.
- **Risks:** If tests don’t inspect derivation metadata, branch may be untested.
- **Study notes:** Keep with its non-`gind1` sibling in regression triage.

### `p2048_q224_t1862.pem`
- **Purpose:** Valid 2048/224 parameter set.
- **Important symbols/config:** `L=2048,N=224`, `t1862` from filename.
- **Dependencies:** DSA parameter checks for 224-bit subgroup order.
- **Integration role:** Common modern-ish DSA size combination in compatibility suites.
- **Risks:** DSA overall is legacy even if tuple is stronger than 1024-bit sets.
- **Study notes:** Compare with `t1864` file to ensure both generation variants are accepted.

### `p2048_q224_t1862_gind1.pem`
- **Purpose:** Valid 2048/224 plus `gind1`.
- **Important symbols/config:** PEM DSS-Parms; variant knobs in filename only.
- **Dependencies:** Same OpenSSL parameter ingest path.
- **Integration role:** Generator-index variant for this size tuple.
- **Risks:** Potentially redundant unless test assertions are mode-aware.
- **Study notes:** Verify matrix completeness and unique assertion IDs.

### `p2048_q224_t1864.pem`
- **Purpose:** Valid 2048/224 `t1864` variant.
- **Important symbols/config:** Same `p,q,g` structure; `t1864` inferred by naming.
- **Dependencies:** ASN.1 + DSA param validator.
- **Integration role:** Adds alternate “t” branch for `2048/224`.
- **Risks:** Naming-based intent can drift from actual test expectations.
- **Study notes:** Audit recipe for explicit case labeling.

### `p2048_q224_t1864_gind1.pem`
- **Purpose:** Valid 2048/224 with both `t1864` and `gind1`.
- **Important symbols/config:** DSA params only; variant semantics external.
- **Dependencies:** Same parser and test framework.
- **Integration role:** Completes full variant matrix at `2048/224`.
- **Risks:** Parser-only pass criteria may miss semantic regressions.
- **Study notes:** Good “all knobs on” sample.

### `p2048_q256_t1862.pem`
- **Purpose:** Valid 2048/256 fixture.
- **Important symbols/config:** `L=2048,N=256`, `t1862` (filename-derived).
- **Dependencies:** Handling of 256-bit `q` and 2048-bit `p`.
- **Integration role:** Stronger subgroup-order coverage for 2048-bit domain.
- **Risks:** DSA deprecation in some provider/policy configurations.
- **Study notes:** Useful to test provider behavior differences.

### `p2048_q256_t1862_gind1.pem`
- **Purpose:** Valid 2048/256 generator-index variant.
- **Important symbols/config:** Same payload structure; `gind1` variant by filename.
- **Dependencies:** Same DSA import/validation path.
- **Integration role:** Companion to previous file for generator-path checks.
- **Risks:** Silent acceptance may hide missing generator provenance checks.
- **Study notes:** Include in pairwise regression tests.

### `p2048_q256_t1864.pem`
- **Purpose:** Valid 2048/256 `t1864` fixture.
- **Important symbols/config:** DSS-Parms with `t1864` naming variant.
- **Dependencies:** OpenSSL decoder and DSA validators.
- **Integration role:** Alternate generation variant for `2048/256`.
- **Risks:** If recipe doesn’t distinguish `t` values, this may be low-signal.
- **Study notes:** Inspect recipe assertions for per-file expected result reasons.

### `p2048_q256_t1864_gind1.pem`
- **Purpose:** Valid 2048/256 fixture combining `t1864` + `gind1`.
- **Important symbols/config:** `p,q,g`; filename encodes scenario.
- **Dependencies:** Same parsing/validation chain.
- **Integration role:** Matrix completion case for `2048/256`.
- **Risks:** Coverage duplication without semantic checks.
- **Study notes:** Keep as high-coverage canary when refactoring DSA code paths.

### `p3072_q160_t1862.pem`
- **Purpose:** Valid 3072/160 fixture.
- **Important symbols/config:** Very large `p` with small `q`; `t1862`.
- **Dependencies:** Large BIGNUM parse/perf behavior.
- **Integration role:** Stresses high-`L` parsing with legacy `N`.
- **Risks:** Nonstandard pairing may be rejected in strict policy modes.
- **Study notes:** Valuable for boundary and performance regression checks.

### `p3072_q160_t1862_gind1.pem`
- **Purpose:** Valid 3072/160 `gind1` variant.
- **Important symbols/config:** Same tuple plus generator-mode variant.
- **Dependencies:** Same stack with larger integer sizes.
- **Integration role:** Generator-path coverage at largest `p` in corpus.
- **Risks:** Potential parse-time cost and test slowness.
- **Study notes:** Use when profiling dsaparam/decoder performance.

### `p3072_q224_t1862.pem`
- **Purpose:** Valid 3072/224 parameter sample.
- **Important symbols/config:** `L=3072,N=224`, `t1862`.
- **Dependencies:** Large-domain DSA parameter validation.
- **Integration role:** Mid `q` option for 3072-bit domain.
- **Risks:** DSA algorithm deprecation may gate usage despite valid syntax.
- **Study notes:** Cross-check with 3072/256 for subgroup-size handling.

### `p3072_q224_t1862_gind1.pem`
- **Purpose:** Valid 3072/224 generator-index variant.
- **Important symbols/config:** PEM contains only `p,q,g`; `gind1` carried by filename convention.
- **Dependencies:** Same OpenSSL test pipeline.
- **Integration role:** Companion variant for `3072/224`.
- **Risks:** Semantic branch may be unverified if test only expects success.
- **Study notes:** Ensure per-file test IDs keep this case distinct.

### `p3072_q256_t1862.pem`
- **Purpose:** Valid 3072/256 fixture.
- **Important symbols/config:** Largest `L/N` combo here under `t1862`.
- **Dependencies:** Max-size BIGNUM/ASN.1 handling among listed files.
- **Integration role:** High-strength syntax/validation coverage point.
- **Risks:** Performance and memory edge behavior during decode/validation.
- **Study notes:** Good candidate for fuzz-adjacent seed corpus.

### `p3072_q256_t1862_gind1.pem`
- **Purpose:** Valid 3072/256 with `gind1`.
- **Important symbols/config:** Same high-size tuple; generator variant indicated in name.
- **Dependencies:** Same decode and DSA parameter validation logic.
- **Integration role:** Generator-path counterpart for top-size `t1862` case.
- **Risks:** Duplicate pass/fail outcomes can mask branch regressions.
- **Study notes:** Pairwise compare with previous file in targeted unit checks.

### `p3072_q256_t1864.pem`
- **Purpose:** Valid 3072/256 `t1864` variant.
- **Important symbols/config:** DSS-Parms with filename-based `t1864` scenario marker.
- **Dependencies:** Large-number parser + DSA validator.
- **Integration role:** Alternate “t” branch at largest tuple size.
- **Risks:** Weak signal if harness does not assert variant-specific behavior.
- **Study notes:** Include when validating FIPS-generation-path compatibility.

### `p3072_q256_t1864_gind1.pem`
- **Purpose:** Valid 3072/256 combined variant (`t1864`, `gind1`).
- **Important symbols/config:** `p,q,g` payload; scenario encoded by filename taxonomy.
- **Dependencies:** Same OpenSSL dsaparam test infrastructure.
- **Integration role:** Final matrix corner case; broadest compatibility coverage in this group.
- **Risks:** Highest-complexity fixture can still be parser-only unless assertions are enriched.
- **Study notes:** Treat as end-to-end canary for DSA param ingestion changes.

**Cross-file observation:** This folder is a structured validity matrix across `L` (`1024/2048/3072`), `N` (`160/224/256`), `t` (`1862/1864`), and optional `gind1`. The PEM bodies expose only `p,q,g`; variant intent is primarily encoded by filenames, so recipe assertions must preserve that mapping to avoid false coverage.
