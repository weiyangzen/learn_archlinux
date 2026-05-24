# Research: sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/README.md

Source group: `group-033498-d65395198b79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/.gitignore`
- **Purpose:** Keeps Go coverage artifacts (`*.out`) out of version control.
- **Important symbols/config:** Single pattern `*.out` (matches default `go test -coverprofile` outputs like `coverage.out`).
- **Dependencies:** Tied to Go tooling conventions.
- **Integration role:** Supports clean vendored tree hygiene during local testing.
- **Risks:** Broad pattern may ignore non-coverage `.out` files if ever introduced.
- **Study notes:** Matches `Makefile` default `COVERAGE_REPORT ?= coverage.out`.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for this vendored library.
- **Important symbols/config:** Standard Apache-2.0 grants, redistribution conditions, patent clause, warranty disclaimer.
- **Dependencies:** Legal dependency for downstream redistribution/compliance.
- **Integration role:** Enables Moby to vendor and distribute `sshsig` under permissive terms with notice obligations.
- **Risks:** Compliance risk if NOTICE/attribution obligations are mishandled in repackaging.
- **Study notes:** No custom license modifications; appears stock Apache-2.0 text.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/Makefile`
- **Purpose:** Local developer automation for formatting, vetting, and testing.
- **Important symbols/config:**
  - `COVERAGE_REPORT ?= coverage.out`
  - Targets: `help`, `all`, `test` (`-race` + coverage), `fmt`, `vet`.
- **Dependencies:** Requires Go toolchain (`go test`, `go fmt`, `go vet`) and `awk` for help text.
- **Integration role:** Upstream project QA workflow; not directly used by Moby runtime.
- **Risks:** `go test -race` can be slow/non-portable on some environments.
- **Study notes:** Helpful for validating vendored updates before import.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/README.md`
- **Purpose:** Documents feature set and protocol behavior guarantees of the library.
- **Important symbols/config:** Highlights strictness around namespace, RSA algo (`rsa-sha2-512`), `io.Reader` APIs, and PEM armor helpers.
- **Dependencies:** References OpenSSH protocol docs and related Go implementations.
- **Integration role:** Defines expected semantics for consumers using sign/verify/armor APIs.
- **Risks:** Doc links pin to specific OpenSSH tag versions; behavior expectations may drift if protocol evolves.
- **Study notes:** Explicitly calls out compatibility behavior: signing requires namespace, verify can be namespace-loose only if caller chooses.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/armor.go`
- **Purpose:** Converts `Signature` to/from PEM-armored representation.
- **Important symbols/config:**
  - `PEMType = "SSH SIGNATURE"`
  - `Armor(*Signature) []byte`
  - `Unarmor([]byte) (*Signature, error)` with PEM type check + `ParseSignature`.
- **Dependencies:** `encoding/pem`, local `Signature.Marshal`, `ParseSignature`.
- **Integration role:** Interop path for storage/transmission in text-safe format.
- **Risks:** `Armor` does no pre-validation; malformed `Signature` can still be serialized and fail later.
- **Study notes:** `Unarmor` returns clear errors for invalid block/type, then defers full structural validation to parser.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/doc.go`
- **Purpose:** Package-level documentation for `sshsig`.
- **Important symbols/config:** Declares package intent and protocol reference URL.
- **Dependencies:** None at runtime.
- **Integration role:** Go doc entrypoint for consumers.
- **Risks:** Mentions OpenSSH `V_9_3_P1` while several source comments cite `V_9_2_P1`; potential doc/version inconsistency.
- **Study notes:** Pure metadata file, no executable logic.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/hash.go`
- **Purpose:** Defines allowed hash algorithms and validation/instantiation helpers.
- **Important symbols/config:**
  - `HashAlgorithm` type and constants `HashSHA256`, `HashSHA512`
  - `supportedHashAlgorithms` map to `crypto.Hash`
  - Errors: `ErrUnsupportedHashAlgorithm`, `ErrUnavailableHashAlgorithm`
  - Methods: `Supported`, `Available`, `Hash`, `String`
  - `SupportedHashAlgorithms()`.
- **Dependencies:** `crypto`, `hash`, protocol constraints.
- **Integration role:** Shared guardrail for both signing and verification parameter correctness.
- **Risks:** `Hash()` panics on invalid/unset algorithm; callers must validate first (library does internally).
- **Study notes:** `SupportedHashAlgorithms()` iterates map keys, so returned order is non-deterministic.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/sign.go`
- **Purpose:** Core signature creation and wire-format parse/marshal logic.
- **Important symbols/config:**
  - `Signature` struct fields: version, pubkey, namespace, hash algo, SSH signature blob.
  - `ErrMissingNamespace`
  - `Marshal`, `ParseSignature`, `Sign`, `SignWithRand`.
  - RSA enforcement: only `rsa-sha2-256`/`rsa-sha2-512` accepted on parse; signing chooses `rsa-sha2-512`.
- **Dependencies:** `golang.org/x/crypto/ssh`, local `blob`, `signedData`, hash helpers, crypto rand.
- **Integration role:** Main producer/consumer of protocol-conformant signatures used by external callers.
- **Risks:**
  - `SignWithRand` requires `ssh.AlgorithmSigner` for RSA path; non-conforming signers fail.
  - Namespace hard requirement may break compatibility with loose producers if caller expectations differ.
- **Study notes:** Uses `io.Reader` input, enabling streaming/large payload hashing without full buffering.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/verify.go`
- **Purpose:** Verifies that a message matches a `Signature` under a given public key, hash algorithm, and namespace.
- **Important symbols/config:**
  - Errors: `ErrPublicKeyMismatch`, `ErrNamespaceMismatch`
  - `Verify(m, sig, pub, h, namespace)`.
  - Pre-checks fingerprint and namespace before cryptographic verify.
- **Dependencies:** `golang.org/x/crypto/ssh`, local `signedData`, hash helpers.
- **Integration role:** Main validation entrypoint for consumers after parse/unarmor.
- **Risks:**
  - Strict namespace equality check means caller must pass exactly expected namespace; empty/optional behavior depends on caller inputs.
  - Fingerprint pre-check is convenience/error-quality check; not a replacement for cryptographic verification (which still runs after).
- **Study notes:** Verification uses caller-supplied `h`; mismatch with signature-declared hash will fail during `pub.Verify`.

## `sources/virtualization-containers/moby/vendor/github.com/hiddeco/sshsig/wire.go`
- **Purpose:** Implements low-level SSHSIG wire structures, constants, marshaling, and structural validation.
- **Important symbols/config:**
  - `sigVersion = 1`
  - `magicPreamble = "SSHSIG"`
  - Errors: `ErrUnsupportedSignatureVersion`, `ErrInvalidMagicPreamble`
  - Types: `signedData`, `blob`
  - Methods: `signedData.Marshal`, `blob.Validate`, `blob.Marshal`.
- **Dependencies:** `golang.org/x/crypto/ssh`, local `HashAlgorithm.Supported`.
- **Integration role:** Foundation for `Sign`/`ParseSignature` correctness and protocol compliance.
- **Risks:** `Validate` checks version/preamble/hash-algo support only; semantic validation (e.g., key/signature consistency) is performed elsewhere.
- **Study notes:** `signedData` includes reserved field and magic preamble exactly to avoid cross-protocol signature confusion per OpenSSH spec.

