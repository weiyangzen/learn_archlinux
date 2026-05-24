# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/versionmap.go

Source group: `group-033945-ce2ad862fcef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/README.md`
- **Purpose:** Human-facing catalog of Rekor “pluggable types” (entry schemas) and currently supported versions.
- **Important symbols/configuration:** Lists kind families (`alpine`, `cose`, `dsse`, `hashedrekord`, `helm`, `intoto`, `jar`, `rekord`, `rfc3161`, `rpm`, `tuf`) and their schema file locations; marks `rekord` as default type.
- **Dependencies:** Documentation link to Sigstore Rekor pluggable-types docs; local schema JSON files under per-type directories.
- **Integration role:** Acts as the canonical quick-reference for developers adding or validating type/version support in code.
- **Risks:** Can drift from actual registered runtime types in `TypeMap`/version factories if not maintained with code changes.
- **Study notes:** Cross-check this list against runtime registration and `SupportedVersions()` outputs when auditing type compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/entries.go`
- **Purpose:** Defines core entry interfaces and shared helpers for creating, unmarshalling, validating insertability, decoding, and canonicalizing Rekor entries.
- **Important symbols/configuration:** `EntryImpl`, `EntryWithAttestationImpl`, `ProposedEntryIterator`, `EntryFactory`; flow functions `NewProposedEntry`, `CreateVersionedEntry`, `UnmarshalEntry`; helpers `DecodeEntry`, `CanonicalizeEntry`; transport struct `ArtifactProperties`.
- **Dependencies:** `TypeMap`/`TypeImpl` registry; OpenAPI models (`models.ProposedEntry`); `mapstructure` decode hooks; `strfmt.DateTime`; base64 decoding; RFC8785 canonicalization via `jsoncanonicalizer`; PKI types (`pkitypes.PublicKey`).
- **Integration role:** Central bridge from abstract API payloads to concrete type-version implementations; enforces insertion gate via supported version + `Insertable()`.
- **Risks:** `DecodeEntry` hook only handles `string -> []byte` and `string -> DateTime`; malformed/empty inputs surface runtime errors. `CreateVersionedEntry` depends on consistent `Kind()` and registration. Canonicalization failures affect log consistency.
- **Study notes:** Track the distinction between `UnmarshalEntry` (read path, permissive on old versions) and `CreateVersionedEntry` (write path, strict). `ArtifactProperties` is the shared CLI/API handoff surface.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/error.go`
- **Purpose:** Defines request-validation error types intended to map to HTTP 400 behavior.
- **Important symbols/configuration:** Deprecated alias `ValidationError`; preferred wrapper `InputValidationError` with `Error()` and `Unwrap()`.
- **Dependencies:** Go error wrapping semantics (`Unwrap` consumers via `errors.Is`/`errors.As`).
- **Integration role:** Standardizes how type-layer validation errors are represented and propagated upward to API handlers.
- **Risks:** Mixed use of deprecated `ValidationError` and new wrapper can fragment error handling behavior.
- **Study notes:** Prefer returning `*InputValidationError` to preserve cause chains and enable robust classification upstream.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/test_util.go`
- **Purpose:** Provides minimal stub implementations for tests around unmarshal/type plumbing.
- **Important symbols/configuration:** `BaseUnmarshalTester` implementing `EntryImpl`-like methods; `BaseProposedEntryTester` implementing `models.ProposedEntry`-compatible methods.
- **Dependencies:** `models`, `pkitypes`, `strfmt`, `context`.
- **Integration role:** Test scaffolding for generic behavior without requiring real schema/type implementations.
- **Risks:** Stub behavior is intentionally non-realistic (`Insertable` returns `false`, empty hashes/keys); can mask production assumptions if reused carelessly.
- **Study notes:** Useful for interface conformance and flow tests, not for cryptographic or schema-validity assertions.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/types.go`
- **Purpose:** Defines type-level abstraction and runtime registry access for Rekor entry kinds and versions.
- **Important symbols/configuration:** Global `TypeMap sync.Map`; `RekorType` (kind + `VersionMap`); `TypeImpl` interface; methods `VersionedUnmarshal`, `SupportedVersions`, `IsSupportedVersion`; utility `ListImplementedTypes`.
- **Dependencies:** `VersionEntryFactoryMap`; OpenAPI `models`; Go `sync.Map`; `slices.Contains`.
- **Integration role:** Core polymorphic dispatch layer from kind/version strings to concrete entry implementations.
- **Risks:** `sync.Map` stores `func() TypeImpl` with runtime type assertions; bad registration causes panics/errors. `ListImplementedTypes` ordering is non-deterministic due to map iteration.
- **Study notes:** `VersionedUnmarshal(nil, version)` returns empty typed instance (construction path) while non-nil performs actual decode.

## `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/types/versionmap.go`
- **Purpose:** Supplies version-constraint-based factory lookup implementation for entry versions.
- **Important symbols/configuration:** `VersionEntryFactoryMap` interface; `SemVerEntryFactoryMap` with `factoryMap map[string]EntryFactory`; methods `GetEntryFactory`, `SetEntryFactory`, `SupportedVersions`, `Count`.
- **Dependencies:** `github.com/blang/semver` for parse + range matching; internal logger `pkg/internal/log`; `sync.RWMutex`.
- **Integration role:** Enables registering factories against semver constraints and selecting the first matching implementation at runtime.
- **Risks:** Match selection is “first match” over Go map iteration, which is non-deterministic when constraints overlap. `SupportedVersions()` exposes raw constraints, not normalized concrete versions.
- **Study notes:** Keep semver constraints non-overlapping and explicit to avoid ambiguous resolution; validate registration order assumptions are not relied upon.

