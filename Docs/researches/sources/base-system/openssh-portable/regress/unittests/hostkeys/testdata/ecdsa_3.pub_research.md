# Research: sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_3.pub

Source group: `group-004301-e896600b93b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_1.pub`
- **Purpose:** Standalone ECDSA host public key test vector (`#1`) for hostkey parsing/matching tests.
- **Important symbols/config:** `ecdsa-sha2-nistp384` with curve tag `nistp384`; comment `ECDSA #1`.
- **Dependencies/integration:** Consumed by hostkey test code and mirrored in `known_hosts` for `sisyphus.example.com`.
- **Risks:** Any byte change breaks deterministic fixture matching.
- **Study notes:** Verify fingerprint consistency against `known_hosts` entry `ECDSA #1`.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_2.pub`
- **Purpose:** ECDSA test vector (`#2`) for alternate curve coverage.
- **Important symbols/config:** `ecdsa-sha2-nistp521` + `nistp521`; comment `ECDSA #2`.
- **Dependencies/integration:** Referenced in `known_hosts` for multi-host token line (`prometheus.example.com,192.0.2.1,2001:db8::1`).
- **Risks:** Curve/type mismatch would invalidate parser/selection expectations.
- **Study notes:** Useful for confirming larger-curve handling versus nistp256 fixtures.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_3.pub`
- **Purpose:** ECDSA nistp256 fixture (`#3`) for wildcard-host tests.
- **Important symbols/config:** `ecdsa-sha2-nistp256`; comment `ECDSA #3`.
- **Dependencies/integration:** Appears in `known_hosts` wildcard host/IP pattern section.
- **Risks:** Wildcard scenario depends on exact key identity plus host-pattern matching.
- **Study notes:** Pair this with wildcard parsing behavior, not just key decoding.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_4.pub`
- **Purpose:** ECDSA fixture (`#4`) used for authority-style semantics.
- **Important symbols/config:** `ecdsa-sha2-nistp256`; comment `ECDSA #4`.
- **Dependencies/integration:** Used in `known_hosts` `@cert-authority` marker line.
- **Risks:** Confusing normal host-key flow with CA-key flow can cause test misreads.
- **Study notes:** Validate marker handling independently of key algorithm parsing.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_5.pub`
- **Purpose:** ECDSA fixture (`#5`) for hashed-known_hosts cases.
- **Important symbols/config:** `ecdsa-sha2-nistp256`; comment `ECDSA #5`.
- **Dependencies/integration:** Present under hashed hostname/address entries in `known_hosts`.
- **Risks:** Hash-token parsing and key matching can fail independently; this fixture tests both.
- **Study notes:** Track this key against hashed host tokens rather than plaintext hostnames.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ecdsa_6.pub`
- **Purpose:** ECDSA fixture (`#6`) reused across multiple hashed entries.
- **Important symbols/config:** `ecdsa-sha2-nistp256`; comment `ECDSA #6`.
- **Dependencies/integration:** Repeated in several hashed `known_hosts` lines to test multi-entry matching behavior.
- **Risks:** Reuse can hide host-token-specific bugs if only key equality is checked.
- **Study notes:** Inspect per-host-hash lookup logic, not just key blob equivalence.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_1.pub`
- **Purpose:** Ed25519 hostkey fixture (`#1`).
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #1`.
- **Dependencies/integration:** Referenced by plaintext `sisyphus.example.com` line in `known_hosts`.
- **Risks:** Small format errors are easy to miss because Ed25519 lines are compact.
- **Study notes:** Compare parser path with ECDSA/RSA to ensure algorithm dispatch correctness.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_2.pub`
- **Purpose:** Ed25519 fixture (`#2`) for host+address tuple coverage.
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #2`.
- **Dependencies/integration:** Used in `prometheus.example.com,192.0.2.1,2001:db8::1` entry.
- **Risks:** Multi-host token parsing can fail before key validation.
- **Study notes:** Use to isolate address-list tokenization behavior.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_3.pub`
- **Purpose:** Ed25519 fixture (`#3`) for wildcard match scenarios.
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #3`.
- **Dependencies/integration:** Bound to wildcard host/IP patterns in `known_hosts`.
- **Risks:** Wildcard semantics are security-sensitive and parser-dependent.
- **Study notes:** Validate both hostname and IPv4/IPv6 wildcard branches.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_4.pub`
- **Purpose:** Ed25519 fixture (`#4`) for revoked-key behavior.
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #4`.
- **Dependencies/integration:** Used by `@revoked` line in `known_hosts`.
- **Risks:** Revocation marker misinterpretation can invert trust decisions.
- **Study notes:** Ensure marker precedence over normal acceptance paths.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_5.pub`
- **Purpose:** Ed25519 fixture (`#5`) used in hashed known_hosts tests.
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #5`.
- **Dependencies/integration:** Appears in hashed-host section.
- **Risks:** Host hash parsing and key-type parsing failures can be conflated.
- **Study notes:** Test should assert both successful hash decode path and key match.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/ed25519_6.pub`
- **Purpose:** Ed25519 fixture (`#6`) repeated across multiple hashed host tokens.
- **Important symbols/config:** `ssh-ed25519`; comment `ED25519 #6`.
- **Dependencies/integration:** Multiple hashed lines in `known_hosts` intentionally reuse this key.
- **Risks:** Duplicate-key fixtures can mask host-identity differentiation issues.
- **Study notes:** Confirm lookup remains host-token scoped, not key-only scoped.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/known_hosts`
- **Purpose:** Comprehensive fixture file for known_hosts parser/validator unit tests.
- **Important symbols/config:** Covers plaintext hosts, host+IP lists, wildcards, hashed hosts (`|1|salt|hash`), markers (`@revoked`, `@cert-authority`), and intentionally invalid lines.
- **Dependencies/integration:** References numbered key fixtures (`ECDSA/ED25519/RSA #1-#6`) and exercises multi-algorithm hostkey handling in one corpus.
- **Risks:** Broad fixture surface means small edits can break many test expectations; includes legacy `ssh-rsa` and malformed records intentionally.
- **Study notes:** Read by sections: valid plain, valid hashed/marked, then invalid records to map each expected pass/fail branch.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_1.pub`
- **Purpose:** Legacy SSH1 RSA public key fixture (`#1`).
- **Important symbols/config:** Format `bits exponent modulus comment`: `1024 65537 <modulus> RSA1 #1`.
- **Dependencies/integration:** Used by tests that still cover old SSH1 key parsing paths.
- **Risks:** Legacy format is structurally different from `ssh-rsa` and easy to parse incorrectly.
- **Study notes:** Keep distinction clear: decimal modulus fields vs base64 blob format.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_2.pub`
- **Purpose:** Second SSH1 RSA fixture (`#2`) for vector diversity.
- **Important symbols/config:** `1024` bits, exponent `65537`, unique decimal modulus.
- **Dependencies/integration:** Supports deterministic multi-fixture assertions for SSH1 parser.
- **Risks:** Numeric parsing/overflow bugs are common in legacy integer formats.
- **Study notes:** Good for checking parser stability across different modulus values.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_3.pub`
- **Purpose:** SSH1 RSA fixture (`#3`).
- **Important symbols/config:** Same field schema with unique modulus; comment `RSA1 #3`.
- **Dependencies/integration:** Additional sample for regression coverage.
- **Risks:** Any whitespace/field-order drift breaks strict token-based parsing.
- **Study notes:** Validate field count and numeric conversion errors explicitly.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_4.pub`
- **Purpose:** SSH1 RSA fixture (`#4`).
- **Important symbols/config:** `1024 65537 ... RSA1 #4`.
- **Dependencies/integration:** Part of numbered SSH1 fixture set.
- **Risks:** Legacy keys are cryptographically weak but retained here for parser compatibility tests.
- **Study notes:** Treat as format fixture, not security-quality reference.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_5.pub`
- **Purpose:** SSH1 RSA fixture (`#5`).
- **Important symbols/config:** Same legacy numeric layout; unique modulus/comment.
- **Dependencies/integration:** Expands test corpus for SSH1 legacy code.
- **Risks:** Regression risk if SSH1-support codepaths are refactored/disabled.
- **Study notes:** Useful when auditing backward-compatibility behavior.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa1_6.pub`
- **Purpose:** SSH1 RSA fixture (`#6`).
- **Important symbols/config:** `1024`-bit RSA1 with exponent `65537`.
- **Dependencies/integration:** Completes six-item RSA1 fixture series.
- **Risks:** Final fixture in series may be implicitly assumed in tests by index/order.
- **Study notes:** Preserve manifest/order consistency when moving fixture files.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_1.pub`
- **Purpose:** SSH2 `ssh-rsa` hostkey fixture (`#1`).
- **Important symbols/config:** Prefix `ssh-rsa`, base64 key blob, comment `RSA #1`.
- **Dependencies/integration:** Used directly in `known_hosts` plaintext host section.
- **Risks:** RSA parsing path often shares code with cert handling; changes can ripple.
- **Study notes:** Cross-check with matching `known_hosts` line to verify fixture linkage.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_2.pub`
- **Purpose:** SSH2 RSA fixture (`#2`) for host+address tuple scenarios.
- **Important symbols/config:** `ssh-rsa ... RSA #2`.
- **Dependencies/integration:** Referenced in `prometheus.example.com,192.0.2.1,2001:db8::1` section.
- **Risks:** Host token list parsing may fail before RSA key handling is exercised.
- **Study notes:** Use jointly with tuple-host tests for full-path coverage.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_3.pub`
- **Purpose:** SSH2 RSA fixture (`#3`) for wildcard host patterns.
- **Important symbols/config:** `ssh-rsa`; comment `RSA #3`.
- **Dependencies/integration:** Appears in wildcard `known_hosts` entries.
- **Risks:** Wildcard host logic plus RSA key verification is a combined branch.
- **Study notes:** Validate algorithm-independent wildcard behavior by comparing with ECDSA/Ed25519 peers.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_4.pub`
- **Purpose:** SSH2 RSA fixture (`#4`) as additional standalone vector.
- **Important symbols/config:** `ssh-rsa ... RSA #4`.
- **Dependencies/integration:** Not shown in valid host entries; complements corpus and aligns with numbered sets.
- **Risks:** Orphan-like fixtures can become stale if tests stop referencing them.
- **Study notes:** Confirm actual test references when pruning or reorganizing fixtures.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_5.pub`
- **Purpose:** SSH2 RSA fixture (`#5`) used in hashed-host tests.
- **Important symbols/config:** `ssh-rsa`; comment `RSA #5`.
- **Dependencies/integration:** Present in hashed `known_hosts` block.
- **Risks:** Hash decoding and RSA decode errors may be conflated without granular assertions.
- **Study notes:** Pair with hashed ECDSA/Ed25519 lines to compare algorithm-agnostic behavior.

### `sources/base-system/openssh-portable/regress/unittests/hostkeys/testdata/rsa_6.pub`
- **Purpose:** SSH2 RSA fixture (`#6`) reused across multiple hashed host tokens.
- **Important symbols/config:** `ssh-rsa`; comment `RSA #6`.
- **Dependencies/integration:** Repeated three times in hashed section to test multiple host hashes mapping to one key.
- **Risks:** Duplicate key material can hide bugs in host identity matching if tests only assert key bytes.
- **Study notes:** Ensure lookup assertions include host token/hash, not just algorithm+key equality.

