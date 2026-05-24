# Research: sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/certconstraint.go

Source group: `group-033502-e4b386b44321`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/attestations.go`
- **Purpose:** Defines in-toto statement/predicate type constants and statement structs for provenance/SBOM/link attestations.
- **Important symbols/config:** `StatementInTotoV01`, `StatementInTotoV1`, `PredicateSPDX`, `PredicateCycloneDX`, `PredicateLinkV1`; typed structs for `ProvenanceStatementSLSA01/02/1`, `LinkStatement`.
- **Dependencies:** in-toto attestation v1 protobuf-generated Go API alias (`ita1`), SLSA predicate packages (`v0.1`, `v0.2`, `v1`), shared digest type from `common`.
- **Integration role:** Compatibility schema layer for older in-toto-golang statement shapes while ecosystem moves to protobuf-generated ITE-6/ITE-9 types.
- **Risks:** Many types are explicitly deprecated; `interface{}` predicates (generic/SPDX/CycloneDX) are weakly typed and validation-light.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/certconstraint.go`
- **Purpose:** Certificate attribute constraint engine for step/functionary authorization.
- **Important symbols/config:** `CertificateConstraint`, wildcard `AllowAllConstraint="*"`, `Check(...)` pipeline across CN/DNS/email/org/root/URI.
- **Dependencies:** `crypto/x509`, `net/url`, internal `VerifyCertificateTrust`, internal `Set` (`NewSet`).
- **Integration role:** Used by step verification to accept cert-based signers even when key IDs are not directly listed.
- **Risks:** Matching is strict set-style (unexpected extra values fail); empty constraint means “must have none”; root validation depends on provided cert pools and root ID list consistency.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/envelope.go`
- **Purpose:** DSSE envelope wrapper implementing metadata signing/verification/dump operations.
- **Important symbols/config:** `PayloadType="application/vnd.in-toto+json"`, `ErrInvalidPayloadType`, `Envelope.SetPayload/Sign/VerifySignature/Sigs`.
- **Dependencies:** `go-securesystemslib` `dsse`, `signerverifier`, canonical JSON via `cjson`, key conversion helpers.
- **Integration role:** Parallel signature container to classic `Metablock`; selected by `LoadMetadata` when `payloadType` exists.
- **Risks:** Payload is `any` (runtime type checks later); signer/verifier support limited to RSA-PSS/ED25519/ECDSA key types handled by helper.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/hashlib.go`
- **Purpose:** Small hash utility map and hash finalization helper.
- **Important symbols/config:** `getHashMapping()` supports `sha256`, `sha512`, `sha384`; `hashToHex`.
- **Dependencies:** stdlib crypto hash packages.
- **Integration role:** Used by artifact recording to compute digest sets.
- **Risks:** Write error from `h.Write` is ignored (normal for hash implementations, but still unchecked).

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/keylib.go`
- **Purpose:** Key loading/parsing/defaulting, key ID generation, and certificate trust verification.
- **Important symbols/config:** key type/scheme constants, `LoadKey*`, `decodeAndParse`, `getDefaultKeyScheme`, `generateKeyID`, `VerifyCertificateTrust`.
- **Dependencies:** `crypto/x509`, PEM/hex encoding, canonical JSON (`cjson`), model-level key validation helpers.
- **Integration role:** Foundation for all signature operations (metablock + DSSE) and cert-based verification flows.
- **Risks:** Broad parser accepts certificates as input (intended, but easy to misuse); manual scheme/type handling is strict and can reject unexpected but valid encodings; explicit `Close()` after deferred close is redundant.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/match.go`
- **Purpose:** Custom glob matcher derived from Go `path.Match` with path-separator handling removed.
- **Important symbols/config:** `match`, `scanChunk`, `matchChunk`, `getEsc`, `errBadPattern`; supports `*`, `?`, `[]`, `!` negation.
- **Dependencies:** `unicode/utf8`.
- **Integration role:** Core matcher used by set filtering and artifact rule evaluation.
- **Risks:** Malformed patterns return errors; backtracking behavior with `*` can be costly on large candidate sets.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/model.go`
- **Purpose:** Core domain model and validation/signature container logic for keys, signatures, links, steps, inspections, layouts, and metablocks.
- **Important symbols/config:** `Key`, `Signature`, `Link`, `Step`, `Inspection`, `Layout`, `Metablock`, `Metadata` interface, `LoadMetadata`, `ValidateMetablock`, `Sign/VerifySignature`.
- **Dependencies:** crypto/x509 + key types, canonical JSON (`cjson`), DSSE envelope type detection, rule parsing via `UnpackRule`, payload loader.
- **Integration role:** Central abstraction layer bridging JSON metadata I/O, validation, and signing across legacy metablock and DSSE envelope formats.
- **Risks:** Heavy `interface{}` use means many runtime assertions; validation logic is distributed across helpers and easy to bypass if callers skip `ValidateMetablock`.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/rulelib.go`
- **Purpose:** Parser/normalizer for in-toto artifact rule syntax.
- **Important symbols/config:** `UnpackRule`, `errorMsg`; supports `MATCH`, `CREATE`, `DELETE`, `MODIFY`, `ALLOW`, `DISALLOW`, `REQUIRE`.
- **Dependencies:** stdlib strings/fmt.
- **Integration role:** Front door for rule validation and execution in verification.
- **Risks:** Assumes non-empty `rule` (`ruleLower[0]`), so empty rule slices can panic if not prevalidated.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/runlib.go`
- **Purpose:** Artifact hashing/collection, command execution capture, and link metadata generation for run/start/stop flows.
- **Important symbols/config:** `RecordArtifact(s)`, `RunCommand`, `InTotoRun`, `InTotoRecordStart/Stop`, `InTotoMatchProducts`; options include hash algs, gitignore patterns, left-strip paths, line normalization, symlink-dir follow, DSSE mode.
- **Dependencies:** filesystem walk/path ops, `go-pathspec`, hash helpers, metadata containers.
- **Integration role:** Producer side of in-toto evidence; feeds verification pipeline with link metadata.
- **Risks:** Global `visitedSymlinks` is process-global and not concurrency-safe; symlink recursion + path rewriting is subtle; left-strip collisions hard-fail; command output fully buffered in memory.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/util.go`
- **Purpose:** Generic set utilities plus payload type-dispatch loader (`link` vs `layout`).
- **Important symbols/config:** `Set` with `Intersection/Difference/Filter/IsSubSet`; `loadPayload`; `ErrUnknownMetadataType`.
- **Dependencies:** JSON decode + reflection; matcher from `match.go`.
- **Integration role:** Shared utility layer used across validation, rule processing, and metadata loading.
- **Risks:** `Filter` only warns on bad patterns (non-fatal); `loadPayload` rejects unknown `_type` and unknown JSON fields (strict behavior can break forward compatibility).

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/util_unix.go`
- **Purpose:** Unix-like implementation of writable-directory check.
- **Important symbols/config:** `isWritable` via `unix.Access(path, unix.W_OK)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Used by directory-constrained verification workflow (`InTotoVerifyWithDirectory`).
- **Risks:** Access checks can differ from actual open/write behavior under some ACL/capability setups.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/util_windows.go`
- **Purpose:** Windows implementation of writable-directory check.
- **Important symbols/config:** `isWritable` checks `os.Stat`, directory type, and permission bits.
- **Dependencies:** stdlib `os`.
- **Integration role:** Same contract as Unix variant for inspection run directory checks.
- **Risks:** Permission-bit check is simplistic vs Windows ACL semantics; may misclassify effective writability.

### `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/verifylib.go`
- **Purpose:** End-to-end supply-chain verification pipeline (layout sig/expiry, link loading, threshold checks, sublayout recursion, artifact rule enforcement, inspections, summary link).
- **Important symbols/config:** `InTotoVerify`, `InTotoVerifyWithDirectory`, `VerifyArtifacts`, `VerifyLinkSignatureThesholds`, `LoadLinksForLayout`, `VerifyLayoutExpiration`, `SubstituteParameters`, `RunInspections`.
- **Dependencies:** model/rule/run helpers, cert pools, filesystem globbing, recursion into nested layouts.
- **Integration role:** Consumer side orchestration; this file ties almost every other module together.
- **Risks:** `VerifyLinkSignatureThesholds` uses `isAuthorizedSignature` state across loop iterations (possible logic bleed between links); `InTotoVerifyWithDirectory` empty-directory check appears inverted (`io.EOF` returned as error); command alignment is warning-only (not enforcement); filename short-key matching can be ambiguous if prefixes collide.

### Study notes
- The package is a hybrid of legacy metablock + newer DSSE support; many compatibility/deprecation layers coexist.
- Trust model combines key-ID authorization and optional CA/certificate-constraint authorization paths.
- Most correctness/security behavior sits in `verifylib.go` orchestration plus strict parsers (`loadPayload`, `UnpackRule`, key validators).

