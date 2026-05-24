# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/CODE-OF-CONDUCT.md

Source group: `group-028814-1386f65f22fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/.gitignore`
- Purpose: Ignores editor backup files ending in `~`.
- Important symbols/configuration: Single pattern `*~`.
- Dependencies: Git ignore semantics only.
- Integration role: Keeps vendored `ocicrypt` tree clean from transient local edits.
- Risks: Minimal; could hide intentionally created files that end with `~`.
- Study notes: No build/runtime effect.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/.golangci.yml`
- Purpose: Lint policy for `ocicrypt`.
- Important symbols/configuration: Enables `depguard`, `staticcheck`, `gofmt`, `goimports`, `revive`, `govet`, etc.; blocks `io/ioutil`; suppresses `staticcheck` `SA1019`; `revive` rules include `indent-error-flow`, `error-strings`.
- Dependencies: `golangci-lint` and configured linters.
- Integration role: Enforces code quality and style in upstream/vendored maintenance workflows.
- Risks: Deprecated APIs can still slip through because `SA1019` is disabled.
- Study notes: Useful to infer upstream coding standards and intentional compatibility exceptions.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/ADOPTERS.md`
- Purpose: Lists ecosystem adopters and in-progress adopters.
- Important symbols/configuration: Project links (`skopeo`, `buildah`, `containerd/imgcrypt`, `nerdctl`, etc.).
- Dependencies: None (documentation only).
- Integration role: Signals interoperability targets and ecosystem relevance.
- Risks: Can become stale; not authoritative for current adoption status.
- Study notes: Good pointer map for cross-project behavior comparison.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/CODE-OF-CONDUCT.md`
- Purpose: Delegates conduct policy to shared Containers community policy.
- Important symbols/configuration: Link to `containers/common` CoC.
- Dependencies: External policy document.
- Integration role: Governance metadata for contributors.
- Risks: Link drift if upstream path changes.
- Study notes: No runtime/code impact.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/LICENSE`
- Purpose: Apache-2.0 license terms for redistribution/use/contribution.
- Important symbols/configuration: Standard Apache clauses (patent grant, redistribution conditions, warranty disclaimer).
- Dependencies: Legal framework, not code.
- Integration role: Determines legal constraints for vendoring in containerd.
- Risks: Compliance risk if NOTICE/attribution obligations are ignored in downstream redistribution.
- Study notes: Confirms permissive licensing with explicit patent language.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/MAINTAINERS`
- Purpose: Lists active maintainers and contact emails.
- Important symbols/configuration: GitHub IDs + emails.
- Dependencies: None.
- Integration role: Escalation/contact surface for bugs and security coordination.
- Risks: Stale contacts can slow incident response.
- Study notes: Useful when tracing ownership of crypto behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/Makefile`
- Purpose: Defines developer automation targets.
- Important symbols/configuration: `check` (`golangci-lint run`), `build` (`go build ./...`), `vendor` (`go mod tidy`), `test`, `generate-protobuf` for `utils/keyprovider/keyprovider.proto`.
- Dependencies: Go toolchain, `golangci-lint`, `protoc` with Go gRPC plugin.
- Integration role: Encodes canonical local CI/build steps for this library.
- Risks: `vendor` target name is misleading in vendored contexts; `go mod tidy` mutates module state.
- Study notes: `generate-protobuf` indicates keyprovider gRPC contract is code-generated and should stay synchronized.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/README.md`
- Purpose: High-level contract for OCI image layer encryption/decryption library.
- Important symbols/configuration: Public APIs `EncryptLayer` and `DecryptLayer`; extensibility points `blockcipher.LayerBlockCipher` and `keywrap.KeyWrapper`; keyprovider extension.
- Dependencies: OCI image-spec annotations/descriptor model; internal `config`, `keywrap`, `blockcipher` packages.
- Integration role: Primary integration guidance for runtimes/build tools (containerd/cri-o/skopeo classes of consumers).
- Risks: Mentions risky spec-outside interface additions; consumers must correctly manage descriptor annotations themselves.
- Study notes: Clarifies boundary: library handles crypto machinery, caller handles OCI descriptor correctness.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/SECURITY.md`
- Purpose: Delegates security disclosure process to shared Containers security policy.
- Important symbols/configuration: Link to `containers/common` `SECURITY.md`.
- Dependencies: External policy document.
- Integration role: Security-reporting governance for vulnerabilities.
- Risks: External-link dependency for policy accuracy.
- Study notes: Pair with `MAINTAINERS` for practical reporting channels.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/encryption.go`
- Purpose: Core orchestration for encrypting/decrypting OCI layers and annotation-based key wrapping.
- Important symbols/configuration:
  - Global registries: `keyWrappers map[string]keywrap.KeyWrapper`, `keyWrapperAnnotations map[string]string`.
  - Registration API: `RegisterKeyWrapper`, lookup `GetKeyWrapper`.
  - Main flows: `EncryptLayer`, `DecryptLayer`.
  - Helper flows: `preWrapKeys`, `preUnwrapKey`, `decryptLayerKeyOptsData`, `getLayerPubOpts`, `commonEncryptLayer`, `commonDecryptLayer`, `FilterOutAnnotations`.
  - Default wrappers registered in `init()`: `pgp`, `jwe`, `pkcs7`, `pkcs11`, plus dynamic `provider.<name>` from keyprovider config.
  - Annotation key: `org.opencontainers.image.enc.pubopts`.
- Dependencies: Internal `blockcipher/config/keywrap` packages; wrapper impls (`jwe`, `pgp`, `pkcs11`, `pkcs7`, keyprovider); OCI descriptor type; `go-digest`; `logrus`; base64/JSON.
- Integration role: Central adapter between layer payload crypto and OCI descriptor annotations; used by runtime/build-tool consumers.
- Risks:
  - Uses global mutable maps in `init`/registration path; runtime mutation could be unsafe if modified concurrently.
  - Wrapper iteration is over Go maps, so order is non-deterministic (can affect which wrapper succeeds first when multiple annotations/keys exist).
  - Error aggregation is string-concatenated; diagnostic quality varies.
  - If no wrappers are registered, encryption/decryption hard-fails.
- Study notes:
  - Re-encryption path detects existing encryption annotations and re-wraps keys instead of re-encrypting payload.
  - `unwrapOnly` mode in `DecryptLayer` returns after unwrapping key opts (no payload decryption).

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/gpg.go`
- Purpose: GPG integration layer for key export, key lookup, recipient resolution, and interactive private-key acquisition for decryption workflows.
- Important symbols/configuration:
  - Version model: `GPGVersion` (`GPGv2`, `GPGv1`, `GPGVersionUndetermined`), `GuessGPGVersion`, `NewGPGClient`.
  - Interface: `GPGClient` with keyring read/export and recipient resolution methods.
  - Implementations: `gpgv1Client`, `gpgv2Client`.
  - Command runner: `runGPGGetOutput`.
  - Parsing helpers: `extractEmailFromDetails` (regex), `uint64ToStringArray`.
  - High-level flow: `GPGGetPrivateKey` scans layer descriptors’ PGP packets, checks vault/system keys, prompts via `term.ReadPassword`.
- Dependencies: External `gpg`/`gpg2` binaries; `golang.org/x/term`; OCI descriptor; `GetWrappedKeysMap` and keywrapper interfaces from same package.
- Integration role: Bridges OCI wrapped-key metadata and operator key material (local GPG or vault), supplying private keys/passwords for decrypt config construction.
- Risks:
  - Relies on CLI tools and interactive TTY; unsuitable for non-interactive environments unless vault path is used.
  - Error from `cmd.Wait` includes stderr text but not structured failure codes.
  - Regex for email extraction depends on specific GPG output format and locale.
  - Prompts print key details to stdout; may leak metadata in logs/automation.
- Study notes:
  - `gpgv2` uses `--pinentry-mode loopback --passphrase-fd 3` with pipe-based passphrase injection.
  - `mustFindKey` controls strictness: missing matching key becomes hard error with required key IDs listed.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/gpgvault.go`
- Purpose: In-memory vault abstraction for multiple secret keyrings, avoiding dependence on local GPG CLI/keyring at use time.
- Important symbols/configuration:
  - Interface `GPGVault`: add keyring bytes/files, lookup by key ID.
  - Implementation `gpgVault` stores parsed `openpgp.EntityList` plus raw key data.
  - Constructor `NewGPGVault`.
  - Lookup method `GetGPGPrivateKey` via `KeysByIdUsage(..., packet.KeyFlagEncryptCommunications)`.
- Dependencies: `golang.org/x/crypto/openpgp` and `openpgp/packet`; filesystem for file-based adds.
- Integration role: Optional key source consumed by `GPGGetPrivateKey` before local GPG client probing.
- Risks:
  - Depends on deprecated `openpgp` package family (long-term maintenance concern).
  - Keeps raw keyring bytes in memory, raising key-material exposure risk.
  - Lookup usage flag may miss keys if usage flags are non-standard.
- Study notes: Vault path supports non-interactive workflows and can avoid passphrase prompt path when pre-provisioned keys are present.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/reader.go`
- Purpose: Adapter converting `io.ReaderAt` into sequential `io.Reader`.
- Important symbols/configuration: `readerAtReader` struct with mutable `off`; `ReaderFromReaderAt`; `Read` delegates to `ReadAt` then advances offset.
- Dependencies: Go `io` package.
- Integration role: Utility to feed APIs requiring `io.Reader` from random-access sources.
- Risks:
  - Not concurrency-safe (shared mutable offset).
  - Error behavior mirrors underlying `ReadAt` semantics, including EOF handling subtleties.
- Study notes: Minimal helper, but important when wiring content stores/blobs that expose `ReaderAt` only.

