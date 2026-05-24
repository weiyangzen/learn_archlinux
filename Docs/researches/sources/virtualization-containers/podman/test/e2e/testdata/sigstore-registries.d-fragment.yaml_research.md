# Research: sources/virtualization-containers/podman/test/e2e/testdata/sigstore-registries.d-fragment.yaml

Source group: `group-034860-4c7300e4bf87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/e2e/testdata/docker-name-only.tar.xz`
- Purpose: Docker archive fixture with a single image/tag to test name parsing behavior.
- Important symbols/configuration: `manifest.json` has one entry with `RepoTags=["pretty-empty:latest"]`; `repositories` maps `pretty-empty -> latest`.
- Dependencies: Docker archive layout (`manifest.json`, `repositories`, layer/config blobs), `xz` compression.
- Integration role: Indirect fixture for docker-archive name-resolution scenarios; no direct reference found in current `test/e2e` grep.
- Risks: Binary fixture is opaque in diffs; silent drift in tag metadata can change parser behavior.
- Study notes: Good baseline for “name-only, no registry” tag semantics.

## `sources/virtualization-containers/podman/test/e2e/testdata/docker-registry-name.tar.xz`
- Purpose: Docker archive fixture with fully-qualified registry/repo tag.
- Important symbols/configuration: `RepoTags=["example.com/empty:latest"]`; `repositories` includes `example.com/empty`.
- Dependencies: Same docker-archive schema as above; `xz`.
- Integration role: Indirect fixture for FQIN handling; not directly referenced in current e2e files.
- Risks: Registry-qualified tag parsing is sensitive to normalization rules.
- Study notes: Pairs with `docker-name-only` to compare short-name vs registry-qualified behavior.

## `sources/virtualization-containers/podman/test/e2e/testdata/docker-two-images.tar.xz`
- Purpose: Multi-image Docker archive fixture for selection-by-index/name and error handling.
- Important symbols/configuration: `manifest.json` has 2 entries (`example.com/empty:latest`, `example.com/empty/but:different`), plus parent linkage; `repositories` contains both.
- Dependencies: docker-archive multi-manifest semantics; `xz`.
- Integration role: Directly used in `pull_test.go` and `load_test.go` for expected multi-image errors/success paths.
- Risks: Ordering in `manifest.json` is behavior-critical (`@0`, `@1`); accidental reorder breaks tests.
- Study notes: Canonical fixture for archive index selection and “expected 1 item, got 2” validation.

## `sources/virtualization-containers/podman/test/e2e/testdata/docker-two-names.tar.xz`
- Purpose: Single-image Docker archive with two tags.
- Important symbols/configuration: one manifest entry with `RepoTags=["pretty-empty:latest","example.com/empty:latest"]`.
- Dependencies: docker-archive schema; `xz`.
- Integration role: Indirect fixture for multi-tag-on-single-image import behavior; no direct e2e reference found.
- Risks: Ambiguity around default chosen tag can vary across tooling.
- Study notes: Useful to isolate “multiple names, one image ID” semantics.

## `sources/virtualization-containers/podman/test/e2e/testdata/docker-unnamed.tar.xz`
- Purpose: Docker archive fixture with no tag metadata.
- Important symbols/configuration: `manifest.json` contains `RepoTags: null`; no `repositories` member extracted.
- Dependencies: docker-archive parser handling of unnamed images; `xz`.
- Integration role: Indirect negative-path fixture for tag-less imports; no direct e2e reference found.
- Risks: Client UX may differ (ID-only loads, no named reference) across local/remote modes.
- Study notes: Important edge case for fallback naming logic.

## `sources/virtualization-containers/podman/test/e2e/testdata/oci-name-only.tar.gz`
- Purpose: OCI archive fixture with local-style ref name.
- Important symbols/configuration: `index.json` annotation `org.opencontainers.image.ref.name="pretty-empty:latest"`.
- Dependencies: OCI image-layout (`oci-layout`, `index.json`, blobs), `gzip`.
- Integration role: Indirect OCI ref-name fixture; no direct reference found in current e2e grep.
- Risks: Annotation-driven naming may be ignored by some import paths.
- Study notes: OCI equivalent of docker “name-only” case.

## `sources/virtualization-containers/podman/test/e2e/testdata/oci-non-docker-name.tar.gz`
- Purpose: OCI archive with intentionally invalid Docker-style name for validation behavior.
- Important symbols/configuration: `org.opencontainers.image.ref.name="UPPERCASE-IS-INVALID"`.
- Dependencies: OCI layout + `gzip`.
- Integration role: Indirect invalid-name fixture; no direct e2e reference found.
- Risks: Different validators may accept/reject uppercase differently; potential portability variance.
- Study notes: Valuable for strictness checks in OCI->Docker reference translation paths.

## `sources/virtualization-containers/podman/test/e2e/testdata/oci-registry-name.tar.gz`
- Purpose: OCI archive with registry-qualified ref name.
- Important symbols/configuration: `org.opencontainers.image.ref.name="example.com/empty:latest"`.
- Dependencies: OCI layout + `gzip`.
- Integration role: Indirect OCI FQIN fixture; no direct e2e reference found.
- Risks: Registry domain parsing and canonicalization differences.
- Study notes: Complements `oci-name-only` for qualification behavior.

## `sources/virtualization-containers/podman/test/e2e/testdata/oci-unnamed.tar.gz`
- Purpose: OCI archive lacking ref-name annotation.
- Important symbols/configuration: `index.json` manifest entry has no `org.opencontainers.image.ref.name`.
- Dependencies: OCI layout + `gzip`.
- Integration role: Indirect unnamed-OCI fixture; no direct e2e reference found.
- Risks: Import may result in digest-only references; downstream tests may depend on implicit naming.
- Study notes: Edge case for fallback naming in OCI archive import.

## `sources/virtualization-containers/podman/test/e2e/testdata/registries.conf`
- Purpose: Test registry short-name policy fixture.
- Important symbols/configuration: `short-name-mode="enforcing"` and alias `"busybox"="docker.io/library/busybox"`.
- Dependencies: containers/image `registries.conf` parsing.
- Integration role: Similar config is set globally in suite setup via `CONTAINERS_REGISTRIES_CONF`; this exact testdata file is not directly referenced in e2e grep.
- Risks: Enforcing mode can cause failures if aliases/search registries are incomplete.
- Study notes: Critical for deterministic short-name resolution tests.

## `sources/virtualization-containers/podman/test/e2e/testdata/sequoia-key.pub`
- Purpose: Public PGP key used for signature verification and Sequoia-based signing tests.
- Important symbols/configuration: Armored PGP key block; paired with fingerprint constant `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229` in tests.
- Dependencies: GPG/Sequoia tooling and policy engine support for `signedBy`/GPG keys.
- Integration role: Referenced by `generatePolicyFile(...)` consumers in `push_test.go` and `save_test.go`.
- Risks: Expired/rotated test keys would break signature validation paths.
- Study notes: Distinct from sigstore keypair; used in simple-signing/Sequoia flows.

## `sources/virtualization-containers/podman/test/e2e/testdata/sigstore-key.key`
- Purpose: Encrypted Cosign private key for sigstore signing tests.
- Important symbols/configuration: PEM block `ENCRYPTED COSIGN PRIVATE KEY`.
- Dependencies: Cosign key handling; passphrase file.
- Integration role: Used by `podman push --sign-by-sigstore-private-key`.
- Risks: Secret-in-repo (test-only) and accidental misuse outside test context.
- Study notes: Must match `sigstore-key.pub` verification key.

## `sources/virtualization-containers/podman/test/e2e/testdata/sigstore-key.key.pass`
- Purpose: Passphrase file for encrypted sigstore private key.
- Important symbols/configuration: plaintext `sigstore pass`.
- Dependencies: CLI support for `--sign-passphrase-file` and YAML param loader.
- Integration role: Used directly in push tests and indirectly via signing params YAML.
- Risks: Plaintext secret in repository; acceptable for fixture, unsafe pattern for production.
- Study notes: Keeps tests non-interactive.

## `sources/virtualization-containers/podman/test/e2e/testdata/sigstore-key.pub`
- Purpose: Public key used by signature policy for sigstore verification.
- Important symbols/configuration: PEM public key.
- Dependencies: policy transport rule `type: sigstoreSigned`.
- Integration role: Referenced in generated policy JSON (`keyPath: testdata/sigstore-key.pub`) for `sigstore-signed*` repos.
- Risks: Key mismatch with private key causes false-negative signature verification.
- Study notes: Shared verifier key across both direct-key and params-file signing modes.

## `sources/virtualization-containers/podman/test/e2e/testdata/sigstore-registries.d-fragment.yaml`
- Purpose: Registries.d fragment enabling sigstore attachment lookup and lookaside path.
- Important symbols/configuration: `use-sigstore-attachments: true` for two repos; `lookaside: file://@lookasideDir@` placeholder for Sequoia/simple-signing path.
- Dependencies: `/etc/containers/registries.d` config and runtime substitution of `@lookasideDir@`.
- Integration role: Read and templated in `push_test.go`, then written as temporary system registries.d addition.
- Risks: Requires writable `/etc/containers/registries.d`; test skips when unavailable.
- Study notes: Bridges per-repo signature transport behavior into runtime config.

## `sources/virtualization-containers/podman/test/e2e/testdata/sigstore-signing-params.yaml`
- Purpose: Parameter file for `--sign-by-sigstore` command mode.
- Important symbols/configuration: `privateKeyFile` and `privateKeyPassphraseFile` fields.
- Dependencies: Podman/YAML loader for sigstore signing params.
- Integration role: Used in `push_test.go` to exercise params-driven signing path.
- Risks: Relative paths are context-sensitive to working directory.
- Study notes: Validates ergonomic signing configuration alternative to explicit CLI flags.

## `sources/virtualization-containers/podman/test/e2e/testdata/tls-details-1.3.yaml`
- Purpose: TLS policy fixture requiring TLS 1.3 minimum.
- Important symbols/configuration: `minVersion: "1.3"`.
- Dependencies: `--tls-details` plumbing into client and service TLS config.
- Integration role: Used in `tls_test.go` matrix; expected failure against TLS1.2-only server and success otherwise.
- Risks: Behavior may shift with Go TLS defaults/version support changes.
- Study notes: Baseline protocol-floor enforcement case.

## `sources/virtualization-containers/podman/test/e2e/testdata/tls-details-anything.yaml`
- Purpose: Empty TLS details fixture representing default/unspecified policy.
- Important symbols/configuration: `{}` (no fields).
- Dependencies: YAML parsing with zero-value config.
- Integration role: Used in `tls_test.go`; expected to connect to all test server variants.
- Risks: If defaults tighten upstream, this may stop being universally permissive.
- Study notes: Control case for the TLS matrix.

## `sources/virtualization-containers/podman/test/e2e/testdata/tls-details-pqc-only.yaml`
- Purpose: TLS policy fixture for TLS1.3 + PQC hybrid named group only.
- Important symbols/configuration: `minVersion: "1.3"`, `namedGroups: ["X25519MLKEM768"]`.
- Dependencies: Go TLS support for `X25519MLKEM768` and Podman pass-through of named groups.
- Integration role: Used in `tls_test.go`; expected handshake failure with non-PQC TLS1.3 server, success with PQC-capable server.
- Risks: High environment sensitivity (Go/runtime crypto support); prone to platform/version-specific flakiness.
- Study notes: Advanced coverage for post-quantum negotiation constraints.

