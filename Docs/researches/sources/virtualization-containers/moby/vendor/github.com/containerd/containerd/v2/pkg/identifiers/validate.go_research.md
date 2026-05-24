# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/identifiers/validate.go

Source group: `group-033186-edeae01918b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/identifiers/validate.go`

### Purpose
Implements containerd’s shared identifier validation logic, enforcing a strict, filesystem-safe naming format and returning standardized invalid-argument errors.

### Important symbols / configuration
- `const maxLength = 76`: hard upper bound on identifier length.
- `const alphanum = [A-Za-z0-9]+`: identifier segments must be alphanumeric.
- `const separators = [._-]`: only dot, underscore, and hyphen are allowed as separators.
- `identifierRe`: compiled anchored regex:
  - effectively `^[A-Za-z0-9]+(?:[._-](?:[A-Za-z0-9]+))*$`
  - enforces: starts alnum, separators only between non-empty alnum segments, no trailing separator.
- `Validate(s string) error`:
  - rejects empty string.
  - rejects length > 76.
  - rejects regex mismatch.
  - wraps failures with `errdefs.ErrInvalidArgument`.
- Helpers:
  - `reGroup`, `reAnchor` for regex construction clarity.

### Dependencies
- `fmt`: error formatting.
- `github.com/containerd/containerd/v2/internal/lazyregexp`: lazy regex compilation utility.
- `github.com/containerd/errdefs`: canonical `ErrInvalidArgument` error classification.

### Integration role
This is a low-level shared guardrail for identifier inputs across containerd codepaths (vendored into Moby here), ensuring consistent acceptance rules and consistent error typing for upstream handling and API behavior.

### Risks / edge considerations
- Length cap (`76`) is policy-sensitive; changing it affects compatibility/acceptance behavior across components.
- Allowed charset is intentionally narrow; identifiers with Unicode or additional symbols are rejected.
- Mixed case is accepted, so case-sensitive vs case-insensitive filesystem behavior may still require caller awareness.
- Regex pattern is strict about segment structure; identifiers with repeated separators or leading/trailing separators are invalid.

### Study notes
- Validation model resembles RFC 1035-style label separation but is relaxed for mixed case and numerals after dots (per comments).
- Error wrapping with `errdefs.ErrInvalidArgument` is important for callers that branch on error class rather than message text.

