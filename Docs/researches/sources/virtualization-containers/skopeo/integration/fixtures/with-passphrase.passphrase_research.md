# Research: sources/virtualization-containers/skopeo/integration/fixtures/with-passphrase.passphrase

Source group: `group-037213-8b0d55ab87f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/integration/fixtures/.gitignore`
- **Purpose:** Prevents generated Sequoia PGP state under `data/pgp.cert.d/` from being committed.
- **Important symbols/config:** Pattern `/data/pgp.cert.d/_sequoia*` (rooted in this fixture directory).
- **Dependencies:** Sequoia-based test flows that create cert/cache artifacts.
- **Integration role:** Keeps integration fixtures deterministic and clean across runs.
- **Risks:** If pattern is too narrow/broad, either test byproducts leak into git or useful fixture data is accidentally ignored.
- **Study notes:** Check which tests write `_sequoia*` files and whether cleanup relies on gitignore vs explicit teardown.

## `sources/virtualization-containers/skopeo/integration/fixtures/blocked-registries.conf`
- **Purpose:** Fixture for registry allow/block behavior.
- **Important symbols/config:** Two `[[registry]]` entries; `registry-blocked.com` sets `blocked = true`, `registry-unblocked.com` does not.
- **Dependencies:** `containers/image` registries.conf parser and policy resolution path used by skopeo.
- **Integration role:** Drives tests validating blocklist enforcement.
- **Risks:** Minimal config may miss precedence edge cases (prefix matching, mirror interactions, wildcard rules).
- **Study notes:** Compare behavior when both block and mirror rules exist for overlapping prefixes.

## `sources/virtualization-containers/skopeo/integration/fixtures/image.manifest.json`
- **Purpose:** Static Docker schema v2 manifest fixture.
- **Important symbols/config:** `schemaVersion: 2`, media types for manifest/config/layers, fixed `size` + `digest` values.
- **Dependencies:** Manifest decoding/validation logic in image transport code.
- **Integration role:** Used to test manifest parsing/copy/inspection without network dependency.
- **Risks:** Digest/size drift if paired blobs are changed; media-type assumptions can hide OCI-vs-Docker differences.
- **Study notes:** Verify whether tests assert exact digest strings or just parseability.

## `sources/virtualization-containers/skopeo/integration/fixtures/no-passphrase.pub`
- **Purpose:** Public key fixture for signatures associated with a no-passphrase private key setup.
- **Important symbols/config:** ASCII-armored PGP public key block.
- **Dependencies:** GPG/Sequoia verification path and policy `signedBy` key loading.
- **Integration role:** Enables signature verification tests where signing key protection is not passphrase-gated.
- **Risks:** Long-lived embedded key material can become stale if key format support changes.
- **Study notes:** Confirm which tests map this file via `@fixturedir@/no-passphrase.pub` in policy templates.

## `sources/virtualization-containers/skopeo/integration/fixtures/policy.json`
- **Purpose:** Comprehensive signature policy fixture spanning transports and identity constraints.
- **Important symbols/config:** Global `default: reject`; transport-specific rules for `docker`, `dir`, `atomic`; policy types `signedBy`, `insecureAcceptAnything`; `signedIdentity` modes like `exactRepository` and `remapIdentity`; placeholders `@keydir@`, `@fixturedir@`, `@dirpath@`.
- **Dependencies:** `containers/image` policy engine, keyring loading, signature verification tooling.
- **Integration role:** Core integration matrix for trust policy evaluation, remapping, cosign-style multi-signature requirements, and exceptions.
- **Risks:** Placeholder substitution failures can silently invalidate tests; permissive exceptions (`insecureAcceptAnything`) may mask policy regressions if overused.
- **Study notes:** Track rule precedence and matching granularity (repo vs namespace vs tag) per transport.

## `sources/virtualization-containers/skopeo/integration/fixtures/registries.conf`
- **Purpose:** Fixture for mirror and prefix-rewrite behavior in registry resolution.
- **Important symbols/config:** Multiple `[[registry]]` blocks with `location`, optional `prefix`, and `mirror` arrays; comment indicates a nonfunctional entry to avoid double rewrite.
- **Dependencies:** registries.conf v2 parser and mirror selection logic.
- **Integration role:** Exercises mirror fallback ordering, prefix remap, and rewrite correctness.
- **Risks:** Ambiguous overlapping rules can produce order-dependent behavior; test expectations may rely on parser stability.
- **Study notes:** The `gcr.io`/`gcr.io/google-containers` overlap is intentional and worth tracing through resolver code.

## `sources/virtualization-containers/skopeo/integration/fixtures/registries.yaml`
- **Purpose:** Legacy-style registry config fixture for lookaside signature stores.
- **Important symbols/config:** `docker` map with `lookaside` and `lookaside-staging`; placeholders `@lookaside@`, `@split-staging@`, `@split-read@`.
- **Dependencies:** YAML config parser for legacy registry signature paths.
- **Integration role:** Validates compatibility behavior and split read/write lookaside handling.
- **Risks:** Mixed use of old/new config formats can create confusion in tests if both are active.
- **Study notes:** Confirm whether code path prefers `registries.conf` over `registries.yaml` when both exist.

## `sources/virtualization-containers/skopeo/integration/fixtures/tls-details-1.3.yaml`
- **Purpose:** TLS policy fixture enforcing minimum TLS 1.3.
- **Important symbols/config:** `minVersion: "1.3"`.
- **Dependencies:** TLS config loader and HTTP client setup in registry transport.
- **Integration role:** Tests strict protocol floor behavior.
- **Risks:** Runtime/library differences in TLS version parsing can make tests platform-sensitive.
- **Study notes:** Pair with fixtures that should fail under TLS <1.3 endpoints.

## `sources/virtualization-containers/skopeo/integration/fixtures/tls-details-anything.yaml`
- **Purpose:** Empty TLS-details fixture representing default/no override behavior.
- **Important symbols/config:** Empty object `{}`.
- **Dependencies:** TLS config parser defaulting logic.
- **Integration role:** Baseline control case against stricter TLS fixtures.
- **Risks:** If defaults change upstream, this fixture’s meaning changes without file edits.
- **Study notes:** Useful to isolate whether failures come from parser acceptance vs negotiated TLS constraints.

## `sources/virtualization-containers/skopeo/integration/fixtures/tls-details-pqc-only.yaml`
- **Purpose:** TLS fixture requiring TLS 1.3 and a specific PQC hybrid named group.
- **Important symbols/config:** `minVersion: "1.3"`, `namedGroups: ["X25519MLKEM768"]`.
- **Dependencies:** Crypto/TLS stack support for named group negotiation and YAML mapping.
- **Integration role:** Exercises advanced handshake configuration paths.
- **Risks:** High portability risk; many environments may not support this group, causing expected/flake failures depending on test intent.
- **Study notes:** Confirm whether tests assert graceful rejection when group unsupported.

## `sources/virtualization-containers/skopeo/integration/fixtures/with-passphrase.passphrase`
- **Purpose:** Passphrase fixture used by tests involving passphrase-protected key material.
- **Important symbols/config:** Literal passphrase `WithPassphrase123`.
- **Dependencies:** Signing/import tooling in test harness that consumes passphrase files.
- **Integration role:** Supports automated non-interactive signing/key operations.
- **Risks:** Secret-like data in repo is intentional for tests but should stay fixture-only; accidental production reuse would be a security issue.
- **Study notes:** Verify file permissions/handling in CI to avoid unexpected masking or newline issues.

## `sources/virtualization-containers/skopeo/integration/fixtures/with-passphrase.pub`
- **Purpose:** Public key counterpart for passphrase-protected key test scenarios.
- **Important symbols/config:** ASCII-armored PGP public key block tied to “with passphrase” fixture set.
- **Dependencies:** Signature verification and policy `signedBy` key loading.
- **Integration role:** Enables verification of artifacts signed with the protected private key.
- **Risks:** Same staleness/format-compatibility concerns as other embedded key fixtures.
- **Study notes:** Cross-check with `with-passphrase.passphrase` and policy entries referencing `@fixturedir@/with-passphrase.pub`.

