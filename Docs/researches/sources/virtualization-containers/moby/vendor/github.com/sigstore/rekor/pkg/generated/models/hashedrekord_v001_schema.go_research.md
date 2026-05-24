# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/hashedrekord_v001_schema.go

Source group: `group-033939-fadfb2681c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/alpine.go`
- **Purpose:** Top-level polymorphic Rekor entry model for `kind: "alpine"` with `apiVersion` and `spec`.
- **Important symbols/config:** `Alpine`, `Kind()/SetKind()`, custom `UnmarshalJSON` kind check, `Validate()` enforcing semver-like `apiVersion` regex and non-nil `spec`.
- **Dependencies:** `go-openapi` (`errors`, `validate`, `swag`, `strfmt`) + stdlib JSON/buffer/context.
- **Integration role:** One concrete `ProposedEntry` subtype consumed by Rekor API payload decoding.
- **Risks/study notes:** `Spec` is `AlpineSchema` (`any`), so structural checks are deferred elsewhere; generated `SetKind` is a no-op.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/alpine_schema.go`
- **Purpose:** Declares version-agnostic `AlpineSchema` alias.
- **Important symbols/config:** `type AlpineSchema any`.
- **Dependencies:** None beyond package.
- **Integration role:** Placeholder type used by `Alpine.Spec`.
- **Risks/study notes:** No compile-time schema enforcement at this layer; version-specific structs do actual validation.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/alpine_v001_schema.go`
- **Purpose:** Concrete schema for Alpine entry `v0.0.1`.
- **Important symbols/config:** `AlpineV001Schema`, nested `Package`, `PublicKey`, hash enum fixed to `sha256`, required-base64 key content.
- **Dependencies:** `go-openapi` validation stack, JSON enum init.
- **Integration role:** Defines validated fields for Alpine package submission/representation.
- **Risks/study notes:** Many fields optional (`content`, `hash`); callers can provide under-specified payloads unless higher-layer policy enforces one-of semantics.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/consistency_proof.go`
- **Purpose:** Model for Trillian/Rekor consistency proof material.
- **Important symbols/config:** `ConsistencyProof` with required `hashes[]` and `rootHash`, each matching 64-hex regex.
- **Dependencies:** `validate.Pattern`, `validate.Required`.
- **Integration role:** Used in transparency verification metadata responses.
- **Risks/study notes:** Only format validated, not cryptographic consistency.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/cose.go`
- **Purpose:** Top-level polymorphic entry for `kind: "cose"`.
- **Important symbols/config:** Same pattern as `Alpine` (`APIVersion`, `Spec CoseSchema`, kind-checked JSON unmarshal).
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Enables COSE entry decoding in generic proposed-entry flows.
- **Risks/study notes:** `CoseSchema` is `any`; details live in versioned schema files.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/cose_schema.go`
- **Purpose:** Version-agnostic COSE schema alias.
- **Important symbols/config:** `type CoseSchema any`.
- **Dependencies:** none.
- **Integration role:** `Cose.Spec` type hook.
- **Risks/study notes:** No direct validation.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/cose_v001_schema.go`
- **Purpose:** Concrete COSE schema `v0.0.1`.
- **Important symbols/config:** `CoseV001Schema` (`data`, `message`, required `publicKey`), optional `aad`, envelope/payload hash objects with `sha256` enum.
- **Dependencies:** go-openapi validation, JSON enum init.
- **Integration role:** Captures signed COSE message plus optional digest hints.
- **Risks/study notes:** Hash value fields are required when hash objects exist, but hex-pattern constraints are not enforced in this file.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/dsse.go`
- **Purpose:** Top-level polymorphic entry for `kind: "dsse"`.
- **Important symbols/config:** Standard kind-discriminator and semver-style `apiVersion` validation.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Primary DSSE envelope entry wrapper.
- **Risks/study notes:** `DSSESchema` is open-typed (`any`) at this level.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/dsse_schema.go`
- **Purpose:** Generic DSSE schema alias.
- **Important symbols/config:** `type DSSESchema any`.
- **Dependencies:** none.
- **Integration role:** `DSSE.Spec` abstraction.
- **Risks/study notes:** Real constraints are in versioned DSSE schema.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/dsse_v001_schema.go`
- **Purpose:** DSSE schema `v0.0.1` including envelope/payload digests and signature extraction.
- **Important symbols/config:** `DSSEV001Schema` with optional `EnvelopeHash`, `PayloadHash`, `ProposedContent`; read-only `Signatures` (`minItems=1`), base64 signature regex, verifier material.
- **Dependencies:** go-openapi validation/context read-only checks.
- **Integration role:** Represents both client proposal info and server-extracted signature set.
- **Risks/study notes:** Mixed proposal vs server-computed fields can confuse clients; read-only enforcement depends on context-aware validation being invoked.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/error.go`
- **Purpose:** Simple API error payload model.
- **Important symbols/config:** `Error{Code int64, Message string}`.
- **Dependencies:** `swag` marshal helpers.
- **Integration role:** Common error body in generated client/server APIs.
- **Risks/study notes:** No validation constraints; empty message/code possible.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/hashedrekord.go`
- **Purpose:** Top-level polymorphic entry for `kind: "hashedrekord"`.
- **Important symbols/config:** Standard kind check and required `apiVersion/spec`.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Wrapper for detached-signature-over-hash Rekor entry type.
- **Risks/study notes:** `HashedrekordSchema` is `any`; strictness delegated.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/hashedrekord_schema.go`
- **Purpose:** Generic hashedrekord schema alias.
- **Important symbols/config:** `type HashedrekordSchema any`.
- **Dependencies:** none.
- **Integration role:** Type anchor for top-level `Hashedrekord.Spec`.
- **Risks/study notes:** No intrinsic checks.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/hashedrekord_v001_schema.go`
- **Purpose:** Hashedrekord concrete schema `v0.0.1`.
- **Important symbols/config:** Required `data` and `signature`; hash algorithm enum supports `sha256|sha384|sha512`; signature/publicKey mostly optional internals.
- **Dependencies:** go-openapi validation + enum init.
- **Integration role:** Encodes detached signature workflow where content is referenced by digest.
- **Risks/study notes:** `signature.content` not required here, allowing potentially incomplete payload unless enforced elsewhere.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/helm.go`
- **Purpose:** Top-level polymorphic entry for `kind: "helm"`.
- **Important symbols/config:** Standard `APIVersion` regex + `Spec HelmSchema` + kind enforcement.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Wrapper for signed Helm provenance entry.
- **Risks/study notes:** Depends on versioned schema for meaningful constraints.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/helm_schema.go`
- **Purpose:** Generic Helm schema alias.
- **Important symbols/config:** `type HelmSchema any`.
- **Dependencies:** none.
- **Integration role:** Top-level `Helm.Spec` abstraction.
- **Risks/study notes:** No direct schema controls.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/helm_v001_schema.go`
- **Purpose:** Helm entry schema `v0.0.1`.
- **Important symbols/config:** Required `chart` and `publicKey`; chart has optional `hash` (`sha256` enum) and required `provenance`; provenance signature content is read-only/required.
- **Dependencies:** go-openapi validation and read-only context checks.
- **Integration role:** Models signed chart provenance and key material.
- **Risks/study notes:** Correctness depends on context validation to enforce read-only fields.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/inactive_shard_log_info.go`
- **Purpose:** Metadata for inactive transparency-log shards.
- **Important symbols/config:** Required `rootHash`, `signedTreeHead`, numeric-string `treeID`, `treeSize>=1`.
- **Dependencies:** go-openapi validators.
- **Integration role:** Embedded in `LogInfo` for shard-aware deployments.
- **Risks/study notes:** `treeID` typed as string with regex, not integer.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/inclusion_proof.go`
- **Purpose:** Inclusion proof structure for a single log entry.
- **Important symbols/config:** Required checkpoint, root hash, tree size, log index, and hash path (all hash nodes 64-hex).
- **Dependencies:** go-openapi validate/minimum/pattern.
- **Integration role:** Under `LogEntryAnonVerification`.
- **Risks/study notes:** Structural validity only; does not verify Merkle proof cryptographically.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/intoto.go`
- **Purpose:** Top-level polymorphic entry for `kind: "intoto"`.
- **Important symbols/config:** Standard kind-check unmarshal and required `apiVersion/spec`.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Wrapper for in-toto attestations/statements in Rekor.
- **Risks/study notes:** Actual schema selection/versioning external to this type.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/intoto_schema.go`
- **Purpose:** Generic in-toto schema alias.
- **Important symbols/config:** `type IntotoSchema any`.
- **Dependencies:** none.
- **Integration role:** `Intoto.Spec` placeholder.
- **Risks/study notes:** No intrinsic checks.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/intoto_v001_schema.go`
- **Purpose:** In-toto schema `v0.0.1`.
- **Important symbols/config:** Required `content` and `publicKey`; optional `envelope` string + optional computed `hash` and `payloadHash` (`sha256` enums).
- **Dependencies:** go-openapi validators + enum init.
- **Integration role:** Early in-toto representation where server-computed hashes may be populated.
- **Risks/study notes:** Comments say client hash values ignored, but model itself cannot enforce that.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/intoto_v002_schema.go`
- **Purpose:** In-toto schema `v0.0.2` with structured DSSE envelope.
- **Important symbols/config:** Required `content.envelope` object; required `payloadType`, `signatures(min 1)` with required `publicKey` + `sig`; optional top-level and payload hashes (`sha256`).
- **Dependencies:** go-openapi validation + enum setup.
- **Integration role:** More explicit envelope/signature model than v001.
- **Risks/study notes:** Payload bytes optional even though envelope required; may rely on external semantics for completeness.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/jar.go`
- **Purpose:** Top-level polymorphic entry for `kind: "jar"`.
- **Important symbols/config:** Standard kind discriminator and semver-style version validation.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Wrapper for Java archive signing entries.
- **Risks/study notes:** Concrete field rigor lives in `jar_v001_schema.go`.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/jar_schema.go`
- **Purpose:** Generic JAR schema alias.
- **Important symbols/config:** `type JarSchema any`.
- **Dependencies:** none.
- **Integration role:** `Jar.Spec` placeholder.
- **Risks/study notes:** No model-level constraints.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/jar_v001_schema.go`
- **Purpose:** JAR entry schema `v0.0.1`.
- **Important symbols/config:** Required `archive`; optional `signature`; archive hash enum `sha256`; signature content marked required+readOnly and tied to required cert public key.
- **Dependencies:** go-openapi validators/read-only handling.
- **Integration role:** Captures signed JAR plus embedded PKCS7 metadata extraction.
- **Risks/study notes:** Read-only enforcement only via context validation path.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/log_entry.go`
- **Purpose:** Core transparency log entry response model.
- **Important symbols/config:** `type LogEntry map[string]LogEntryAnon`; `LogEntryAnon` fields: required `body`, `integratedTime`, `logID`(64-hex), `logIndex>=0`; optional `attestation`, `verification` (with `InclusionProof`, `signedEntryTimestamp`).
- **Dependencies:** go-openapi validators, nested models.
- **Integration role:** Primary API structure for lookup responses keyed by UUID.
- **Risks/study notes:** `body` is `any` (entry-specific decoding required downstream); map key semantics are not validated here.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/log_info.go`
- **Purpose:** Current log state + inactive shard summary.
- **Important symbols/config:** Required `rootHash`, `signedTreeHead`, numeric-string `treeID`, `treeSize>=1`, optional `inactiveShards[]`.
- **Dependencies:** `InactiveShardLogInfo`, go-openapi validators.
- **Integration role:** Returned by Rekor log info/status endpoints.
- **Risks/study notes:** `inactiveShards` optional and may be empty even in sharded deployments.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/proposed_entry.go`
- **Purpose:** Polymorphic discriminator interface and unmarshalling for submitted entries.
- **Important symbols/config:** `ProposedEntry` interface; `UnmarshalProposedEntry`/`Slice`; `switch kind` dispatch to `Alpine/Cose/DSSE/Hashedrekord/Helm/Intoto/Jar/Rekord/Rfc3161/Rpm/TUF`.
- **Dependencies:** `go-openapi/runtime`, `validate.RequiredString`, stdlib `io/json`.
- **Integration role:** Central deserialization gateway for incoming heterogenous entry types.
- **Risks/study notes:** Unknown `kind` yields 422; adding new kinds requires regenerated switch.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rekord.go`
- **Purpose:** Top-level polymorphic entry for classic `kind: "rekord"`.
- **Important symbols/config:** Required semver `apiVersion`, required `spec`, strict kind check during unmarshal.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Canonical Rekor entry wrapper for detached signatures over content.
- **Risks/study notes:** Uses open `RekordSchema` at this layer.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rekord_schema.go`
- **Purpose:** Generic Rekord schema alias.
- **Important symbols/config:** `type RekordSchema any`.
- **Dependencies:** none.
- **Integration role:** `Rekord.Spec` abstraction for version-specific structs.
- **Risks/study notes:** No direct checks.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rekord_v001_schema.go`
- **Purpose:** Rekord schema `v0.0.1`.
- **Important symbols/config:** Required `data` and `signature`; data hash enum `sha256`; signature requires `content`, `format` enum (`pgp|minisign|x509|ssh`), and public key content.
- **Dependencies:** go-openapi validation + enum init.
- **Integration role:** Main model for signature + artifact digest recording.
- **Risks/study notes:** No explicit digest hex regex on `value` here; assumes upstream checks or verifier logic.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rfc3161.go`
- **Purpose:** Top-level polymorphic entry for `kind: "rfc3161"`.
- **Important symbols/config:** Standard wrapper (`apiVersion`, `spec`) with discriminator check.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Envelope for timestamp response entries.
- **Risks/study notes:** `Rfc3161Schema` is open-typed at top level.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rfc3161_schema.go`
- **Purpose:** Generic RFC3161 schema alias.
- **Important symbols/config:** `type Rfc3161Schema any`.
- **Dependencies:** none.
- **Integration role:** `Rfc3161.Spec` placeholder.
- **Risks/study notes:** No built-in validation.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rfc3161_v001_schema.go`
- **Purpose:** RFC3161 schema `v0.0.1`.
- **Important symbols/config:** Required `tsr` object with required base64 `content`.
- **Dependencies:** go-openapi validation.
- **Integration role:** Minimal timestamp-response payload definition.
- **Risks/study notes:** Only presence/encoding validated; timestamp authority trust chain not modeled here.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rpm.go`
- **Purpose:** Top-level polymorphic entry for `kind: "rpm"`.
- **Important symbols/config:** Standard kind discriminator and required `apiVersion/spec`.
- **Dependencies:** go-openapi + stdlib JSON.
- **Integration role:** Wrapper for RPM package signature entries.
- **Risks/study notes:** Schema details deferred to versioned file.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rpm_schema.go`
- **Purpose:** Generic RPM schema alias.
- **Important symbols/config:** `type RpmSchema any`.
- **Dependencies:** none.
- **Integration role:** `Rpm.Spec` abstraction.
- **Risks/study notes:** No intrinsic validation.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/rpm_v001_schema.go`
- **Purpose:** RPM schema `v0.0.1`.
- **Important symbols/config:** Required `package` and `publicKey`; package may carry inline `content`, optional hash (`sha256` enum), read-only `headers`; required base64 public key content.
- **Dependencies:** go-openapi validation + enum setup.
- **Integration role:** Represents RPM artifact/signing-key submission and server-extracted metadata.
- **Risks/study notes:** `headers` read-only by comment but no explicit read-only validator call.

### `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/search_index.go`
- **Purpose:** Request model for Rekor index search filters.
- **Important symbols/config:** Optional `email` (format), `hash` regex supporting prefixed/unprefixed sha1/sha256/sha512, `operator` enum (`and|or`), optional `publicKey` with required `format` enum (`pgp|x509|minisign|ssh|tuf`).
- **Dependencies:** go-openapi validation + enum init.
- **Integration role:** Client query shape for searching entries by identity/material.
- **Risks/study notes:** All filters optional, so empty query object is structurally valid unless endpoint adds stricter rules.

