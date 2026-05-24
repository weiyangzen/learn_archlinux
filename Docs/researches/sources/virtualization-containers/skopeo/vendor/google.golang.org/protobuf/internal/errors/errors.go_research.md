# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/errors/errors.go

Source group: `group-037758-ba9239c5485e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/errors/errors.go`

**Purpose**
- Internal protobuf error helper package that standardizes error creation/wrapping and provides a package-wide sentinel (`Error`) for classification via `errors.Is`.

**Important symbols / configuration**
- `var Error = errors.New("protobuf error")`:
  - Sentinel intended to match all package-produced errors.
- `New(f string, x ...any) error`:
  - Creates `*prefixError` with formatted message body.
- `Wrap(err error, f string, x ...any) error`:
  - Creates `*wrapError` that wraps another error and still classifies as protobuf error.
- `prefix` (package-level `var` initialized once):
  - Randomly selects `"proto:\u00a0"` (NBSP) or `"proto: "` (regular space) using `detrand.Bool()`.
  - Explicit anti-pattern defense against string comparison of errors.
- `prefixError`:
  - `Error()` returns `prefix + s`.
  - `Unwrap()` returns sentinel `Error`.
- `wrapError`:
  - `Error()` formats `prefix + message + ": " + underlying`.
  - `Unwrap()` returns underlying wrapped error.
  - `Is(target error)` returns `target == Error` (so `errors.Is(err, Error)` works).
- `format(f string, x ...any)`:
  - Strips nested protobuf prefixes by unwrapping known internal types before `fmt.Sprintf`.
- Helpers:
  - `InvalidUTF8(name string)`, `RequiredNotSet(name string)` convenience constructors.
- `SizeMismatchError` + `MismatchedSizeCalculation(...)`:
  - Dedicated typed error with calculated/measured size fields and issue reference in message.

**Dependencies**
- Stdlib: `errors`, `fmt`.
- Internal: `google.golang.org/protobuf/internal/detrand` (controls randomized prefix variant).

**Integration role**
- Used by protobuf internals to emit consistent, classifiable errors while preserving wrapped causes.
- Encourages callers to rely on `errors.Is` / typed checks rather than fragile text matching.
- Vendored under skopeo tree because protobuf is a transitive Go dependency.

**Risks / gotchas**
- Error strings are intentionally unstable (`NBSP` vs normal space), so tests or consumers using exact string equality may flake/fail.
- `format` only normalizes internal `*prefixError`/`*wrapError`; other wrapped forms keep their own formatting.
- `SizeMismatchError` is not tied to sentinel `Error` unless wrapped externally; handling may differ from `New`/`Wrap` errors.

**Study notes**
- Verify call sites use `errors.Is(err, errors.Error)` or `errors.As` (for `*SizeMismatchError`) instead of string checks.
- The package design intentionally separates:
  - classification (`Error`, `Is`, `Unwrap`)
  - display formatting (prefix randomization and chaining behavior).

