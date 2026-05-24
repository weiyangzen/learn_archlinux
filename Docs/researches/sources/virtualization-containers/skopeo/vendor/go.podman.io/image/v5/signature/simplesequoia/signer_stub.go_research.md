# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simplesequoia/signer_stub.go

Source group: `group-037536-57a4dbd22dc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simplesequoia/mechanism.go`
**Purpose**
- Provides a narrow adapter (`sequoiaSigningOnlyMechanism`) around `*sequoia.SigningMechanism` so existing simple-signing code can call `SignWithPassphrase` through a broader signing interface.

**Important symbols/config**
- Build tag: `//go:build containers_image_sequoia` (only compiled when Sequoia support is enabled).
- `sequoiaSigningOnlyMechanism.inner`: delegated implementation target.
- Implemented method: `SignWithPassphrase(...)` delegates to `inner`.
- All other interface-like methods (`Close`, `SupportsSigning`, `Sign`, `Verify`, `UntrustedSignatureContents`) intentionally `panic("Should never be called")`.

**Dependencies**
- `go.podman.io/image/v5/signature/internal/sequoia` (`SigningMechanism`).

**Integration role**
- Used as an indirection layer in signing flow so `signature.SignDockerManifestWithOptions` can be invoked with only passphrase-signing behavior exposed.

**Risks**
- Runtime panic risk if call paths expand and invoke currently unimplemented methods.
- Maintenance fragility: relies on implicit guarantee that only `SignWithPassphrase` is needed.

**Study notes**
- `FIXME` comments explicitly signal technical debt and likely future API cleanup.
- Good checkpoint: locate all call sites of this mechanism to validate “never called” assumptions.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simplesequoia/options.go`
**Purpose**
- Defines option pattern for configuring `simpleSequoiaSigner` construction (`NewSigner` options).

**Important symbols/config**
- `type Option func(*simpleSequoiaSigner) error`.
- `WithSequoiaHome(string)`: sets keyring/home directory.
- `WithKeyFingerprint(string)`: sets signing key identity.
- `WithPassphrase(string)`: sets passphrase and rejects `\n`.

**Dependencies**
- Standard library only: `errors`, `strings`.

**Integration role**
- Input validation/config wiring layer for `NewSigner`; makes signer construction extensible without changing constructor signature.

**Risks**
- `WithPassphrase` newline restriction is compatibility-driven (comment references gpgme behavior), not Sequoia-native necessity; could surprise callers.
- Minimal validation: key fingerprint format is not checked here.

**Study notes**
- Comments indicate the newline check is likely temporary and tied to current stack shape.
- Option functions mutate internal struct directly; easy to extend with additional options later.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simplesequoia/signer.go`
**Purpose**
- Main Sequoia-backed implementation of simple-signing signer (`signer.SignerImplementation`) when Sequoia build tag is enabled.

**Important symbols/config**
- Build tag: `//go:build containers_image_sequoia`.
- `simpleSequoiaSigner` fields:
  - `mech *sequoia.SigningMechanism`
  - `sequoiaHome`, `keyFingerprint`, `passphrase`
- `NewSigner(opts ...Option)`:
  - applies options
  - enforces non-empty `keyFingerprint`
  - calls `sequoia.Init()`
  - constructs mechanism via `sequoia.NewMechanismFromDirectory`
  - returns wrapped signer via `internalSigner.NewSigner(&s)`
- `ProgressMessage()`: fixed UI/log message.
- `SignImageManifest(...)`:
  - rejects name-only refs (must have tag or digest)
  - wraps mechanism with `sequoiaSigningOnlyMechanism`
  - calls `signature.SignDockerManifestWithOptions(..., Passphrase: s.passphrase)`
  - returns `internalSig.SimpleSigningFromBlob(...)`
- `Close()` delegates to mechanism close.

**Dependencies**
- External/internal image-signing stack:
  - `docker/reference`
  - `internal/signature`, `internal/signer`
  - `signature`, `signature/signer`
  - `signature/internal/sequoia`
- `context`, `errors`, `fmt`.

**Integration role**
- Bridges signer framework to Sequoia for “simple signing” image manifest signatures.
- Performs key option enforcement and signing-format conversion to internal signature type.

**Risks**
- Deferred cleanup path marked unreachable in coverage comments; resource cleanup assumptions may be undertested.
- Key lookup/unlock is deferred until sign time (not eagerly validated), so failures may occur late.
- Relies on panic-prone wrapper from `mechanism.go` if interface usage changes.
- `ctx` argument is accepted but not directly used in function body (possible cancellation propagation gap depending on downstream APIs).

**Study notes**
- Error messages are explicit and user-facing (missing key identity, invalid reference state, Sequoia init issues).
- Useful follow-up: inspect `signature.SignDockerManifestWithOptions` contract to verify which mechanism methods it may call.

---

### `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/simplesequoia/signer_stub.go`
**Purpose**
- Non-Sequoia build fallback that preserves API shape but disables functionality.

**Important symbols/config**
- Build tag: `//go:build !containers_image_sequoia`.
- Defines same `simpleSequoiaSigner` fields for option compatibility.
- `NewSigner(opts ...Option)` always returns error: `"Sequoia-PGP support is not enabled in this build"`.

**Dependencies**
- `errors`
- `go.podman.io/image/v5/signature/signer` (return type only).

**Integration role**
- Ensures consumers can compile regardless of build flags while getting deterministic runtime failure when feature is unavailable.

**Risks**
- Feature availability is compile-time gated; callers must handle this runtime error path if binaries vary by build config.

**Study notes**
- Stub mirrors real struct fields so option functions compile uniformly across build variants.

