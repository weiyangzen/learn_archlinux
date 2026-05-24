# Research: sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/repository.go

Source group: `group-037309-95223a941eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/README.md`
- Purpose: Minimal package landing page for `pkg/name`, mainly linking GoDoc.
- Important symbols/configuration: No code; only package name and documentation badge.
- Dependencies: External doc link to `godoc.org`.
- Integration role: Acts as lightweight entry-point docs in vendored source.
- Risks: Practically none; documentation can be stale relative to vendored code.
- Study notes: Real behavior is in `doc.go` and parser/validator files.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/check.go`
- Purpose: Shared low-level validation helpers for name elements (tag/repository charset and length checks).
- Important symbols/configuration: `stripRunesFn`, `checkElement(name, element, allowedRunes, minRunes, maxRunes)`.
- Dependencies: `strings`, `unicode/utf8`, package-local `newErrBadName`.
- Integration role: Core validation primitive used by higher-level parsers (`checkTag`, `checkRepository`).
- Risks: Validation is allowlist-based; any mismatch with OCI/Docker canonical regexes can cause false rejects/accepts.
- Study notes: `strings.Map(stripRunesFn(...), element)` leaves disallowed runes, then non-empty => invalid.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/digest.go`
- Purpose: Structured digest reference type (`repo@sha256:...`) with parsing and (text/JSON) serialization.
- Important symbols/configuration: `Digest` struct, `digestDelim = "@"`, `NewDigest`, `DigestStr`, `Name`, `String`, marshal/unmarshal methods.
- Dependencies: `github.com/opencontainers/go-digest` (canonical digest validation), local `NewTag`, `NewRepository`.
- Integration role: Implements `Reference` for digest-based image pulls; carries original user string plus normalized repo context.
- Risks: Only canonical algorithm prefix (`sha256:` via `digest.Canonical`) is accepted; other algorithms are rejected.
- Study notes: `NewDigest` opportunistically parses base as `Tag` first to normalize repository name before final repository parse.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/doc.go`
- Purpose: Package-level behavioral contract for image reference parsing/defaulting/security.
- Important symbols/configuration: Describes strict vs weak validation, default registry/tag behavior, and HTTP/HTTPS inference rules.
- Dependencies: Conceptual dependency on RFC1918/local-host heuristics and option flags (`Insecure`, `StrictValidation`).
- Integration role: Primary semantic guide for consumers and maintainers of `pkg/name`.
- Risks: If comments drift from implementation, users may assume incorrect pull/validation behavior.
- Study notes: Key defaulting example is `ubuntu -> index.docker.io/library/ubuntu:latest` in weak mode.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/errors.go`
- Purpose: Defines typed parse/validation error for bad names.
- Important symbols/configuration: `ErrBadName`, `newErrBadName`, `(*ErrBadName).Is`, deprecated `IsErrBadName`.
- Dependencies: `errors`, `fmt`.
- Integration role: Standardizes error classification across all parser constructors.
- Risks: Deprecated helper may still be used downstream; preferred path is `errors.Is`/`errors.As`.
- Study notes: Custom `Is` is implemented to make wrapped/typed checks reliable.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/options.go`
- Purpose: Functional options controlling parse strictness, transport security, and defaults.
- Important symbols/configuration: `DefaultRegistry`, `DefaultTag`, `Option`, `StrictValidation`, `WeakValidation`, `Insecure`, `WithDefaultRegistry`, `WithDefaultTag`, internal `options`.
- Dependencies: Internal-only; consumed by all constructors via `makeOptions`.
- Integration role: Central policy injection point for name parsing behavior.
- Risks: Weak mode defaults can hide ambiguous/missing input; strict mode is safer for policy-controlled systems.
- Study notes: `docker.io` alias rewrite is not here, but defaults configured here are used by registry/repo/tag constructors.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/ref.go`
- Purpose: Common abstraction for references that may be tag or digest.
- Important symbols/configuration: `Reference` interface, `ParseReference`, `MustParseReference`, `stringConst` compile-time guard pattern.
- Dependencies: local `NewTag`, `NewDigest`, `newErrBadName`, `fmt.Stringer`.
- Integration role: Unified API surface for callers that accept either `repo:tag` or `repo@digest`.
- Risks: `ParseReference` prefers tag parse first; ambiguous strings resolve as tags when valid.
- Study notes: `MustParseReference` intentionally restricts input to compile-time string constants to discourage runtime panic misuse.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/registry.go`
- Purpose: Registry authority model with validation, scheme inference, and serialization.
- Important symbols/configuration: `Registry` struct, `NewRegistry`, `Scheme`, `checkRegistry`, `isRFC1918`, regexes for local/loopback detection, `defaultRegistryAlias`.
- Dependencies: `net`, `net/url`, `path`, `regexp`, `strings`, local options/errors.
- Integration role: Supplies normalized registry component and HTTP vs HTTPS decision used by higher-level remote operations.
- Risks: Heuristic HTTP fallback for local/private hosts can be security-sensitive if misapplied; strict mode should be chosen deliberately.
- Study notes: `checkRegistry` validates RFC3986 authority by parsing with prefixed `//`; empty name defaults to `index.docker.io`.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/repository.go`
- Purpose: Repository model (`registry/repo`) including implicit Docker Hub namespace handling.
- Important symbols/configuration: `Repository` struct, constants `defaultNamespace`, `repositoryChars`, `NewRepository`, `RepositoryStr`, `Scope`, `checkRepository`.
- Dependencies: `fmt`, `strings`, local `NewRegistry`, `checkElement`, options/errors.
- Integration role: Middle layer shared by `Tag` and `Digest`; owns registry split logic and scope composition.
- Risks: Registry detection by first path segment containing `.` or `:` is heuristic; edge cases in unusual naming conventions may surprise users.
- Study notes: In strict mode, implicit `library/` namespace is rejected; weak mode auto-expands for Docker Hub.

## `sources/virtualization-containers/skopeo/vendor/github.com/google/go-containerregistry/pkg/name/tag.go`
- Purpose: Structured tag reference (`repo:tag`) parsing, validation, and serialization.
- Important symbols/configuration: `Tag` struct, `tagChars`, `tagDelim`, `NewTag`, `checkTag`, `TagStr`, `Name`, `Scope`.
- Dependencies: `strings`, local `NewRepository`, `checkElement`, options/errors.
- Integration role: Implements `Reference` for tag pulls and default-tag behavior (`latest` unless overridden).
- Risks: Parser splits on `:` with hostname/port disambiguation heuristic; malformed inputs can be subtle, especially around empty tags.
- Study notes: In weak mode missing tag defaults; in strict mode tag must validate even when absent, forcing explicitness.

