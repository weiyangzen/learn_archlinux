# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/types/types.go

Source group: `group-033627-e52c6b8cd8b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/types/types.go`

**Purpose**
- Defines BuildKit provenance data model types and conversion logic between SLSA v1 and SLSA v0.2 predicates.
- Encapsulates build request/config/source metadata used for attestations.
- Implements cloning/equality helpers and custom JSON flattening for extensible environment/internal parameter fields.

**Important Symbols / Configuration**
- Version/build-type constants:
  - `BuildKitBuildType1` (SLSA v1 build type URI)
  - `BuildKitBuildType02` (SLSA v0.2 build type URI)
  - `ProvenanceSLSA1`, `ProvenanceSLSA02`, and `(*ProvenanceSLSA).Validate()`
- Core provenance payload structs:
  - `ProvenancePredicateSLSA1`, `ProvenancePredicateSLSA02`
  - `ProvenanceBuildDefinitionSLSA1`, `ProvenanceRunDetailsSLSA1`
  - `ProvenanceInvocationSLSA02`, `ProvenanceMetadataSLSA1/02`
- Build/request modeling:
  - `BuildConfig`, `BuildStep`, `Parameters`, `RequestProvenance`
  - Source/input descriptors: `ImageSource`, `ImageBlobSource`, `GitSource` (+ `GitBundle`), `HTTPSource`, `LocalSource`, `Sources`
- Helpers for correctness/copy safety:
  - `Clone()` and `Equal()` on config/request-related structs and small value objects (`Secret`, `SSH`, `LocalSource`)
- JSON extensibility:
  - `ProvenanceCustomEnv map[string]any`
  - Custom `MarshalJSON`/`UnmarshalJSON` on `ProvenanceInternalParametersSLSA1` and `Environment` to flatten dynamic keys to top-level JSON.

**Dependencies**
- Standard lib: `encoding/json`, `maps`, `slices`.
- SLSA/in-toto schemas:
  - `github.com/in-toto/in-toto-golang/.../common`, `.../v0.2`, `.../v1`.
- BuildKit internals:
  - `executor/resources/types`, `solver/pb`.
- OCI/digest ecosystem:
  - `github.com/opencontainers/go-digest`, `github.com/opencontainers/image-spec/specs-go/v1`.
- Errors: `github.com/pkg/errors`.

**Integration Role**
- Acts as the canonical type boundary between BuildKit solver internals and provenance attestation emission/parsing.
- Supports bidirectional compatibility via:
  - `(*ProvenancePredicateSLSA1).ConvertToSLSA02()`
  - `(*ProvenancePredicateSLSA02).ConvertToSLSA1()`
- Enables provenance graph composition (`Parameters.Inputs`, `Root`) and preserves nested request provenance recursively.
- Carries BuildKit-specific metadata extensions (`BuildKitMetadata`, hermetic/completeness/reproducibility flags) across SLSA versions.

**Risks / Edge Cases**
- JSON flatten/unflatten relies on “known key subtraction”; schema/key-name collisions between known fields and custom env keys can overwrite or hide data.
- `ConvertToSLSA*` mappings are not perfectly symmetric semantically (different SLSA schemas/build type IDs); round-trip may lose nuance.
- `Parameters.Clone()` deep-copies many fields but keeps map values as-is (`map[string]string` is fine; pointer fields handled manually); future pointer-containing additions could regress copy safety if not updated.
- `Validate()` depends on hardcoded allowed SLSA versions; new versions require code updates.
- `map[string]any` custom env weak typing may defer failures to later consumers.

**Study Notes**
- Focus first on conversion functions to understand field mapping decisions and compatibility assumptions.
- Then inspect custom JSON methods; they are central to extension behavior and potential collision bugs.
- Follow usage of `Parameters.Equal/Clone` and `RequestProvenance` in callers to see where deduplication/change detection depends on exact equality semantics.

