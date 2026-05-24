# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/repository.go

Source group: `group-033434-637e61b230ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/README.md`
- **Purpose:** Minimal package entrypoint; only identifies package `name` and links GoDoc.
- **Important symbols/config:** None in-file.
- **Dependencies:** External docs URL only.
- **Integration role:** Signals this vendored folder is meant to be consumed via API docs, not README prose.
- **Risks:** No local usage guidance; behavior must be learned from code/docs elsewhere.
- **Study notes:** Treat `doc.go` and constructors as primary documentation.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/check.go`
- **Purpose:** Shared validation helpers for name elements (repository/tag/etc.).
- **Important symbols/config:** `stripRunesFn`, `checkElement(name, element, allowedRunes, minRunes, maxRunes)`.
- **Dependencies:** `strings`, `unicode/utf8`, internal `newErrBadName`.
- **Integration role:** Central character-set/length enforcement used by higher-level parsers.
- **Risks:** Validation is allowlist-by-rune, not full grammar regex; may differ from upstream Docker distribution edge rules.
- **Study notes:** `strings.Map(stripRunesFn(...))` removes allowed runes; any remaining rune indicates invalid input.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/digest.go`
- **Purpose:** Structured `Repository@digest` reference type with parse/serialize behavior.
- **Important symbols/config:** `Digest` struct, `NewDigest`, `digestDelim="@"`, `DigestStr`, `Name`, `String`.
- **Dependencies:** Internal `Repository`, `NewRepository`, `NewTag`; external `github.com/opencontainers/go-digest`; blank import `crypto/sha256` for digest registration.
- **Integration role:** Enables digest-based immutable image references and implements `Reference` plus JSON/text marshal interfaces.
- **Risks:** Only canonical digest algorithm prefix is accepted (effectively `sha256:` via `digest.Canonical`); non-canonical algorithms rejected.
- **Study notes:** `String()` preserves original input, while `Name()` returns normalized form (`repo.Name()+"@"+digest`).

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/doc.go`
- **Purpose:** Package-level behavioral contract for image reference parsing/defaulting/TLS heuristics.
- **Important symbols/config:** Documents `Insecure` and `StrictValidation` options; default expansion like `ubuntu -> index.docker.io/library/ubuntu:latest`.
- **Dependencies:** Conceptual dependency on RFC1918/localhost heuristics and digest verification workflows.
- **Integration role:** Defines expected semantics used across `Registry`, `Repository`, `Tag`, `Digest`.
- **Risks:** Heuristic HTTP fallback can surprise users if they expect strict HTTPS-only behavior.
- **Study notes:** This file is the best source for intent behind parser defaults and security posture.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/errors.go`
- **Purpose:** Package-specific parse/validation error type.
- **Important symbols/config:** `ErrBadName`, `newErrBadName`, `IsErrBadName` (deprecated), custom `Is`.
- **Dependencies:** `errors`, `fmt`.
- **Integration role:** Standardizes invalid-name error signaling for all constructors/parsers.
- **Risks:** Callers should use `errors.Is/As`; deprecated helper remains for compatibility.
- **Study notes:** `ErrBadName.Is` is designed so `errors.Is(err, &ErrBadName{})` works as a type check.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/options.go`
- **Purpose:** Functional-option system for parser behavior.
- **Important symbols/config:** `DefaultRegistry="index.docker.io"`, alias `docker.io`, `DefaultTag="latest"`, options `StrictValidation`, `WeakValidation`, `Insecure`, `WithDefaultRegistry`, `WithDefaultTag`.
- **Dependencies:** Internal option plumbing only.
- **Integration role:** Shared configuration consumed by all `New*` constructors.
- **Risks:** Weak/defaulting behavior is permissive by default; strict mode must be opted in.
- **Study notes:** `makeOptions` seeds defaults, then applies user options in order.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/ref.go`
- **Purpose:** Common abstraction over tag and digest references.
- **Important symbols/config:** `Reference` interface (`Context`, `Identifier`, `Name`, `Scope`), `ParseReference`, `MustParseReference`.
- **Dependencies:** Internal `NewTag`, `NewDigest`, `Repository`.
- **Integration role:** Lets consumers accept “tag or digest” uniformly and still compute auth scope/context.
- **Risks:** `ParseReference` tries tag first; failures then fall through to digest parse and finally generic bad-name error.
- **Study notes:** `MustParseReference` uses `stringConst` to discourage non-constant runtime input.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/registry.go`
- **Purpose:** Registry hostname/authority model plus scheme-selection logic.
- **Important symbols/config:** `Registry` struct (`registry`, `insecure`), `NewRegistry`, `Scheme`, `checkRegistry`, regexes `reLocal`, `reLoopback`, `reipv6Loopback`.
- **Dependencies:** `net`, `net/url`, `path`, `regexp`, `strings`, JSON/text encoding.
- **Integration role:** Provides registry normalization, RFC3986 authority validation, default registry alias rewrite, and auth scope base.
- **Risks:** HTTP fallback heuristics are broad; loopback regexes are substring-based, and RFC1918 detection covers IPv4 private blocks only.
- **Study notes:** Empty registry defaults to Docker Hub; strict mode forbids omitted registry.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/repository.go`
- **Purpose:** Structured repository name handling (`registry/repo`) with Docker Hub namespace defaulting.
- **Important symbols/config:** `Repository` struct, `NewRepository`, `RepositoryStr`, `hasImplicitNamespace`, constants `defaultNamespace="library"`, `repositoryChars`.
- **Dependencies:** Internal `NewRegistry`, `checkElement`; standard `fmt`, `strings`, JSON/text encoding.
- **Integration role:** Core context object reused by `Tag`/`Digest`; computes repository auth scope.
- **Risks:** Validation is character+length based, not full upstream grammar; strict mode rejects implicit `library` namespace.
- **Study notes:** First path segment is treated as registry only if it contains `.` or `:`.

### `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/pkg/name/tag.go`
- **Purpose:** Structured tag reference type and parser for `repo:tag`.
- **Important symbols/config:** `Tag` struct, `NewTag`, `checkTag`, constants `tagChars`, `tagDelim=":"`.
- **Dependencies:** Internal `Repository`, `NewRepository`, `checkElement`; standard `strings`, JSON/text encoding.
- **Integration role:** Mutable-reference counterpart to `Digest`; implements `Reference` and serialization interfaces.
- **Risks:** Parser splits on `:` and uses heuristics to avoid treating `host:port` as tag; grammar may still diverge from canonical Docker regexes (explicit TODO).
- **Study notes:** Missing tag defaults to `DefaultTag` unless strict validation is requested; `String()` keeps original input, `Name()` emits normalized form.

