# Research: sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/slsa_provenance/v1/provenance.go

Source group: `group-033506-04c79e2571f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/in-toto/in-toto-golang/in_toto/slsa_provenance/v1/provenance.go`

**Purpose**
- Defines legacy Go structs for SLSA v1 provenance predicate JSON modeling in `in-toto-golang`.
- Provides compatibility types for build provenance payloads (builder identity, inputs, run metadata, byproducts, resource descriptors).
- Exposes predicate type URI constant: `PredicateSLSAProvenance = "https://slsa.dev/provenance/v1"`.

**Important symbols / configuration**
- `ProvenancePredicate`: top-level payload with `buildDefinition` and `runDetails`.
- `ProvenanceBuildDefinition`: `buildType`, `externalParameters`, `internalParameters`, `resolvedDependencies`.
- `ProvenanceRunDetails`: `builder`, `metadata`, `byproducts`.
- `ResourceDescriptor`: artifact identity/content fields (`uri`, `digest`, `content`, annotations, media type, etc.).
- `Builder`: trusted builder identity (`id`), `version`, `builderDependencies`.
- `BuildMetadata`: `invocationId`, `startedOn`, `finishedOn`.
- JSON schema behavior is controlled via struct tags; many fields are `omitempty`.
- Multiple comments define REQUIRED/SHOULD semantics, but these are documentary only (no runtime validation here).

**Dependencies**
- Standard library: `time` (`*time.Time` in metadata).
- Internal package: `github.com/in-toto/in-toto-golang/in_toto/slsa_provenance/common` for `common.DigestSet`.

**Integration role**
- Vendor-pinned model layer likely used for marshaling/unmarshaling provenance attestations in older code paths.
- Acts as a compatibility bridge while ecosystem shifts to protobuf-generated attestation types from `in-toto/attestation`.

**Risks / caveats**
- Every major type is explicitly deprecated; ongoing use increases drift risk versus canonical protobuf spec.
- `interface{}` for parameters weakens type safety and validation, making policy checks/error handling harder.
- REQUIRED field rules are not enforced in code, allowing structurally invalid provenance to be created/accepted.
- `Content []byte` JSON encoding (base64) can surprise consumers if they expect plain text/object content.
- Minor comment typos (`ResoureDescriptor`, `TMachine-readable`) suggest maintenance is minimal/stale.

**Study notes**
- Migration target is clearly documented in comments: protobuf-generated types under `in-toto/attestation` provenance v1.
- For audits, prioritize locating call sites that still import/use these deprecated structs and map them to generated replacements.
- If policy enforcement is needed, add explicit validation outside these models (required-one-of checks: `uri`/`digest`/`content`, timestamp ordering, builder ID presence).

