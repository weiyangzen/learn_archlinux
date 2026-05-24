# Research: sources/security/openssl/test/recipes/80-test_policy_tree_data/large_policy_tree.pem

Source group: `group-027194-b3698ad7497d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/80-test_policy_tree_data/large_leaf.pem`

- **Purpose**: End-entity leaf cert used by the “large pathological policy tree” test case in `80-test_policy_tree.t`; expected to fail verification when paired with `large_policy_tree.pem` under `openssl verify -policy_check`.
- **Important symbols/configuration**:
  - X.509v3, ECDSA P-256 (`prime256v1`), `ecdsa-with-SHA256`.
  - `subject=CN=www.example.com`, `issuer=CN=Policy CA 1`, serial `0`.
  - Validity: `2000-01-01` to `2100-01-01` (GMT).
  - Extensions: `KeyUsage=Digital Signature` (critical), `EKU=TLS Web Server Authentication`, `BasicConstraints=CA:FALSE` (critical), `SAN=DNS:www.example.com`.
  - `Certificate Policies`: two OIDs: `2.16.840.1.101.3.2.1.48.1` and `.48.2`.
- **Dependencies**: Requires chain material in `large_policy_tree.pem` and OpenSSL policy engine (`-policy_check`).
- **Integration role**: Terminal certificate whose policy set drives policy-tree expansion across a long CA chain.
- **Risks**: Data fixture is intentionally synthetic (unusual long validity, CA cert EKU usage pattern across chain); should not be reused as real-world policy guidance.
- **Study notes**: Structurally matches `small_leaf.pem` except key/signature bytes; policy OIDs are the same, so behavioral difference is chain complexity.

## `sources/security/openssl/test/recipes/80-test_policy_tree_data/large_policy_tree.pem`

- **Purpose**: CA bundle for the “large pathological tree” negative test (`ok(!run(...))`).
- **Important symbols/configuration**:
  - Contains **31 CA certificates** (`Policy CA 1` … `Policy CA 31`), with `Policy CA 31` self-signed root.
  - Subject/issuer progression is linear: `CA n` issued by `CA n+1`; last cert self-issued/self-signed.
  - Each CA cert: ECDSA P-256, `BasicConstraints=CA:TRUE` (critical), `KeyUsage=Certificate Sign` (critical).
  - Each includes the same two certificate policy OIDs (`...48.1`, `...48.2`).
  - Each includes `Policy Mappings` with 4 pairings (1→1, 1→2, 2→1, 2→2), creating dense policy mapping relationships.
- **Dependencies**: Consumed by `openssl verify -CAfile ... -policy_check` in `80-test_policy_tree.t`; EC support must be enabled.
- **Integration role**: Stress fixture for policy-tree construction and pruning across deep, heavily mapped policy chains.
- **Risks**:
  - High combinatorial policy mapping can trigger expensive policy-tree processing; test expectations depend on this pathological shape.
  - Ordering and completeness of PEM blocks are critical; accidental edits can invalidate test semantics.
- **Study notes**: This is a performance/robustness edge-case dataset, not a typical PKI chain model.

## `sources/security/openssl/test/recipes/80-test_policy_tree_data/small_leaf.pem`

- **Purpose**: End-entity leaf cert for the “small pathological tree” positive test case; expected to verify successfully with `small_policy_tree.pem` and `-policy_check`.
- **Important symbols/configuration**:
  - X.509v3, ECDSA P-256, `ecdsa-with-SHA256`.
  - `subject=CN=www.example.com`, `issuer=CN=Policy CA 1`, serial `0`.
  - Validity: `2000-01-01` to `2100-01-01` (GMT).
  - Extensions mirror large leaf: digital signature KU, serverAuth EKU, SAN `www.example.com`, `CA:FALSE`.
  - Same two `Certificate Policies` OIDs (`...48.1`, `...48.2`).
- **Dependencies**: Paired with `small_policy_tree.pem` by test recipe.
- **Integration role**: Control leaf showing policy-check success for smaller chain complexity.
- **Risks**: Synthetic parameters (long validity, test-only OIDs) are deliberate and not production-like.
- **Study notes**: Useful baseline against `large_leaf.pem`; only cryptographic material differs, not policy structure.

## `sources/security/openssl/test/recipes/80-test_policy_tree_data/small_policy_tree.pem`

- **Purpose**: CA bundle for the “small pathological tree” positive test (`ok(run(...))`).
- **Important symbols/configuration**:
  - Contains **5 CA certificates** (`Policy CA 1` … `Policy CA 5`), with `Policy CA 5` self-signed root.
  - Same extension pattern as large chain: CA:TRUE, certSign KU, two policy OIDs, and dense 4-way policy mappings per cert.
  - Linear issuer chain with final self-signed trust anchor.
- **Dependencies**: Used by `openssl verify -CAfile ... -policy_check`; tied to EC-enabled build (`plan skip_all => "No EC support" if disabled("ec");`).
- **Integration role**: Lower-depth counterpart to `large_policy_tree.pem`, validating that pathological mapping is still manageable at small scale.
- **Risks**:
  - Any mismatch between leaf policies and chain policies/mappings would flip expected pass behavior.
  - PEM ordering/format changes can silently alter trust path selection.
- **Study notes**: Acts as regression baseline for policy-tree correctness before scaling to the failing large-chain stress case.

