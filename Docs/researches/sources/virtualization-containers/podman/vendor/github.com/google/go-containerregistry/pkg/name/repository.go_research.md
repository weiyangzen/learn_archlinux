# Research: sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/repository.go

Source group: `group-035271-89b5ae6f4cfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/README.md`
- **Purpose**: Minimal package entrypoint; points to GoDoc for `pkg/name`.
- **Important symbols/config**: None in-file.
- **Dependencies**: External docs link only.
- **Integration role**: Documentation stub in vendored `go-containerregistry` name parsing package.
- **Risks**: No local usage guidance; readers must rely on code/docs elsewhere.
- **Study notes**: Treat as pointer, not authoritative behavior spec.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/check.go`
- **Purpose**: Shared validation helpers for name elements (length + allowed chars).
- **Important symbols/config**:
  - `stripRunesFn(runes string)` creates a rune filter for `strings.Map`.
  - `checkElement(name, element, allowedRunes, minRunes, maxRunes)` enforces rune-count bounds and character whitelist.
- **Dependencies**: `strings`, `unicode/utf8`, local `newErrBadName`.
- **Integration role**: Core validator used by repository/tag checks to standardize errors.
- **Risks**:
  - Allowed-character model is static string-based, not regex/spec-synced.
  - UTF-8 rune length is used, but allowed sets are ASCII-oriented.
- **Study notes**: Error messages are user-facing and specific; useful for debugging parse failures.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/digest.go`
- **Purpose**: Defines digest-qualified image reference type and parsing/serialization.
- **Important symbols/config**:
  - `Digest` struct: embeds `Repository`, stores `digest`, `original`.
  - `digestDelim = "@"`.
  - `NewDigest(name, opts...)`: requires exactly one `@`, only canonical `sha256:` algorithm, validates hex via `go-digest`.
  - Implements `Reference`, JSON/text marshal/unmarshal.
- **Dependencies**: `github.com/opencontainers/go-digest`, local `NewTag`, `NewRepository`, options.
- **Integration role**: Handles immutable image references and digest verification identity.
- **Risks**:
  - Algorithm support restricted to canonical digest (`sha256`) path in this implementation.
  - `String()` preserves original input, while `Name()` may normalize repository; callers must choose intentionally.
- **Study notes**: `NewDigest` tries `NewTag(base)` first to normalize base repo from possibly tagged input before repository parse.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/doc.go`
- **Purpose**: Package-level behavior contract for image reference parsing/defaulting/security heuristics.
- **Important symbols/config**: Describes `Insecure`, `StrictValidation`, weak defaulting (`index.docker.io/library/...:latest`).
- **Dependencies**: Conceptual link to registry/repository/tag/digest implementations.
- **Integration role**: High-level semantics for consumers using `name` package across pull/push workflows.
- **Risks**:
  - Heuristic HTTP fallback for local/private hosts can affect security posture.
  - Weak defaulting can unintentionally resolve to `latest`.
- **Study notes**: This doc is key to understanding why parser behavior differs between strict vs weak modes.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/errors.go`
- **Purpose**: Defines canonical bad-name error type and helpers.
- **Important symbols/config**:
  - `ErrBadName{info string}` with `Error()`.
  - `Is(target error)` implemented via `errors.As`.
  - `newErrBadName(fmtStr, args...)`.
  - Deprecated `IsErrBadName`.
- **Dependencies**: `errors`, `fmt`.
- **Integration role**: Unifies parse/validation failure typing across package.
- **Risks**: `Is` uses type matching broadly; wrapping behavior depends on callers using standard error wrapping patterns.
- **Study notes**: Prefer `errors.Is/As` in callers; deprecated helper exists for backward compatibility.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/options.go`
- **Purpose**: Functional-option configuration for parsing and defaulting.
- **Important symbols/config**:
  - Constants: `DefaultRegistry = "index.docker.io"`, alias `docker.io`, `DefaultTag = "latest"`.
  - `options` fields: `strict`, `insecure`, `defaultRegistry`, `defaultTag`.
  - Options: `StrictValidation`, `WeakValidation`, `Insecure`, `WithDefaultRegistry`, `WithDefaultTag`.
- **Dependencies**: Internal option propagation via `makeOptions`.
- **Integration role**: Central policy knob consumed by `NewRegistry/NewRepository/NewTag/NewDigest`.
- **Risks**: Weak mode defaults can mask incomplete user input; `Insecure` can downgrade transport if widely applied.
- **Study notes**: Option order matters when multiple overrides are supplied.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/ref.go`
- **Purpose**: Common abstraction for references that may be tag- or digest-based.
- **Important symbols/config**:
  - `Reference` interface (`Context`, `Identifier`, `Name`, `Scope`, `String`).
  - `ParseReference(s, opts...)`: tries `NewTag` first, then `NewDigest`.
  - `MustParseReference(stringConst, opts...)` panic-on-error, compile-time-leaning constant restriction via custom type.
- **Dependencies**: `fmt`, local tag/digest constructors and error helpers.
- **Integration role**: Entry API for generic image reference handling.
- **Risks**:
  - Parse precedence favors tag interpretation first.
  - `MustParseReference` panics; unsafe for runtime/user-provided values.
- **Study notes**: `stringConst` pattern discourages dynamic inputs but still allows explicit conversions if callers force it.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/registry.go`
- **Purpose**: Registry host representation, validation, scheme selection, serialization.
- **Important symbols/config**:
  - `Registry{insecure, registry}`.
  - Local/loopback/private detection: `reLocal`, `reLoopback`, `reipv6Loopback`, `isRFC1918`.
  - `Scheme()` chooses `http` for insecure/private/local; else `https`.
  - `checkRegistry` validates as RFC3986 authority (`url.Parse("//"+name)`).
  - `NewRegistry` handles strict-empty check and `docker.io` alias rewrite.
- **Dependencies**: `net`, `net/url`, `regexp`, `strings`, `path`, local options/errors.
- **Integration role**: Foundation for repository construction and transport behavior.
- **Risks**:
  - Regexes for loopback/local are permissive; may match unintended forms.
  - HTTP fallback for private/local hosts may be surprising in hardened environments.
- **Study notes**: `Repo(repo ...string)` uses `path.Join`, so embedded slashes/components normalize.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/repository.go`
- **Purpose**: Repository path parsing/normalization under a registry.
- **Important symbols/config**:
  - Constants: `defaultNamespace = "library"`, `repositoryChars`, `regRepoDelimiter = "/"`.
  - `Repository{Registry, repository}`.
  - `hasImplicitNamespace`: Docker Hub single-segment repos map to `library/...`.
  - `NewRepository(name, opts...)`: optional registry extraction if first segment contains `.` or `:`, validates repo chars/length, strict-mode implicit-namespace rejection.
  - `Scope(action)` -> `repository:<repo>:<action>`.
- **Dependencies**: `fmt`, `strings`, local `checkElement`, `NewRegistry`.
- **Integration role**: Core normalization layer shared by tag and digest references.
- **Risks**:
  - Registry detection heuristic (`.` or `:`) can misclassify edge-case names.
  - Char whitelist may differ from full upstream distribution spec.
- **Study notes**: `String()`/`Name()` return normalized form, not necessarily original input.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-containerregistry/pkg/name/tag.go`
- **Purpose**: Tag-qualified reference type with parse/default/validation and serialization.
- **Important symbols/config**:
  - `Tag{Repository, tag, original}`.
  - Constants: `tagChars`, `tagDelim = ":"`.
  - `NewTag(name, opts...)`: splits on `:`, avoids confusing registry port with tag via slash check on last segment, validates tag (or in strict mode validates even empty), defaults missing tag to configured default.
  - Implements `Reference`, JSON/text marshal/unmarshal.
- **Dependencies**: `strings`, local `NewRepository`, `checkElement`, options/errors.
- **Integration role**: Primary mutable reference form (`repo:tag`) and default parse path in `ParseReference`.
- **Risks**:
  - TODO indicates validation is not yet using official docker/distribution regexes.
  - `String()` preserves original input; downstream logs/comparisons may differ from normalized `Name()`.
- **Study notes**: Tag inference logic is subtle around host ports; good candidate for focused edge-case tests (`host:5000/repo`, `repo:tag`, `repo:`).

