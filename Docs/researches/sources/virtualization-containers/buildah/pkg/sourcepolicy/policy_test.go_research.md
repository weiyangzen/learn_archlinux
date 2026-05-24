# Research: sources/virtualization-containers/buildah/pkg/sourcepolicy/policy_test.go

Source group: `group-027299-cfda8f5d2555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/pkg/sourcepolicy/policy.go`

**Purpose**
Implements BuildKit-style source policy parsing, validation, and evaluation for build source identifiers, mainly to allow, deny, or rewrite image sources at build time.

**Important Symbols / Configuration**
- `Action` enum: `ALLOW`, `DENY`, `CONVERT`.
- `MatchType` enum: `EXACT`, `WILDCARD`, `REGEX` (explicitly rejected).
- Core structs: `Selector`, `Updates`, `Rule`, `Policy`, `Decision`.
- `Parse` and `LoadFromFile`: JSON ingestion + validation pipeline.
- `Policy.Validate` / `Rule.Validate`: enforces required fields and supported values.
- `Policy.Evaluate`: ordered rule evaluation, first match wins, returns `Decision`.
- `Rule.Matches`: dispatches exact/wildcard matching.
- `matchWildcard`/`wildcardMatch`: custom `*` / `?` glob engine.
- `ImageSourceIdentifier`, `normalizeImageRef`, `ExtractImageRef`: conversion between plain image refs and `docker-image://...` identifiers.

**Dependencies**
- Standard library: `encoding/json`, `fmt`, `os`, `strings`.
- External: `go.podman.io/image/v5/docker/reference` for normalized container image parsing.

**Integration Role**
This package is the policy decision point between raw source references used in builds and enforcement/transformation logic expected by BuildKit-compatible policy files. Upstream callers can load once, evaluate each source, then enforce deny or replace behavior.

**Risks / Gaps**
- Comment/code mismatch: `Selector.MatchType` comment says default is `EXACT`, but `Rule.Matches` defaults empty `matchType` to `WILDCARD`.
- Wildcard matcher is recursive and can become expensive on adversarial patterns/inputs (backtracking-like behavior).
- Wildcard operates byte-wise, not rune-wise; likely fine for ASCII identifiers but not fully Unicode-safe.
- `CONVERT` only validates presence of `updates.identifier`; no validation that target is a valid source identifier.
- `REGEX` is declared in API but intentionally unsupported; compatibility expectation must be documented clearly.

**Study Notes**
- “First matching rule wins” is central behavior and should be preserved if refactoring.
- Nil-safe `Evaluate` (`p == nil`) is intentional and useful for callers.
- `normalizeImageRef` gracefully degrades by returning original ref when parse fails, avoiding hard failures during identifier construction.


## FILE: `sources/virtualization-containers/buildah/pkg/sourcepolicy/policy_test.go`

**Purpose**
Provides table-driven coverage for parsing/validation, file loading, rule evaluation semantics, wildcard behavior, and source-identifier helper functions.

**Important Symbols / Cases Covered**
- `TestParse`: valid/invalid JSON, required fields, unknown enums, unsupported `REGEX`, `CONVERT` update requirements.
- `TestLoadFromFile`: file I/O success/failure paths and parse error propagation.
- `TestEvaluate`: nil/empty policy behavior, exact and wildcard matching, convert target propagation, and rule ordering (“first match wins”).
- `TestWildcardMatch`: focused unit matrix for `*` and `?` behavior across simple and realistic docker-image patterns.
- `TestImageSourceIdentifier`: normalization expectations (default registry/library, user namespaces, custom registries, digest refs, `scratch`).
- `TestExtractImageRef`: prefix stripping and pass-through for non-docker-image schemes.

**Dependencies**
- Standard testing stack: `testing`, `strings`, `os`, `filepath`.

**Integration Role**
Acts as behavioral contract for the policy engine and identifier canonicalization. It protects compatibility with BuildKit-style selector strings and expected policy evaluation outcomes.

**Risks / Gaps**
- No explicit test for the empty `matchType` default semantics; current tests don’t expose the comment/code default mismatch.
- No performance/large-input tests for wildcard recursion.
- No tests for malformed `updates.identifier` format (only emptiness).
- No direct test asserting `Decision.Reason` content stability (could matter if consumers parse/display it).

**Study Notes**
- The table-driven style is comprehensive and easy to extend; add default `matchType` tests first.
- Current coverage strongly validates error message fragments, so wording changes can break tests; keep error text intentional.
- Helper-function tests encode expected image normalization policy and should be treated as canonical behavior.

