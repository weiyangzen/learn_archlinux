# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go

Source group: `group-035669-61221bbabf90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/README.md`
- **Purpose:** Documents provenance of this vendored package.
- **Important symbols/configuration:** Notes snapshot from `github.com/docker/distribution/reference` at commit `3226863...` and explicit removal of `ParseAnyReferenceWithSet`.
- **Dependencies:** Removal is specifically to avoid `github.com/docker/distribution/digestset`.
- **Integration role:** Signals Podman intentionally carries a near-upstream fork with one dependency-pruning change.
- **Risks:** Future upstream diffs may be missed or mis-merged if maintainers assume exact parity.
- **Study notes:** Treat this directory as forked upstream logic, not Podman-original API design.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/helpers.go`
- **Purpose:** Convenience helpers for “familiar” Docker-style naming and pattern matching.
- **Important symbols/configuration:** `IsNameOnly`, `FamiliarName`, `FamiliarString`, `FamiliarMatch`.
- **Dependencies:** Go stdlib `path.Match`; local interfaces `Named`, `NamedTagged`, `Canonical`, `normalizedNamed`.
- **Integration role:** Used by callers that need user-facing names (`ubuntu` vs `docker.io/library/ubuntu`) and simple wildcard matching.
- **Risks:** `path.Match` semantics are path-glob semantics, not regex; matching can differ from user expectations. `FamiliarMatch` ignores second-match error (`matched, _ = ...`) on fallback path.
- **Study notes:** Understand distinction between canonical storage form and familiar display form before using matching helpers in policy/security checks.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/normalize.go`
- **Purpose:** Normalization layer converting Docker-familiar inputs into canonical named references and applying defaulting rules.
- **Important symbols/configuration:** Constants `legacyDefaultDomain`, `defaultDomain`, `officialRepoName`, `defaultTag`; functions `ParseNormalizedNamed`, `ParseDockerRef`, `splitDockerDomain`, `TagNameOnly`, `ParseAnyReference`; `normalizedNamed` interface and `Familiar()` implementations.
- **Dependencies:** `github.com/opencontainers/go-digest`; local parser/builders (`Parse`, `WithName`, `WithDigest`, `WithTag`, regex globals).
- **Integration role:** Core entry point for CLI/user input normalization (`busybox` -> `docker.io/library/busybox:latest`) and Docker-compat behavior when tag+digest both exist.
- **Risks:** `ParseAnyReference` is deprecated and ambiguous for 64-hex strings; can misclassify future non-sha256 IDs. `TagNameOnly` panics if invariants break (currently guarded by validated default tag).
- **Study notes:** Separate mental models: canonical parse (`Parse`) vs Docker UX normalization (`ParseNormalizedNamed`/`ParseDockerRef`).

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/reference.go`
- **Purpose:** Main type system and parser for image references (`name[:tag][@digest]`).
- **Important symbols/configuration:** Interfaces `Reference`, `Named`, `Tagged`, `NamedTagged`, `Digested`, `Canonical`; errors (`ErrReferenceInvalidFormat`, `ErrNameContainsUppercase`, etc.); `NameTotalLengthMax=255`; constructors/parsers `Parse`, `ParseNamed`, `WithName`, `WithTag`, `WithDigest`, `TrimNamed`; concrete types `repository`, `taggedReference`, `canonicalReference`, `reference`, `digestReference`.
- **Dependencies:** `github.com/opencontainers/go-digest`; regex globals from `regexp.go`; normalization from `ParseNormalizedNamed`.
- **Integration role:** Foundational parsing/validation and strongly-typed representation used across image pull/tag/inspect flows.
- **Risks:** Behavior differs by parser choice (`Parse` accepts non-canonical forms; `ParseNamed` enforces canonical). `reference` type representing tag+digest may surprise callers expecting exactly one modifier.
- **Study notes:** Trace `Parse` -> regex capture -> `getBestReferenceType` to understand returned dynamic type and downstream type assertions.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/regexp-additions.go`
- **Purpose:** Small helper exposing anchored identifier validation.
- **Important symbols/configuration:** `IsFullIdentifier(s string) bool`.
- **Dependencies:** `anchoredIdentifierRegexp` defined in `regexp.go`.
- **Integration role:** Simplifies external checks for exact 64-hex image IDs.
- **Risks:** Hard-codes legacy 64-hex assumption; not digest-algorithm agnostic.
- **Study notes:** Use only where strict sha256-style identifier syntax is intended.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/reference/regexp.go`
- **Purpose:** Defines and composes all regex patterns used by reference parsing/validation.
- **Important symbols/configuration:** Pattern atoms (`alphaNumeric`, `separator`, `domainComponent`, `tag`, `digestPat`, `identifier`), exported regexes (`DomainRegexp`, `TagRegexp`, `DigestRegexp`, `NameRegexp`, `ReferenceRegexp`, `IdentifierRegexp`, `ShortIdentifierRegexp`), anchored delayed regexes (`anchoredTagRegexp`, `anchoredDigestRegexp`, `anchoredNameRegexp`, `anchoredIdentifierRegexp`).
- **Dependencies:** stdlib `regexp`, `strings`, and `go.podman.io/storage/pkg/regexp` (`Delayed` compilation wrapper).
- **Integration role:** Central grammar enforcement backing `Parse`, `WithTag`, `WithDigest`, identifier checks, and canonical splitting logic.
- **Risks:** Regex changes are high-impact and can create compatibility/security regressions. Domain/name grammar is intentionally narrower than full DNS, which may reject edge-case registries.
- **Study notes:** This file encodes the de facto reference grammar; review alongside `reference.go` comments to align intended grammar vs actual matcher behavior.

