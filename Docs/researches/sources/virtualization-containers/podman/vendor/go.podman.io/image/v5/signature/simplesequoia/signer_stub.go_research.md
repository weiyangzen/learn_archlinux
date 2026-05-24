# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/signer_stub.go

Source group: `group-035728-a46c066c04f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/mechanism.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/mechanism.go)
- Purpose: Thin adapter that satisfies a broader signing interface while intentionally exposing only `SignWithPassphrase` for Sequoia-backed simple signing.
- Important symbols/configuration: Build tag `containers_image_sequoia`; `sequoiaSigningOnlyMechanism{inner *sequoia.SigningMechanism}`; all non-needed interface methods `panic("Should never be called")`.
- Dependencies: `go.podman.io/image/v5/signature/internal/sequoia`.
- Integration role: Passed into higher-level simple-signing flow so existing API can call `SignWithPassphrase` without redesigning full mechanism interfaces.
- Risks: Runtime panics if call paths ever invoke `Close`, `SupportsSigning`, `Sign`, `Verify`, or `UntrustedSignatureContents`; correctness depends on strict upstream call discipline.
- Study notes: This is explicit technical debt (FIXME). Good place to watch if interface refactors remove this “signing-only wrapper” indirection.

## [sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/options.go)
- Purpose: Functional options API for configuring `simpleSequoiaSigner`.
- Important symbols/configuration: `type Option func(*simpleSequoiaSigner) error`; `WithSequoiaHome`, `WithKeyFingerprint`, `WithPassphrase`.
- Dependencies: Standard library `errors`, `strings`.
- Integration role: Option closures mutate signer fields before `NewSigner` validation/initialization.
- Risks: `WithPassphrase` rejects newline-containing passphrases for behavior parity with gpgme path; could surprise users and is marked FIXME as legacy call-stack constraint.
- Study notes: No validation for fingerprint format or home path here; validation is mostly deferred to signer init/sequoia mechanism creation.

## [sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/signer.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/signer.go)
- Purpose: Main Sequoia-enabled implementation that creates Podman “simple signing” image signatures.
- Important symbols/configuration: Build tag `containers_image_sequoia`; struct fields `mech`, `sequoiaHome`, `keyFingerprint`, `passphrase`; `NewSigner`, `SignImageManifest`, `Close`, `ProgressMessage`.
- Dependencies: `reference` parsing/validation, internal signature wrappers (`internal/signature`, `internal/signer`), public `signature` package signing API, Sequoia internals (`Init`, `NewMechanismFromDirectory`).
- Integration role: Converts options into a live signer, enforces key presence, initializes Sequoia runtime, signs manifests via `signature.SignDockerManifestWithOptions`, returns `internalSig.SimpleSigningFromBlob`.
- Risks: Name-only references are rejected (must include tag/digest); deferred cleanup path marked practically unreachable; key lookup/unlock is deferred until signing (not preflighted), so failures may appear late.
- Study notes: The wrapper `sequoiaSigningOnlyMechanism` is instantiated per sign call to satisfy expected signing mechanism type while only delegating passphrase-based signing.

## [sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/signer_stub.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/simplesequoia/signer_stub.go)
- Purpose: Non-Sequoia build fallback that keeps API surface compilable but disabled.
- Important symbols/configuration: Build tag `!containers_image_sequoia`; mirrored `simpleSequoiaSigner` fields for option compatibility; `NewSigner` always errors.
- Dependencies: `errors`, `go.podman.io/image/v5/signature/signer`.
- Integration role: Ensures callers can compile across builds; runtime clearly reports missing Sequoia feature.
- Risks: Feature gating is runtime-visible only when `NewSigner` is called; callers need to handle deterministic “not enabled” error.
- Study notes: This stub preserves option function compatibility without conditional compilation spread into callers.

