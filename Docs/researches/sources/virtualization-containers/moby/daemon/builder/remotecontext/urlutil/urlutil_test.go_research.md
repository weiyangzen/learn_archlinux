# Research: sources/virtualization-containers/moby/daemon/builder/remotecontext/urlutil/urlutil_test.go

Source group: `group-032399-5d589acc2e9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/urlutil/urlutil.go`

### Purpose
Utility package for Docker build-context parsing to classify input strings as:
- plain HTTP(S) URLs (`IsURL`)
- remote Git build contexts (`IsGitURL`)

It is explicitly scoped to Docker build behavior and backward compatibility, not general URL/Git validation.

### Important symbols / configuration
- `urlPathWithFragmentSuffix` (`lazyregexp.New(\.git(?:#.+)?$)`)
  - Matches `.git` suffix with optional fragment (`#...`).
  - Used only when string already has `http://` or `https://`.
- `IsURL(str string) bool`
  - Prefix check only: `http://` or `https://`.
- `IsGitURL(str string) bool`
  - True when:
    - HTTP(S) + `.git` (+ optional fragment), or
    - prefix is one of `git://`, `github.com/`, `git@`.

### Dependencies
- Standard lib: `strings`
- Internal: `github.com/moby/moby/v2/daemon/internal/lazyregexp`

### Integration role
Sits in remote build-context selection logic: helps decide whether a user-supplied context should be treated as remote Git vs non-remote/local path. Comments indicate callers must still do local-path existence checks for the `github.com/` legacy shorthand case.

### Risks / edge behavior
- Deliberately non-validating; can accept malformed-but-prefixed strings.
- `github.com/` shorthand can misclassify without caller-side local-path checks.
- HTTP(S) Git detection is strict on `.git` suffix; valid repos without `.git` won’t match.
- Fragment parsing semantics are documented here but not enforced by this helper beyond regex shape.

### Study notes
- Backward compatibility is a design constraint (legacy shorthand preserved).
- Function is policy-oriented, not RFC/git-url correctness-oriented.
- Important to trace caller behavior for path existence checks and fragment interpretation.

---

## FILE: `sources/virtualization-containers/moby/daemon/builder/remotecontext/urlutil/urlutil_test.go`

### Purpose
Unit coverage for `IsGitURL` classification behavior with expected accepted/rejected patterns.

### Important symbols / configuration
- `gitUrls`: expected true for canonical git schemes and HTTP(S) `.git` with fragments.
- `incompleteGitUrls`: currently `github.com/moby/moby/v2`, expected true (legacy shorthand behavior).
- `invalidGitUrls`: expected false:
  - malformed fragment ordering (`.git:#branch`)
  - missing `.git` in HTTPS path (`https://github.com/docker/dgit`)

### Dependencies
- Standard lib: `testing`
- Same package tests call exported helpers directly.

### Integration role
Locks in current compatibility contract of `IsGitURL`, especially acceptance of `github.com/` shorthand and rejection of near-miss HTTPS paths.

### Risks / gaps
- No direct tests for `IsURL`.
- No table-driven subtests (`t.Run`) for per-case isolation/reporting.
- Coverage appears focused on known prefixes/suffixes; lacks broader malformed inputs and local-path ambiguity scenarios.

### Study notes
- Test expectations reflect intentional permissive behavior, not strict URL validity.
- Any future tightening of `IsGitURL` likely needs coordinated test updates and migration handling.

