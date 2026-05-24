# Research: sources/virtualization-containers/podman/vendor/github.com/moby/patternmatcher/patternmatcher.go

Source group: `group-035360-157ff560e36c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/patternmatcher/LICENSE`
- **Purpose**: Declares Apache License 2.0 terms for vendored `moby/patternmatcher` code (copyright notice: Docker, 2013–2018).
- **Important clauses/configuration**:
  - Copyright + patent grant (Sections 2–3).
  - Redistribution obligations (Section 4): include license, mark modifications, preserve notices, propagate `NOTICE` attributions.
  - Warranty/liability disclaimers (Sections 7–8).
  - Patent-termination trigger on patent litigation (Section 3).
- **Dependencies**: Legal dependency for compliance, not runtime code.
- **Integration role**: Governs how Podman can vendor, modify, and redistribute this package.
- **Risks**:
  - Missing attribution/NOTICE propagation in downstream distributions.
  - Noncompliant modified-file notice handling.
  - Patent-license termination exposure if litigation conditions are triggered.
- **Study notes**: Track this file together with `NOTICE` in release/compliance checks.

### `sources/virtualization-containers/podman/vendor/github.com/moby/patternmatcher/NOTICE`
- **Purpose**: Required attribution notice for Docker-origin software plus export-control/legal-counsel warning text.
- **Important content**:
  - Product attribution to Docker.
  - Export-law caution and external references (`bis.doc.gov`, Apache crypto note).
- **Dependencies**: Tied to Apache-2.0 Section 4(d) NOTICE redistribution behavior.
- **Integration role**: Must be preserved where derivative distributions require NOTICE inclusion.
- **Risks**:
  - Dropping this text in packaging can create attribution/compliance gaps.
  - Misinterpreting notice text as license terms (it is informational, not a license override).
- **Study notes**: Keep NOTICE handling explicit in build/release pipelines for vendored components.

### `sources/virtualization-containers/podman/vendor/github.com/moby/patternmatcher/patternmatcher.go`
- **Purpose**: Implements glob-like path pattern matching with inclusion/exclusion semantics (including `!`, `*`, `?`, `**`) for filesystem filtering.
- **Important symbols/configuration**:
  - `PatternMatcher` with ordered `patterns []*Pattern` and `exclusions` flag.
  - Constructors/APIs: `New`, `Exclusions`, `Patterns`.
  - Matching APIs:
    - Deprecated/buggy: `Matches`, `MatchesUsingParentResult`, package-level `Matches`.
    - Preferred: `MatchesOrParentMatches`, `MatchesUsingParentResults`, package-level `MatchesOrParentMatches`.
  - `Pattern` internals: `matchType` (`exact/prefix/suffix/regexp`), `cleanedPattern`, cached compiled regex.
  - `compile()` converts glob syntax to regex; special Windows separator handling and regex escaping via `escapeBytes`/`shouldEscape`.
- **Dependencies**: Go stdlib only (`filepath`, `regexp`, `scanner`, `strings`, `os`, `utf8`, `errors`).
- **Integration role**: Core vendored utility likely used by higher-level ignore/filter logic during file traversal and build-context selection.
- **Risks**:
  - API footguns: deprecated methods are explicitly documented as buggy.
  - Not concurrency-safe for matching calls.
  - Semantics are order-dependent (later exclusions/inclusions can flip result).
  - Cross-platform path separator behavior (`filepath.FromSlash`, Windows backslash logic) can cause subtle mismatches.
  - Pattern syntax edge cases (`\`, `[]`, `**`) rely on custom translation and may diverge from user expectations.
- **Study notes**:
  - Prefer tracing call sites to ensure only non-deprecated APIs are used.
  - Verify traversal code passes and reuses `MatchInfo` correctly for performance and correctness.
  - Add/inspect tests focused on parent-directory matching, negation order, and Windows path cases.

