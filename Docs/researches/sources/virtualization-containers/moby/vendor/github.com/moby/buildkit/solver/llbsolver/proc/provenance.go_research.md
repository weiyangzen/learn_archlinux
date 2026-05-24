# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/proc/provenance.go

Source group: `group-033625-5f872ce02058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/proc/provenance.go`

**Purpose**
- Defines `ProvenanceProcessor(...) llbsolver.Processor`, a post-solve processor that generates in-toto provenance attestations (SLSA-oriented) per platform and attaches them to the build result.

**Important symbols / configuration**
- `ProvenanceProcessor(slsaVersion, attrs, customEnv)`:
  - Returns closure signature `func(ctx, res, s, j, usage)`.
  - Uses `attrs["inline-only"]` (bool parse) to set attestation metadata key `result.AttestationInlineOnlyKey`.
  - Uses `attrs["filename"]` override; default output path is `"provenance.json"`.
- Platform handling:
  - `exptypes.ParsePlatforms(res.Metadata)` determines platform IDs.
  - For each platform, requires both provenance ref (`res.Provenance.FindRef(p.ID)`) and output ref (`res.FindRef(p.ID)`).
- Provenance generation:
  - `llbsolver.NewProvenanceCreator(...)` builds creator with solver/job/resource/custom env context.
  - Attestation content is lazily computed in `ContentFunc` via `pc.Predicate(ctx)` and `json.MarshalIndent(...)`.

**Dependencies**
- BuildKit internal packages: `llbsolver`, `solver`, `result`, `exptypes`, provenance types.
- Attestation typing: `gatewaypb.AttestationKind_InToto`.
- Observability: `tracing.StartSpan`.
- Error handling: `github.com/pkg/errors`.

**Integration role**
- Sits in processor pipeline for build result mutation.
- Adds attestation metadata and in-toto predicate type/path per platform via `res.AddAttestation(...)`.
- Couples platform-specific refs to provenance output format.

**Risks / edge cases**
- Hard failure if expected refs are missing for a parsed platform (`no build info`, `could not find ref`).
- `inline-only` silently ignored if malformed (only set true when parse succeeds and value true).
- `ContentFunc` defers generation; runtime failures in `pc.Predicate` occur later when attestation content is requested.

**Study notes**
- Track how `attrs` are populated upstream to understand user-facing flags.
- Follow `NewProvenanceCreator` and `PredicateType/Predicate` implementations for SLSA schema/version details.
- Check consumer side of `AttestationInlineOnlyKey` to understand export behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/proc/sbom.go`

**Purpose**
- Defines `SBOMProcessor(...) llbsolver.Processor`, a post-solve processor that generates SBOM attestations per platform, unless one already exists.

**Important symbols / configuration**
- `SBOMProcessor(scannerRef, useCache, resolveMode, params)`:
  - Early skip: `sbom.HasSBOM(res.Result)`.
  - Scanner factory: `sbom.CreateSBOMScanner(...)` using solver bridge, scanner image ref, resolve mode, and scanner params.
  - If scanner is `nil`, returns unchanged result.
- Per-platform flow:
  - Parse platforms from `res.Metadata`.
  - Resolve build ref by platform (`res.FindRef(p.ID)`), skip if nil.
  - Reconstruct LLB state from ref definition (`llb.NewDefinitionOp`, `llb.NewState`).
  - Cache policy: append `llb.IgnoreCache` when `useCache == false`.
  - Run scanner: `scanner(ctx, p.ID, st, nil, opts...)`.
  - Convert scanner attestation via `result.ConvertAttestation(...)` with callback that marshals state and solves through `s.Bridge(j).Solve(...)`.
  - Attach converted attestation with `res.AddAttestation(...)`.

**Dependencies**
- BuildKit LLB and solver bridge APIs (`client/llb`, `frontend.SolveRequest`, `solver.ResultProxy`).
- SBOM subsystem (`frontend/attestations/sbom`).
- Source resolution config (`sourceresolver.ResolveImageOpt.ResolveMode`).
- Tracing and error wrapping.

**Integration role**
- Bridges scanner-produced attestation states into solvable build refs, then into result attestations.
- Reuses existing solver/job/session context for attestation materialization.
- Enforces per-platform SBOM generation aligned with multi-platform outputs.

**Risks / edge cases**
- Fails whole processor if any platform ref is missing or scanner/solve errors occur.
- `scanner == nil` is treated as no-op; misconfiguration may silently disable SBOM emission.
- Potential performance impact from per-platform solve operations, especially with cache disabled.
- Dependency on accurate platform metadata parsing.

**Study notes**
- Inspect `sbom.CreateSBOMScanner` implementations to see supported scanner refs and params.
- Review `result.ConvertAttestation` to understand how attestation states map to final attachments.
- Verify how `resolveMode` values are sourced and validated upstream.

