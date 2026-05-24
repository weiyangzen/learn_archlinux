# Research: sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/metadata.go

Source group: `group-034029-e2d2381830a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/errors.go`
- **Purpose:** Defines package-specific error types for TUF metadata operations, with category-style matching via `Is()` to support `errors.Is`.
- **Important symbols/config:** `ErrRepository`, `ErrDownload`, and specialized subtypes (`ErrUnsignedMetadata`, `ErrBadVersionNumber`, `ErrEqualVersionNumber`, `ErrExpiredMetadata`, `ErrLengthOrHashMismatch`, `ErrDownloadLengthMismatch`, `ErrDownloadHTTP`, plus `ErrValue`, `ErrType`, `ErrRuntime`).
- **Dependencies:** Only `fmt` from stdlib.
- **Integration role:** Establishes the error taxonomy used by marshal/verify/sign/path-selection logic across the metadata package.
- **Risks:** Subset logic in `Is()` is manual and easy to drift if new errors are added; message-only payloads may limit structured diagnostics.
- **Study notes:** Error hierarchy is semantic rather than inheritance-based; `errors.Is(err, &ErrRepository{})` can match several repository-side failures.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/keys.go`
- **Purpose:** Converts between TUF `Key` objects and Go crypto public keys, and computes canonical TUF key IDs.
- **Important symbols/config:** Key type/scheme constants; `(*Key).ToPublicKey()`, `KeyFromPublicKey()`, `(*Key).ID()`.
- **Dependencies:** `crypto/*`, `x509`, `encoding/hex`, `fmt`; external `cjson` (canonical encoding), `sigstore/cryptoutils` (PEM parse/emit).
- **Integration role:** Bridges serialized metadata keys and runtime verification/signing code; key ID generation is central to signature mapping.
- **Risks:** Supports only RSA/ECDSA/Ed25519 variants listed; unsupported types fail hard. `ID()` caches in mutable field `k.id`, so callers mutating key fields after first call can create stale IDs.
- **Study notes:** Handles compatibility for ECDSA keytype `"ecdsa"` vs spec-style `"ecdsa-sha2-nistp256"`.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/logger.go`
- **Purpose:** Provides minimal pluggable logging interface with discard-by-default behavior.
- **Important symbols/config:** `Logger` interface (`Info`, `Error`), global `log`, `DiscardLogger`, `SetLogger`, `GetLogger`.
- **Dependencies:** None.
- **Integration role:** Used throughout metadata constructors/verification/signing for observability without hard dependency on a specific logging framework.
- **Risks:** Global mutable logger has no synchronization; concurrent reconfiguration could race.
- **Study notes:** Interface mirrors a subset of logr-style APIs for easy adapter wrapping.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/marshal.go`
- **Purpose:** Custom JSON marshal/unmarshal for all TUF structures, preserving unknown fields for forward compatibility and enforcing some schema invariants.
- **Important symbols/config:** Per-type `MarshalJSON`/`UnmarshalJSON`; `Metadata[T].UnmarshalJSON` type switch; `DelegatedRole` mutual exclusion (`paths` vs `path_hash_prefixes`); `SuccinctRoles` `bit_length` validation (1..32); `HexBytes` JSON hex encoding/decoding.
- **Dependencies:** `encoding/json`, `encoding/hex`, `errors`, `fmt`.
- **Integration role:** Core serialization layer for reading/writing trusted metadata while retaining extension fields and deterministic field treatment.
- **Risks:** Generic unmarshal supports only 4 top-level metadata types; invalid combos are runtime errors. Unknown-field maps are shallow-copied.
- **Study notes:** `TargetsType.UnmarshalJSON` sets `TargetFiles.Path` from map key, so path context is reconstructed during decode.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/metadata.go`
- **Purpose:** Main operational logic: construct metadata objects, load/store bytes/files, sign, verify delegated signatures, validate expiry/hash/length, delegation path/bin routing, and key add/revoke workflows.
- **Important symbols/config:** Constructors (`Root/Snapshot/Timestamp/Targets`), I/O (`FromFile/FromBytes/ToBytes/ToFile`), `Sign`, `VerifyDelegate`, expiry checks, `TargetFiles.FromBytes/FromFile`, delegation helpers (`IsDelegatedPath`, `GetRolesForTarget`, succinct role binning), key management on `RootType`/`TargetsType`, `fromBytes/checkType/checkUniqueSignatures`.
- **Dependencies:** Broad stdlib crypto/hash/json/path/time utilities; external `cjson` and `sigstore/signature`.
- **Integration role:** Implements most TUF-client/repository metadata semantics used by higher-level update flows.
- **Risks:** `VerifyDelegate` silently logs failed per-key verification and continues (correct for threshold logic but can obscure root cause). Repeated type-switch blocks increase maintenance risk. Some TODOs note possible key-ID overwrite concerns.
- **Study notes:** Explicit RSA-PSS verifier path avoids accidental PKCS#1 verification; role ordering for target lookup is preserved to address delegation-order security concerns.

## `sources/virtualization-containers/moby/vendor/github.com/theupdateframework/go-tuf/v2/metadata/types.go`
- **Purpose:** Declares generic constraints, constants, and all core data models for TUF metadata documents.
- **Important symbols/config:** `Roles` type constraint, spec/version constants, role-name constants, structs (`Metadata`, `RootType`, `SnapshotType`, `TargetsType`, `TimestampType`, `Key`, `Role`, `Delegations`, `DelegatedRole`, `SuccinctRoles`, etc.), `HexBytes`, `Hashes`, `RoleResult`.
- **Dependencies:** `encoding/json`, `time`.
- **Integration role:** Schema backbone consumed by marshal, key conversion, and verification logic; defines JSON-facing contract and internal extension-field slots.
- **Risks:** Many fields are open maps/slices and rely on runtime validation elsewhere; `TOP_LEVEL_ROLE_NAMES` ordering is fixed and may matter if reused for iteration semantics.
- **Study notes:** `UnrecognizedFields` on nearly all structs is deliberate for forward-compatible round-tripping of unknown JSON fields.

