# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go

Source group: `group-037479-3b0bb1cff19e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/README.md`
- **Purpose:** Documents provenance of this vendored package: copied from `github.com/docker/distribution/reference` at commit `3226863cbcba6dbc2f6c83a37b28126c934af3f8`.
- **Important symbols/config:** Notes one behavioral/codebase divergence: `ParseAnyReferenceWithSet` removed.
- **Dependencies:** Removal explicitly drops dependency on `github.com/docker/distribution/digestset`.
- **Integration role:** Signals this is a compatibility fork used inside Skopeo/containers stack, with intentional dependency trimming.
- **Risks:** Upstream drift risk; future docs or callers may assume `ParseAnyReferenceWithSet` exists.
- **Study notes:** Treat this directory as near-upstream with targeted patches; always compare against pinned commit when debugging behavior differences.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/helpers.go`
- **Purpose:** Convenience helpers for inspecting/matching references and converting to Docker-“familiar” display forms.
- **Important symbols/config:** `IsNameOnly`, `FamiliarName`, `FamiliarString`, `FamiliarMatch`.
- **Dependencies:** Go stdlib `path.Match`; internal interfaces/types `Reference`, `Named`, `NamedTagged`, `Canonical`, `normalizedNamed`.
- **Integration role:** Used by higher-level image tooling to normalize UX-facing strings and wildcard matching without losing canonical parse model.
- **Risks:** `FamiliarMatch` uses `path.Match` glob semantics (not regex); caller expectations can mismatch. It first matches familiar string, then familiar name fallback for named refs.
- **Study notes:** `IsNameOnly` is type-based (not string-based), so behavior depends on parse/type construction path.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/normalize.go`
- **Purpose:** Docker-style normalization layer on top of raw parsing: default registry/tag handling, canonicalization/familiarization, and permissive “any reference” parsing.
- **Important symbols/config:**  
  `legacyDefaultDomain = "index.docker.io"`, `defaultDomain = "docker.io"`, `officialRepoName = "library"`, `defaultTag = "latest"`;  
  `ParseNormalizedNamed`, `ParseDockerRef`, `splitDockerDomain`, `TagNameOnly`, `ParseAnyReference`, `normalizedNamed` + `Familiar()` implementations.
- **Dependencies:** stdlib `errors`, `fmt`, `strings`; `github.com/opencontainers/go-digest`; internal regex/parse helpers from this package.
- **Integration role:** Bridges user input (“ubuntu”, mixed tag+digest refs, digest strings) into stable internal reference types expected by image copy/pull/push flows.
- **Risks:**  
  Lowercase enforcement rejects mixed-case repository names.  
  `ParseDockerRef` drops tag when both tag and digest are present (returns digest form).  
  `TagNameOnly` panics only if default tag invalid (should be impossible unless constants/regex change).  
  `ParseAnyReference` is explicitly deprecated; 64-hex heuristic assumes sha256 and is future-fragile.
- **Study notes:** Understand two directions: normalization (`docker.io/library/...`) vs familiarization (`ubuntu`). This duality drives most display/parse behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/reference.go`
- **Purpose:** Core type system and parser for image references (`name[:tag][@digest]`) plus constructors and validation errors.
- **Important symbols/config:**  
  Interfaces: `Reference`, `Named`, `Tagged`, `NamedTagged`, `Digested`, `Canonical`, `namedRepository`.  
  Errors: `ErrReferenceInvalidFormat`, `ErrTagInvalidFormat`, `ErrDigestInvalidFormat`, `ErrNameContainsUppercase`, `ErrNameEmpty`, `ErrNameTooLong`, `ErrNameNotCanonical`.  
  `NameTotalLengthMax = 255`.  
  API: `Parse`, `ParseNamed`, `WithName`, `WithTag`, `WithDigest`, `TrimNamed`, `Domain`, `Path`, `SplitHostname` (deprecated), `Field` marshal/unmarshal wrapper.
- **Dependencies:** stdlib `errors`, `fmt`, `strings`; `github.com/opencontainers/go-digest`; regexes/constants from `regexp.go`; normalization from `normalize.go`.
- **Integration role:** Foundational parser/constructor layer used across container/image codepaths to keep reference handling strongly typed and validated.
- **Risks:**  
  `Parse` does not support short digests.  
  Type outcome varies (`repository`, `taggedReference`, `canonicalReference`, full `reference`, or digest-only). Callers must handle interface assertions safely.  
  `ParseNamed` requires canonical string equality (`named.String() == input`) and may reject semantically valid but non-canonical inputs.
- **Study notes:** `getBestReferenceType` is key to understanding runtime type behavior after parsing and how tag/digest combinations map to concrete structs.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go`
- **Purpose:** Adds a small utility wrapper for identifier validation.
- **Important symbols/config:** `IsFullIdentifier(s string) bool`.
- **Dependencies:** `anchoredIdentifierRegexp` from `regexp.go`.
- **Integration role:** Provides a readable exported API for full-length identifier checks without exposing regex internals.
- **Risks:** Semantics are strict to current identifier regex (`[a-f0-9]{64}`), tied to sha256-style hex length.
- **Study notes:** Thin helper; behavior changes only if base regex changes.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/reference/regexp.go`
- **Purpose:** Defines grammar-compatible regular expressions and regex-construction helpers for names/tags/digests/references/identifiers.
- **Important symbols/config:**  
  Pattern constants `alphaNumeric`, `separator`, `domainComponent`, `tag`, `digestPat`, `identifier`, `shortIdentifier`.  
  Exported regex vars: `DomainRegexp`, `TagRegexp`, `DigestRegexp`, `NameRegexp`, `ReferenceRegexp`, `IdentifierRegexp`, `ShortIdentifierRegexp`.  
  Internal anchored variants: `anchoredTagRegexp`, `anchoredDigestRegexp`, `anchoredNameRegexp`, `anchoredIdentifierRegexp`.
- **Dependencies:** stdlib `regexp`, `strings`; `go.podman.io/storage/pkg/regexp` as `storageRegexp.Delayed(...)` wrapper.
- **Integration role:** Central validation/parsing contract used by parser and normalization logic; effectively the authoritative syntax layer.
- **Risks:**  
  Grammar decisions are compatibility-sensitive; small pattern changes can break accepted image names.  
  Identifier/short-identifier remain hex-length based and encode sha256-era assumptions.
- **Study notes:** Helpers (`expression`, `optional`, `repeated`, `group`, `capture`, `anchored`) are used to build composable regexes; reading composed strings clarifies capture group indices used in `Parse`.

