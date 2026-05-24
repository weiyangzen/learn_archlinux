# Research: sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/v2s1-invalid-signatures.manifest.json

Source group: `group-037205-7f2b435bae38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/.gitignore`
- **Purpose:** Keeps locally generated GnuPG state out of version control in a test-fixture directory.
- **Important symbols/config:** Ignores `/*.gpg~`, `/.gpg-v21-migrated`, `/private-keys-v1.d`, `/random_seed`.
- **Dependencies:** GnuPG behavior/filesystem layout.
- **Integration role:** Prevents nondeterministic or machine-local crypto artifacts from polluting fixture commits.
- **Risks:** Pattern scope is directory-local and root-anchored; new GPG artifact names may still leak.
- **Study notes:** Confirms fixtures are expected to interact with a writable GPG home.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/corrupt.signature`
- **Purpose:** Negative-test fixture for signature parsing/verification failure paths.
- **Important symbols/config:** Opaque binary payload; intentionally not human-readable.
- **Dependencies:** Whatever verification code consumes signature blobs (likely OpenPGP/signature validation stack).
- **Integration role:** Ensures tooling rejects malformed/corrupted signature material.
- **Risks:** Binary fixture can be accidentally replaced by tooling that normalizes encodings.
- **Study notes:** Should be paired with assertions on specific error handling, not just generic failure.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/empty.passphrase`
- **Purpose:** Explicit empty-passphrase input fixture.
- **Important symbols/config:** Zero-byte file.
- **Dependencies:** CLI/file-reading logic for passphrase sources.
- **Integration role:** Tests distinction between “empty passphrase provided” vs “no passphrase input”.
- **Risks:** Some code paths may trim/newline-normalize and blur semantic difference.
- **Study notes:** Useful for edge cases around key decryption prompts and non-interactive flows.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/image.manifest.json`
- **Purpose:** Docker schema2 image manifest fixture.
- **Important symbols/config:** `schemaVersion: 2`, media type `application/vnd.docker.distribution.manifest.v2+json`, one config digest, three layer digests with sizes.
- **Dependencies:** OCI/Docker manifest parsing and digest validation code.
- **Integration role:** Baseline valid manifest for copy/inspect/signature-related tests.
- **Risks:** Hardcoded digests/sizes can drift if reused with different blob sets.
- **Study notes:** Good reference for expected structure of v2 manifest objects in tests.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/image.signature`
- **Purpose:** Signature fixture corresponding to an image artifact (likely the valid counterpart to `corrupt.signature`).
- **Important symbols/config:** Opaque binary signature content.
- **Dependencies:** Signature verification pipeline and keyring fixtures.
- **Integration role:** Positive-path verification/signature-loading tests.
- **Risks:** If detached from the signed payload/key material, tests may become misleading.
- **Study notes:** Validate test explicitly binds this signature to the intended manifest/digest.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/pubring.gpg`
- **Purpose:** Public keyring fixture for crypto verification tests.
- **Important symbols/config:** Binary GPG keyring; contains readable marker `skopeo testing key`.
- **Dependencies:** GnuPG/OpenPGP keyring readers.
- **Integration role:** Trust anchor for verifying fixture signatures.
- **Risks:** GPG format/version differences can affect portability; binary diffs are hard to review.
- **Study notes:** Keep paired with matching secret key and trust DB fixtures for deterministic tests.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/secring.gpg`
- **Purpose:** Secret keyring fixture for signing/decryption test scenarios.
- **Important symbols/config:** Binary private-key material; includes test-key metadata strings.
- **Dependencies:** GnuPG/OpenPGP secret key handling.
- **Integration role:** Enables tests that require private-key operations (signing/unlocking).
- **Risks:** Sensitive by nature (even if test-only); accidental reuse outside tests is unsafe.
- **Study notes:** Ensure CI/tests isolate this fixture and never treat it as production-trust material.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/trustdb.gpg`
- **Purpose:** GPG trust database fixture.
- **Important symbols/config:** Binary trustdb records, mostly sparse/opaque.
- **Dependencies:** GnuPG trust model/state loading.
- **Integration role:** Stabilizes trust resolution behavior in non-interactive test runs.
- **Risks:** Trustdb can be version-dependent; regeneration may cause opaque churn.
- **Study notes:** Keep alongside keyring fixtures to avoid environment-dependent trust prompts/failures.

## `sources/virtualization-containers/skopeo/cmd/skopeo/fixtures/v2s1-invalid-signatures.manifest.json`
- **Purpose:** Intentionally invalid schema1 manifest fixture to test validation failures.
- **Important symbols/config:** `schemaVersion: 1` plus malformed `signatures: 1` (type mismatch for expected structured signatures field).
- **Dependencies:** Schema1 manifest decoder/validator and error reporting.
- **Integration role:** Guards parser robustness against malformed signature metadata.
- **Risks:** If validation is too permissive, malformed manifests could pass deeper into pipeline.
- **Study notes:** Useful for asserting precise error class/message for invalid field type handling.

