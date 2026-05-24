# Research: sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/objectmeta.go

Source group: `group-036039-05f4e0e1ade4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/objectmeta.go`

**Purpose**
- Provides Kubernetes-style validation helpers for annotation maps: key format validation plus aggregate size limit enforcement.
- Acts as a thin adaptation layer from upstream `k8s.io/apimachinery` object metadata validation.

**Important symbols / configuration**
- `TotalAnnotationSizeLimitB = 256 * 1024`: hard cap for combined annotation key+value byte length.
- `ValidateAnnotations(annotations, path) error`:
  - Lowercases each annotation key before validating with `IsQualifiedName`.
  - Accumulates all key-format errors.
  - Adds size-limit error from `ValidateAnnotationsSize`.
  - Returns combined error via `errors.Join`.
- `ValidateAnnotationsSize(annotations) error`:
  - Sums `len(key)+len(value)` across map entries.
  - Fails if above `TotalAnnotationSizeLimitB`.

**Dependencies**
- Internal dependency on `IsQualifiedName` from sibling `validation.go`.
- Standard library: `errors`, `fmt`, `strings`.

**Integration role**
- Central entry point for validating annotation metadata in CDI/K8s-shaped objects before acceptance/serialization.
- `path` parameter is used to produce context-rich error messages for higher-level schema/object validators.

**Risks / edge cases**
- Size is measured with Go `len` (bytes), while comments/messages say “characters”; multibyte UTF-8 may make this slightly misleading.
- Lowercasing keys before validation relaxes case sensitivity vs strict raw-key regex checks; intentional per Kubernetes comment but worth remembering.
- Error ordering can be nondeterministic due to map iteration order.

**Study notes**
- `errors.Join` means callers may need `errors.Is/As` or string splitting if they want structured per-field reporting.
- This file relies on upstream-compatible behavior; compare against Kubernetes updates when vendored code is bumped.

---

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/validation.go`

**Purpose**
- Defines core Kubernetes-style string validators (qualified names, labels, DNS labels/subdomains, wildcard subdomains) and reusable error message constructors.
- Serves as foundational validation primitives used by higher-level metadata/object checks.

**Important symbols / configuration**
- Qualified name rules:
  - `qualifiedNameFmt`, `qualifiedNameMaxLength=63`, `IsQualifiedName(value)`.
  - Supports optional `<dns-subdomain>/name` prefix split.
- Label validation:
  - `labelValueFmt`, `LabelValueMaxLength=63`, `IsValidLabelValue(value)`.
- DNS validators:
  - `IsDNS1123Label`, `IsDNS1123Subdomain` (`max=253`), `IsDNS1035Label`.
- Wildcard DNS:
  - `IsWildcardDNS1123Subdomain` for `*.example.com` style domains.
- Error helpers:
  - `MaxLenError`, `RegexError`, `EmptyError`, `InclusiveRangeError`, `prefixEach`.

**Dependencies**
- Standard library only: `fmt`, `regexp`, `strings`.
- Used by sibling validation code (e.g., annotation key checks in `objectmeta.go`).

**Integration role**
- Provides deterministic validation contracts and human-readable failure messages for any CDI code path reusing Kubernetes naming semantics.
- Encapsulates regex constants and max-length policy so callers avoid duplicating rules.

**Risks / edge cases**
- `IsWildcardDNS1123Subdomain` compiles regex on each call; functionally correct but avoidable runtime overhead in hot paths.
- Validation is ASCII/lowercase-centric for DNS forms; internationalized names are intentionally rejected.
- `RegexError` builds long strings and includes raw regex text; useful for debugging but noisy for end-user UX unless wrapped.
- `prefixEach` mutates the input slice in place; safe internally here but easy to misuse if shared slices are passed.

**Study notes**
- Rule composition is layered: DNS validators feed qualified-name prefix validation, which then feeds metadata checks.
- This file is vendored/adapted from a fixed Kubernetes commit; behavior drift versus newer upstream versions is a maintenance point.

