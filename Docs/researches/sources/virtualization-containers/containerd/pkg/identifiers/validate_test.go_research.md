# Research: sources/virtualization-containers/containerd/pkg/identifiers/validate_test.go

Source group: `group-028520-a9dd88b083af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/identifiers/validate.go`

- **Purpose:** Defines shared identifier validation rules for containerd, with constraints intended to keep identifiers safe as filesystem path components.
- **Important symbols/configuration:**
  - `maxLength = 76`: hard upper bound.
  - `alphanum = [A-Za-z0-9]+`, `separators = [._-]`.
  - `identifierRe`: `^alphanum(?:separator(?:alphanum))*$` (built via `reGroup`/`reAnchor`), which enforces alternating alphanumeric segments and single separators.
  - `Validate(s string) error`: checks non-empty, length, regex; wraps failures with `errdefs.ErrInvalidArgument`.
- **Dependencies:**
  - `github.com/containerd/containerd/v2/internal/lazyregexp` for lazily-compiled regex.
  - `github.com/containerd/errdefs` for typed invalid-argument classification.
  - `fmt` for contextual error formatting.
- **Integration role:** Canonical validation entry point likely reused across APIs/components that accept user/system identifiers, giving consistent acceptance rules and error typing.
- **Risks/edge cases:**
  - Restrictive pattern disallows repeated separators (`__`, `--`, `..`) and leading/trailing separators; callers may be surprised if expecting looser naming.
  - Length limit (`76`) is policy-sensitive; changing it can affect compatibility/storage assumptions.
  - Regex string in error (`%v`) may leak rule internals into user-facing errors (usually acceptable, but notable).
- **Study notes:** This intentionally diverges from strict DNS-style labels (allows mixed case and numerals after dots) while still avoiding path-unsafe constructs like `/` and traversal-like forms.

## `sources/virtualization-containers/containerd/pkg/identifiers/validate_test.go`

- **Purpose:** Verifies acceptance/rejection behavior and error classification for `Validate`.
- **Important symbols/configuration:**
  - `TestValidIdentifiers`: covers mixed case, dots, dashes, underscores, numeric-heavy names, and exact max length (`strings.Repeat("a", maxLength)`).
  - `TestInvalidIdentifiers`: covers empty, slashes, repeated separators, bad separator placement, over-length, and punycode-like/double-dash patterns.
  - Uses `errdefs.IsInvalidArgument(err)` to assert semantic error type, not just non-nil failure.
- **Dependencies:**
  - `testing`, `strings`.
  - `github.com/containerd/errdefs` for typed error assertions.
- **Integration role:** Locks down identifier policy as a contract; prevents accidental regex/policy drift in future refactors.
- **Risks/edge cases:**
  - Tests are table-driven but do not assert exact error messages, so message regressions are not caught.
  - No fuzz/property test here; subtle regex changes could still pass current examples.
- **Study notes:** The valid/invalid sets clearly document intended policy, especially around “tasteful” underscore/dash usage and path-safety-related rejections (`foo/foo`, `foo/..`).

