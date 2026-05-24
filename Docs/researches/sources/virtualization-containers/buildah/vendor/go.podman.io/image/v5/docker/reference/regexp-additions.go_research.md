# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go

Source group: `group-027948-23c30c5d356f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/README.md`
- **Purpose**: Documents provenance of this vendored package.
- **Important symbols/configuration**: States this is copied from `github.com/docker/distribution/reference` at commit `3226863cbcba6dbc2f6c83a37b28126c934af3f8`.
- **Dependencies**: Notes one intentional divergence: `ParseAnyReferenceWithSet` removed to drop dependency on `github.com/docker/distribution/digestset`.
- **Integration role**: Signals compatibility baseline and why this fork avoids an extra dependency.
- **Risks**: Upstream drift can accumulate; consumers expecting `ParseAnyReferenceWithSet` will not find it.
- **Study notes**: Treat this package as “mostly upstream docker reference semantics, with targeted portability/dependency trimming.”

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/helpers.go`
- **Purpose**: Convenience helpers around `Reference`/`Named` handling and user-facing string matching.
- **Important symbols/configuration**:
  - `IsNameOnly(ref Named)`: true only when no tag and no digest.
  - `FamiliarName` / `FamiliarString`: converts normalized names to Docker-UI-friendly forms via `normalizedNamed.Familiar()`.
  - `FamiliarMatch(pattern, ref)`: glob-match (`path.Match`) against familiar string, fallback to familiar name for named refs.
- **Dependencies**: Go stdlib `path`; internal interfaces (`Named`, `NamedTagged`, `Canonical`, `normalizedNamed`).
- **Integration role**: Used by higher layers that need UX-friendly display/matching while core parser stores canonicalized forms.
- **Risks**: `path.Match` is glob semantics, not regex; potential caller confusion. Error returned is from first match attempt even if fallback succeeds.
- **Study notes**: Distinguish canonical identity (`String()`) from familiar display (`Familiar*`).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/normalize.go`
- **Purpose**: Docker-style normalization/canonicalization of image names and references.
- **Important symbols/configuration**:
  - Defaults: `defaultDomain="docker.io"`, `legacyDefaultDomain="index.docker.io"`, `officialRepoName="library"`, `defaultTag="latest"`.
  - `ParseNormalizedNamed`: expands familiar refs to fully qualified, rejects uppercase repo path and 64-hex identifiers.
  - `ParseDockerRef`: normalizes; if both tag+digest, returns digest form; otherwise `TagNameOnly` adds `:latest`.
  - `splitDockerDomain`: decides domain vs path; maps legacy domain and injects `library/` for single-component docker.io names.
  - `familiarizeName` and `Familiar()` methods on concrete reference types.
  - `ParseAnyReference` (deprecated): accepts raw 64-hex as implicit `sha256`.
- **Dependencies**: `github.com/opencontainers/go-digest`; internal regex (`anchoredIdentifierRegexp`), parse/build functions (`Parse`, `WithName`, `WithDigest`, `WithTag`).
- **Integration role**: Entry point for user input normalization before storage/comparison/pull logic.
- **Risks**:
  - Deprecated `ParseAnyReference` keeps ambiguous legacy behavior.
  - `TagNameOnly` panic path exists (expected unreachable with fixed `defaultTag`).
  - Lowercase enforcement may reject legacy/malformed inputs abruptly.
- **Study notes**: Understand two representations: canonical (`docker.io/library/alpine`) vs familiar (`alpine`), and where defaults are injected.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/reference.go`
- **Purpose**: Core type system + parser/constructors for image references (`name[:tag][@digest]`).
- **Important symbols/configuration**:
  - Interfaces: `Reference`, `Named`, `Tagged`, `NamedTagged`, `Digested`, `Canonical`.
  - Errors: invalid format/tag/digest, uppercase names, empty names, non-canonical names, max length.
  - `NameTotalLengthMax=255`.
  - Parsing: `Parse`, `ParseNamed` (requires canonical string equality after normalization).
  - Constructors: `WithName`, `WithTag`, `WithDigest`, `TrimNamed`.
  - Type resolution: `getBestReferenceType` returns `repository`, `taggedReference`, `canonicalReference`, full `reference`, or digest-only.
  - Serialization wrapper: `Field` with `MarshalText`/`UnmarshalText`.
- **Dependencies**: `github.com/opencontainers/go-digest`; regexes from `regexp.go`; normalization function `ParseNormalizedNamed`.
- **Integration role**: Central contract for all callers manipulating image names/tags/digests; provides stable typed behavior across codebase.
- **Risks**:
  - `Parse` explicitly does not support short digests.
  - Subtle behavior differences across returned concrete types can affect type assertions.
  - Canonical check in `ParseNamed` is strict (`named.String() == input`).
- **Study notes**: Track when APIs return `Named` vs `Reference`; many helpers depend on concrete interface support (`Tagged`, `Canonical`).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go`
- **Purpose**: Small helper to validate full identifier strings.
- **Important symbols/configuration**:
  - `IsFullIdentifier(s string) bool`: anchored match against `IdentifierRegexp` semantics (`[a-f0-9]{64}`).
- **Dependencies**: internal `anchoredIdentifierRegexp` from `regexp.go`.
- **Integration role**: Readable API for callers that need explicit “full SHA-256-hex identifier” checks.
- **Risks**: Hard-codes 64-hex expectation (algorithm-specific assumption).
- **Study notes**: Complements deprecated identifier parsing paths; useful for explicit validation gates.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/reference/regexp.go`
- **Purpose**: Defines grammar-backed regexes for domains, names, tags, digests, and identifiers.
- **Important symbols/configuration**:
  - Pattern constants: `alphaNumeric`, `separator`, `domainComponent`, `tag`, `digestPat`, `identifier`, `shortIdentifier`.
  - Exported regex vars: `DomainRegexp`, `TagRegexp`, `DigestRegexp`, `NameRegexp`, `ReferenceRegexp`, `IdentifierRegexp`, `ShortIdentifierRegexp`.
  - Anchored delayed regexes: `anchoredTagRegexp`, `anchoredDigestRegexp`, `anchoredNameRegexp`, `anchoredIdentifierRegexp`.
  - Builder helpers: `literal`, `expression`, `optional`, `repeated`, `group`, `capture`, `anchored`.
- **Dependencies**: stdlib `regexp`, `strings`; `go.podman.io/storage/pkg/regexp` (`Delayed`) for deferred regex compilation/use.
- **Integration role**: Single source of syntax truth used by parse/validate constructors throughout package.
- **Risks**:
  - Regex complexity can hide edge-case acceptance/rejection differences from OCI/Docker expectations.
  - Delayed regex wrapper introduces behavior coupling to storage package implementation.
  - `shortIdentifier` still present though short-digest resolution is not handled by `Parse`.
- **Study notes**: Cross-check grammar comments in `reference.go` against these concrete regexes when debugging parse mismatches.

