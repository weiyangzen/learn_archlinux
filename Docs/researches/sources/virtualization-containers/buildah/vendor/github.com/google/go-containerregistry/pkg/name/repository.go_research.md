# Research: sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/repository.go

Source group: `group-027705-72d2c45ca313`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/README.md`
- **Purpose:** Minimal package entrypoint; points readers to GoDoc for the `name` package API.
- **Important symbols/configuration:** No code/configuration in this file.
- **Dependencies:** External docs endpoint (`godoc.org` link).
- **Integration role:** Acts as discoverability glue in vendored source; real behavior is in Go files.
- **Risks:** Documentation is sparse here; developers must rely on code/doc comments elsewhere.
- **Study notes:** Treat this as an index, not a spec.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/check.go`
- **Purpose:** Shared low-level validation helper for constrained string elements (tag/repository/etc.).
- **Important symbols/configuration:** `checkElement`, `stripRunesFn`; rune-count bounds (`minRunes`, `maxRunes`) and allowlist-based validation.
- **Dependencies:** `strings`, `unicode/utf8`, package-local `newErrBadName`.
- **Integration role:** Central validation primitive used by higher-level parsers (`checkTag`, `checkRepository`).
- **Risks:** Allowlist approach is strict and character-based only; may diverge from full OCI/distribution regex nuance.
- **Study notes:** Note the validation trick: `strings.Map` removes allowed runes; non-empty remainder means invalid chars.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/digest.go`
- **Purpose:** Models and parses image digest references (`repo@sha256:...`) with serialization support.
- **Important symbols/configuration:** `Digest` struct (`Repository`, `digest`, `original`), `NewDigest`, `DigestStr`, `Name`, `String`; constant `digestDelim = "@"`.
- **Dependencies:** `github.com/opencontainers/go-digest` (canonical algo/validation), `encoding/json`, `encoding` interfaces, `strings`; blank import `crypto/sha256`.
- **Integration role:** Implements `Reference` and marshaling interfaces for APIs/configs that carry digest refs.
- **Risks:** Accepts only canonical `sha256` prefix path here; other algorithms are rejected. `String()` preserves original input while `Name()` returns normalized form.
- **Study notes:** `NewDigest` attempts `NewTag(base)` first to normalize base repository before final `NewRepository` parse.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/doc.go`
- **Purpose:** Package-level behavior contract and design rationale for parsing/defaulting/security semantics.
- **Important symbols/configuration:** Documents `StrictValidation`, `Insecure`, defaulting to Docker Hub/library/latest, and digest verification intent.
- **Dependencies:** None at code level; conceptual dependency on RFC1918 and registry transport behavior.
- **Integration role:** Canonical explanation for how `name` types should be interpreted by callers.
- **Risks:** Behavior expectations here must stay aligned with code paths in `registry.go`, `repository.go`, `tag.go`.
- **Study notes:** Key mental model: references are URL-like but scheme-less, so scheme/default inference is part of parsing policy.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/errors.go`
- **Purpose:** Defines package-specific parse/validation error type.
- **Important symbols/configuration:** `ErrBadName`, `newErrBadName`, `Is` method for `errors.Is`, deprecated `IsErrBadName`.
- **Dependencies:** `errors`, `fmt`.
- **Integration role:** Uniform error signaling across all parser/validator entrypoints.
- **Risks:** Callers relying on string matching instead of `errors.Is/As` will be brittle.
- **Study notes:** `ErrBadName.Is` uses `errors.As`, making type-based matching straightforward.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/options.go`
- **Purpose:** Functional options for parsing strictness, transport security, and defaults.
- **Important symbols/configuration:** `DefaultRegistry`, `DefaultTag`, `options` struct, `StrictValidation`, `WeakValidation`, `Insecure`, `WithDefaultRegistry`, `WithDefaultTag`.
- **Dependencies:** None beyond package internals.
- **Integration role:** Shared option plumbing consumed by `NewRegistry`, `NewRepository`, `NewTag`, `NewDigest`.
- **Risks:** Weak validation + defaults can mask incomplete refs; strict mode may break legacy shorthand usage.
- **Study notes:** `makeOptions` establishes defaults first, then applies overrides deterministically in order.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/ref.go`
- **Purpose:** Defines polymorphic reference contract and generic parse helpers.
- **Important symbols/configuration:** `Reference` interface, `ParseReference`, `MustParseReference`, `stringConst` type gate.
- **Dependencies:** `fmt`; package-local `NewTag`, `NewDigest`.
- **Integration role:** Common entrypoint for code that accepts either tag or digest references.
- **Risks:** Parse precedence favors `Tag` before `Digest`; malformed mixed inputs may yield less-specific errors.
- **Study notes:** `MustParseReference` enforces compile-time string constants to discourage runtime panic misuse.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/registry.go`
- **Purpose:** Represents registry authorities and computes transport scheme/security behavior.
- **Important symbols/configuration:** `Registry` struct (`registry`, `insecure`), `NewRegistry`, `Scheme`, `checkRegistry`, regexes for local/loopback detection, RFC1918 check.
- **Dependencies:** `net`, `net/url`, `path`, `regexp`, `strings`, JSON/text encoding interfaces.
- **Integration role:** Base component embedded in `Repository`; drives HTTP/HTTPS decision for remote calls.
- **Risks:** Scheme heuristics are security-sensitive; false positives for local/private patterns could force plain HTTP.
- **Study notes:** Alias normalization rewrites `docker.io` -> `index.docker.io`; strict mode requires explicit registry.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/repository.go`
- **Purpose:** Parses/stores repository refs and manages namespace/default-registry semantics.
- **Important symbols/configuration:** `Repository` struct, `NewRepository`, `RepositoryStr`, `hasImplicitNamespace`, `Scope`, constants (`defaultNamespace`, `repositoryChars`).
- **Dependencies:** `fmt`, `strings`, JSON/text encoding, package-local `NewRegistry`, `checkElement`.
- **Integration role:** Core context type used by both `Tag` and `Digest`.
- **Risks:** Hostname-vs-repository split heuristic (`.` or `:` in first segment) can surprise in edge naming conventions; strict mode rejects implicit `library`.
- **Study notes:** `RepositoryStr()` adds `library/` only when targeting default Docker Hub and no slash in repo.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/google/go-containerregistry/pkg/name/tag.go`
- **Purpose:** Models/parses tag references (`repo:tag`) with defaults and serialization.
- **Important symbols/configuration:** `Tag` struct (`Repository`, `tag`, `original`), `NewTag`, `TagStr`, `Scope`; constants `tagChars`, `tagDelim`.
- **Dependencies:** `strings`, JSON/text encoding, package-local `NewRepository`, `checkElement`.
- **Integration role:** Implements `Reference`; primary parser path in `ParseReference` for non-digest refs.
- **Risks:** Colon-splitting logic avoids mistaking registry port for tag, but unusual strings can still be tricky; weak mode auto-inserts default tag.
- **Study notes:** `String()` returns original input while `Name()` returns normalized `registry/repo:tag`; keep this distinction in mind for round-tripping and display.

