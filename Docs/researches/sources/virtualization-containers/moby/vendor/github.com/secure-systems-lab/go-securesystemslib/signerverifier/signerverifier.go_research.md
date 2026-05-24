# Research: sources/virtualization-containers/moby/vendor/github.com/secure-systems-lab/go-securesystemslib/signerverifier/signerverifier.go

Source group: `group-033919-3a7e03759fc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `ecdsa.go`
- **Purpose**: Implements ECDSA-backed `SignerVerifier` behavior (sign, verify, key metadata/public key exposure) and legacy file-based key loading for securesystemslib key format.
- **Important symbols/config**: `ECDSAKeyType`, `ECDSAKeyScheme`; `ECDSASignerVerifier{keyID, curveSize, private, public}`; `NewECDSASignerVerifierFromSSLibKey`; `Sign`; `Verify`; `getECDSAHashedData`.
- **Dependencies**: Go crypto primitives (`ecdsa`, `rand`, `sha256`, `sha512`), local helpers `decodeAndParsePEM`, `hashBeforeSigning`, `LoadKeyFromSSLibBytes`, and shared errors (`ErrInvalidKey`, `ErrNotPrivateKey`, `ErrSignatureVerificationFailed`).
- **Integration role**: One of the algorithm-specific adapters under `signerverifier`, converting `SSLibKey` material into runtime signer/verifier for DSSE-style call sites.
- **Risks/edge cases**: Type assertions from parsed keys (e.g., `.(*ecdsa.PublicKey)`) can panic if serialized key type mismatches declared usage; hash selection is curve-size driven and silently returns empty slice only on logically unreachable default path; deprecated loader keeps compatibility but extends old format surface.
- **Study notes**: Hash policy maps curve strength to digest (`<=256 -> SHA-256`, `<=384 -> SHA-384`, `>384 -> SHA-512`), and signatures use ASN.1 encoding via `ecdsa.SignASN1`/`VerifyASN1`.

## `ed25519.go`
- **Purpose**: Implements Ed25519 signer/verifier and compatibility loading from securesystemslib key JSON representation.
- **Important symbols/config**: `ED25519KeyType`; `ED25519SignerVerifier{keyID, private, public}`; `NewED25519SignerVerifierFromSSLibKey`; `Sign`; `Verify`; `LoadED25519KeyFromFile`.
- **Dependencies**: `crypto/ed25519`, `encoding/hex`, local `LoadKeyFromSSLibBytes`, shared errors.
- **Integration role**: Ed25519 variant of the same `SignerVerifier` abstraction, used where key type/scheme is `ed25519`.
- **Risks/edge cases**: Accepts private key in two encodings (full 64-byte or 32-byte seed-like half from python-securesystemslib) and auto-appends public bytes; malformed lengths beyond those assumptions are not explicitly validated here and rely on downstream signing behavior; deprecated file loader retains legacy format dependency.
- **Study notes**: Unlike RSA/ECDSA paths, this file treats key material as hex strings instead of PEM.

## `rsa.go`
- **Purpose**: Implements RSA-PSS signer/verifier and RSA key-loading helpers from PEM or legacy serialized forms.
- **Important symbols/config**: `RSAKeyType`, `RSAKeyScheme`, `RSAPrivateKeyPEM`; `RSAPSSSignerVerifier`; `NewRSAPSSSignerVerifierFromSSLibKey`; `Sign`/`Verify` using `rsa.PSSOptions{SaltLength: sha256.Size, Hash: SHA256}`; `LoadRSAPSSKeyFromBytes`; `marshalAndGeneratePEM`.
- **Dependencies**: `crypto/rsa`, `crypto/sha256`, `crypto/x509`, local `decodeAndParsePEM`, `generatePEMBlock`, `calculateKeyID`.
- **Integration role**: RSA implementation path and compatibility bridge for older “RSA PEM-oriented” loading APIs.
- **Risks/edge cases**: Multiple type assertions after PEM parsing can panic if unexpected key objects are passed; PSS parameters are fixed (good for determinism/interoperability, less flexible for policy changes); deprecated APIs still actively route legacy workflows.
- **Study notes**: `LoadRSAPSSKeyFromBytes` can ingest either public or private PEM and always emits `SSLibKey` with PEM-encoded public key plus optional private block and computed keyid.

## `signerverifier.go`
- **Purpose**: Defines shared key model (`SSLibKey`, `KeyVal`), package-wide errors/constants, and central `LoadKey` dispatcher from PEM bytes to normalized `SSLibKey`.
- **Important symbols/config**: `KeyIDHashAlgorithms = ["sha256","sha512"]`; error vars; PEM labels `PublicKeyPEM`/`PrivateKeyPEM`; `LoadKey` switch over parsed key runtime type.
- **Dependencies**: `crypto/x509`, concrete key types (`rsa`, `ecdsa`, `ed25519`), `hex`, `strings`, and local parsing/keyid helpers.
- **Integration role**: Core normalization layer all algorithm-specific constructors/loaders rely on for consistent key metadata and keyid generation.
- **Risks/edge cases**: Scheme/type mapping is hardcoded and may drift if new algorithms are added elsewhere; canonical keyid depends on `calculateKeyID` semantics (public-only material); unknown parsed key types are rejected with `ErrUnknownKeyType`.
- **Study notes**: PEM input is accepted for all currently supported key types, but encoded output differs by algorithm (`PEM` for RSA/ECDSA, hex for Ed25519).

## `utils.go`
- **Purpose**: Provides low-level utilities: legacy SSLib JSON loading, keyid calculation, PEM generation/decoding, key parsing across multiple formats, and hashing helper.
- **Important symbols/config**: `ErrNoPEMBlock`, `ErrFailedPEMParsing`; `LoadKeyFromSSLibBytes`; `calculateKeyID`; `decodeAndParsePEM`; `parsePEMKey`; `hashBeforeSigning`.
- **Dependencies**: `encoding/pem`, `encoding/json`, `crypto/x509`, `crypto/sha256`, canonical JSON package `github.com/secure-systems-lab/go-securesystemslib/cjson`.
- **Integration role**: Shared plumbing consumed by all algorithm files; critical for parsing interoperability and stable keyid derivation.
- **Risks/edge cases**: `LoadKeyFromSSLibBytes` falls back to RSA-PEM loader on JSON unmarshal failure, which can blur format error provenance; `hashBeforeSigning` ignores `Write` error (acceptable for standard hash implementations but implicit assumption); key parsing order (PKCS8 -> PKCS1 -> PKIX -> EC private) determines interpretation precedence.
- **Study notes**: `calculateKeyID` hashes canonical JSON containing only public key material plus metadata, so private-key presence does not affect keyid.

