# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/sourcepolicy/policy.go

Source group: `group-035590-5e4901836db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/sourcepolicy/policy.go`

### Purpose
Implements BuildKit-style source policy handling for build sources: parse JSON policy, validate rules, match source identifiers, and return enforcement decisions (`ALLOW`, `DENY`, `CONVERT`). Also provides helpers to normalize/image-prefix identifiers (`docker-image://...`).

### Important symbols / configuration
- `Action` enum: `ALLOW`, `DENY`, `CONVERT`.
- `MatchType` enum: `EXACT`, `WILDCARD`, `REGEX` (`REGEX` explicitly rejected in validation).
- Data model:
  - `Selector { identifier, matchType }`
  - `Updates { identifier, attrs }`
  - `Rule { action, selector, updates }`
  - `Policy { rules }`
  - `Decision { Action, TargetRef, Reason }`
- Entry points:
  - `LoadFromFile(path)` -> read + parse.
  - `Parse(data)` -> JSON unmarshal + `Validate`.
  - `Policy.Evaluate(sourceIdentifier)` -> first-match-wins decision.
- Matching:
  - `Rule.Matches` routes to exact or wildcard matching.
  - `wildcardMatch` supports `*` and `?` via recursive backtracking.
- Image ID helpers:
  - `ImageSourceIdentifier(imageRef)` adds/normalizes `docker-image://`.
  - `normalizeImageRef` uses Podman image reference parser; preserves `scratch`.
  - `ExtractImageRef` strips `docker-image://` prefix.

### Dependencies
- Stdlib: `encoding/json`, `fmt`, `os`, `strings`.
- External: `go.podman.io/image/v5/docker/reference` for canonical image name normalization.

### Integration role
This file is a policy core used by build flow components that resolve/approve source references before pulling/using them. It is responsible for deterministic rule evaluation and optional source rewriting, without requiring Dockerfile/Containerfile edits.

### Risks / edge cases
- **Default-match inconsistency:** comments/validation say empty `matchType` defaults to `EXACT`, but `Rule.Matches` defaults empty to `WILDCARD`. This can broaden matches unexpectedly.
- `REGEX` is declared but unsupported; configs using it fail validation.
- Wildcard matcher is recursive backtracking and can be expensive on adversarial patterns/long inputs.
- Matcher operates byte-wise, not rune-aware (potential Unicode mismatch behavior).
- `normalizeImageRef` falls back to original string on parse error, reducing normalization guarantees.

### Study notes
- Confirm intended default for `matchType` and align docs + validation + runtime behavior.
- Add focused tests for:
  - Empty `matchType` behavior.
  - Rule order precedence.
  - `CONVERT` validation requirements.
  - Wildcard pathological patterns/perf boundaries.
- If policy files are user-provided, consider hardened wildcard algorithm (iterative/DP) and clearer error signaling for invalid source identifiers.

