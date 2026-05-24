# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tlog/entry.go

Source group: `group-033959-55842080348a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/sigstore-go/pkg/tlog/entry.go`

### Purpose
Implements Sigstore transparency log entry parsing, normalization, field access, and verification for both Rekor v1 (legacy JSON types) and Rekor v2 (rekor-tiles protobuf types). It provides a single `Entry` abstraction used to validate structure, extract signature/key material, and verify inclusion/checkpoint/SET proofs.

### Important Symbols / Configuration
- `type Entry`
  - Dual representation: `rekorV1Entry types.EntryImpl` and `rekorV2Entry *rekortilespb.Entry`.
  - Holds raw protobuf TLog object `tle *v1.TransparencyLogEntry` plus cached `signedEntryTimestamp`.
- Constructors/parsers:
  - `NewEntry(...)` and `ParseEntry(...)`: **deprecated**, Rekor v1 only.
  - `NewTlogEntry(...)` and `ParseTransparencyLogEntry(...)`: current path, supports v1 + v2.
- Validation:
  - `ValidateEntry(...)` dispatches by concrete entry kind/version.
  - v2 helpers: `validateHashedRekordV002Entry`, `validateDSSEV002Entry`.
- Verification:
  - `VerifyInclusion(...)`: Rekor v1-style inclusion + checkpoint signature.
  - `VerifyCheckpointAndInclusion(...)`: unified v1/v2 verification via rekor-tiles/note verifier.
  - `VerifySET(...)`: verifies Signed Entry Timestamp payload against trusted log keys and key validity windows.
- Errors/constants:
  - `ErrNilValue`, `ErrInvalidRekorV2Entry`.
  - `RekorPayload` defines canonical payload format hashed/signed in SET verification.

### Dependencies
- Rekor v1 stack: `github.com/sigstore/rekor/pkg/generated/models`, `types`, `verify`, specific entry versions (`dsse`, `hashedrekord`, `intoto`).
- Rekor v2 stack: `rekor-tiles` protobuf (`rekortilespb`), note/verifier/inclusion verification packages.
- Sigstore/root trust: `github.com/sigstore/sigstore-go/pkg/root`, `sigstore/pkg/signature`.
- Encoding/crypto: `protojson`, canonical JSON transform, `x509`, `ecdsa`, `sha256`, base64/hex.

### Integration Role
Acts as a compatibility bridge during Rekor format transition:
- Converts wire `v1.TransparencyLogEntry` into typed entry structures.
- Exposes normalized accessors (`Signature`, `PublicKey`, `LogIndex`, `IntegratedTime`).
- Centralizes proof verification behavior so callers can use one API regardless of v1/v2 body format.

### Risks / Edge Cases
- `PublicKey()` dereferences `pem.Decode` result without nil check in v1 path; malformed PEM can panic (`certBlock.Bytes`).
- `HasInclusionPromise()` returns `entry.signedEntryTimestamp != nil`; empty-but-non-nil slice semantics may be surprising.
- `ValidateEntry` for v2 validates only selected fields and only first DSSE signature verifier.
- `VerifySET` requires ECDSA key type and specific payload canonicalization; key-ID string/hex conversions are easy to misuse across callers.
- `ParseEntry` requires `IntegratedTime != 0`; `ParseTransparencyLogEntry` allows zero, so behavior differs between deprecated/current APIs.

### Study Notes
- Prefer `ParseTransparencyLogEntry` + `VerifyCheckpointAndInclusion` for current codepaths.
- Deprecated v1-only functions remain for backward compatibility; migration should avoid new usage.
- The file is a high-value audit point for trust and parsing hardening (nil checks, malformed PEM handling, multi-signature semantics).

