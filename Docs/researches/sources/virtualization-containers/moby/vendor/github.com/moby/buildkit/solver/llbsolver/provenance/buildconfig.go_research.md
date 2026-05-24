# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/buildconfig.go

Source group: `group-033626-70d26607f92b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/buildconfig.go`

**Purpose**
- Builds SLSA v1 `BuildConfig` and source-definition metadata from a BuildKit `ResultProxy` definition plus captured runtime data.
- Converts low-level LLB protobuf ops into stable provenance `BuildStep` records (`stepN` IDs + input wiring).

**Important symbols / configuration**
- `AddBuildConfig(...)`: main entry; writes into `p.BuildDefinition.InternalParameters.BuildConfig`, and optionally `p.RunDetails.Metadata.BuildKitMetadata.Source`.
- `toBuildSteps(...)`: parses `pb.Definition.Def`, sanitizes source attrs (`local.session`, `local.unique` removed), graph-walks dependencies, emits ordered `[]BuildStep` and digest→index map.
- `walkDigests(...)`: DFS over op inputs with cycle/visited handling.
- `digestMap(...)`: converts digest→int index into digest→`stepN` string mapping.
- `withUsage`: toggles attaching `Capture.Samples[digest]` to each step.

**Dependencies**
- BuildKit solver/proto types: `solver.ResultProxy`, `pb.Definition`, `pb.Op`, `pb.Locations`.
- Provenance output types: `provenancetypes`.
- Digest + error helpers: `opencontainers/go-digest`, `pkg/errors`.

**Integration role**
- Bridges execution graph internals to provenance schema, ensuring downstream consumers can map raw digests to human-readable step IDs and source locations.
- Connects source sub-definitions (`def.Source.Infos`) into provenance metadata, aligned to main step indexing.

**Risks / edge cases**
- Validation assumptions on terminal vertex are strict (`op.Op == nil`, exactly one input); malformed definitions fail hard.
- Missing digests in `walkDigests` produce errors (`failed to find input`), so partial/corrupt graphs break provenance emission.
- Attribute scrubbing is narrow (only two keys); other sensitive attrs, if any, are not removed here.
- Source locations only included when digest exists in main `indexes`; unmatched entries are silently skipped.

**Study notes**
- Read this with `predicate.go` to understand how `BuildConfig` (internal params) complements `ResolvedDependencies` (external materials).
- Step IDs are deterministic from DFS order over inputs then node append; ordering impacts reproducibility and diffing behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/capture.go`

**Purpose**
- Defines the mutable provenance capture accumulator (`Capture`) for request metadata, discovered materials, network/completeness flags, and optional resource samples.
- Provides dedupe/merge/sort utilities to normalize provenance inputs before predicate construction.

**Important symbols / configuration**
- `Capture` fields:
  - `Request` (`Parameters`), `Sources` (`Images`, `ImageBlobs`, `Local`, `Git`, `HTTP`)
  - `NetworkAccess`, `IncompleteMaterials`
  - `Samples map[digest]*resourcestypes.Samples`
- Lifecycle helpers:
  - `Clone()`, `Merge(c2)`, `Sort()`, `OptimizeImageSources()`
- Add/dedupe methods:
  - `AddImage`, `AddImageBlob`, `AddLocal`, `AddGit`, `AddHTTP`, `AddSecret`, `AddSSH`, `AddSamples`
- Parsing helpers:
  - `parseRefName(...)` (normalized name + tag key)
  - `bundleKey(...)` (git bundle identity = `Bundle.URL`)

**Dependencies**
- Go stdlib generics helpers: `cmp`, `maps`, `slices`.
- Registry reference parsing: `distribution/reference`.
- URL credential redaction: `urlutil`.
- BuildKit provenance/result/resource types.

**Integration role**
- Upstream collectors feed this object during solve/execution; downstream `predicate.go` and `buildconfig.go` consume it.
- Enforces stable ordering (`Sort`) and source dedupe policy, improving deterministic provenance output.
- Redacts credentials for Git/HTTP sources at insertion time, reducing leakage risk in provenance artifacts.

**Risks / edge cases**
- `Clone()` shallow-copies slice elements and `Samples` values (pointers); underlying pointed objects are shared.
- `Merge()` merges many source/request dimensions but does not merge `Samples`; resource usage from merged capture can be lost unless handled elsewhere.
- `Sort()` comparators for `Secrets`/`SSH` dereference pointers directly; nil entries would panic (code assumes non-nil pointers).
- `OptimizeImageSources()` can return parsing errors if refs are malformed, blocking optimization path.

**Study notes**
- Git dedupe intentionally preserves same repo URL with different bundle identities; this is key for complete provenance when bundle-backed inputs are mixed.
- SSH IDs normalize empty ID to `"default"`; optionality merge rule is “once required, always required”.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/provenance/predicate.go`

**Purpose**
- Constructs SLSA provenance predicate content from captured request/sources.
- Translates BuildKit source records into SLSA materials/resource descriptors and computes completeness/hermetic metadata.

**Important symbols / configuration**
- `NewPredicate(c *Capture)`: top-level builder for `ProvenancePredicateSLSA1`.
  - Fills `BuildType`, `ResolvedDependencies`, external/internal params, run metadata.
  - Extracts/removes `vcs:*` args into `BuildKitMetadata.VCS` (with credential redaction for `vcs:source`).
- Materials pipeline:
  - `slsaMaterials(...)`: image/image-blob/git/http conversion to `slsa.ProvenanceMaterial`.
  - Git bundle handling emits extra bundle material with `ref_type=bundle` and `vcs_url` qualifiers.
- Request shaping:
  - `RequestProvenance(...)`: derives `ConfigSource` from context arg + optional filename path; strips consumed args.
  - `FilterArgs(...)`: removes host-specific and `attest:*` args; redacts context-like URLs.
- Helpers:
  - `parseBundleLocatorURL(...)`, `digestSetForCommit(...)`, `setPURLQualifier(...)`, `findMaterial(...)`.

**Dependencies**
- SLSA/in-toto v1 types (`slsa`, `slsa1`).
- BuildKit helpers (`dfgitutil`, `purl`, `urlutil`, `srctypes`).
- OCI/docker package URL lib (`packageurl-go`), platform normalization (`containerd/platforms`), digest types.

**Integration role**
- Central assembly point converting normalized capture state into final provenance predicate semantics expected by SLSA consumers.
- Aligns build request args and source materials, including context-to-material linking for config source fidelity.

**Risks / edge cases**
- `parseBundleLocatorURL` is intentionally permissive; malformed bundle locators are silently skipped (bundle material omitted) rather than failing provenance generation.
- `digestSetForCommit` infers `sha256` only by length `64`; nonstandard commit formats may be mislabeled.
- `findMaterial` depends on URL normalization/fragment formatting conventions; mismatches can prevent config source digest binding.
- Completeness/hermetic flags rely on heuristics (`Local` sources => incomplete deps; network access flag), which may under/over-approximate real isolation.

**Study notes**
- Credential redaction appears in multiple paths (`RequestProvenance`, `FilterArgs`, `NewPredicate` vcs handling); review for consistency if adding new arg channels.
- PURL qualifier logic (`setPURLQualifier`) updates existing keys; repeated calls establish deterministic qualifier overwrite behavior.

