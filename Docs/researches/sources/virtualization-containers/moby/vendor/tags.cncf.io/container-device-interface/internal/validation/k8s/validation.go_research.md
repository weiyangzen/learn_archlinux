# Research: sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/validation.go

Source group: `group-034548-3c91ae26cbce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/objectmeta.go`

**Purpose**
- Provides Kubernetes-style validation helpers for annotation maps.
- Enforces annotation key syntax and total annotation payload size.

**Important symbols/configuration**
- `TotalAnnotationSizeLimitB = 256 * (1 << 10)` sets a 256 KiB cap.
- `ValidateAnnotations(annotations, path)`:
  - Validates each key with `IsQualifiedName(strings.ToLower(k))` (case-insensitive handling for keys).
  - Validates aggregate size via `ValidateAnnotationsSize`.
  - Aggregates all failures with `errors.Join`.
- `ValidateAnnotationsSize` sums `len(key)+len(value)` across entries and errors if above limit.

**Dependencies**
- Standard library: `errors`, `fmt`, `strings`.
- Internal dependency on sibling validator `IsQualifiedName` from `validation.go`.

**Integration role**
- Acts as object-metadata guardrail for CDI/K8s-like config ingestion in vendored validation layer.
- `path` parameter is used to produce field-scoped error messages for upstream callers.

**Risks**
- Size check is byte-length (`len`), while comment says “characters”; multi-byte UTF-8 can make wording ambiguous.
- Error ordering may be map-iteration dependent (non-deterministic key order).
- Lowercasing key before validation intentionally relaxes case sensitivity; behavior differs from strict raw-key validation.

**Study notes**
- This is adapted K8s logic, so behavior consistency with upstream Kubernetes validation is likely intentional.
- `errors.Join` enables multi-error reporting instead of fail-fast, useful for batch diagnostics.

---

### `sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/internal/validation/k8s/validation.go`

**Purpose**
- Core string/identifier validation primitives adapted from Kubernetes `apimachinery`.
- Encodes DNS, label, and qualified-name constraints used by metadata validation.

**Important symbols/configuration**
- Qualified name rules:
  - `qualifiedNameFmt`, `qualifiedNameRegexp`, `qualifiedNameMaxLength=63`.
  - `IsQualifiedName` supports optional `prefix/name` where prefix must satisfy `IsDNS1123Subdomain`.
- Label rules:
  - `LabelValueMaxLength=63`, `IsValidLabelValue`.
- DNS rules:
  - `IsDNS1123Label`, `IsDNS1123Subdomain` (`max 253`), `IsDNS1035Label`.
  - `IsWildcardDNS1123Subdomain` for `*.` prefixed subdomains.
- Error message helpers:
  - `MaxLenError`, `RegexError`, `EmptyError`, `InclusiveRangeError`, `prefixEach`.

**Dependencies**
- Standard library only: `fmt`, `regexp`, `strings`.
- No external runtime dependencies in this file; it is a reusable utility module.

**Integration role**
- Foundational validator used by higher-level metadata checks (e.g., `ValidateAnnotations` in `objectmeta.go`).
- Centralizes canonical error text and regex constraints so callers can uniformly validate names/labels/domains.

**Risks**
- Regex compilation for wildcard subdomain happens inside function on every call (`MustCompile` per invocation), adding avoidable overhead.
- `prefixEach` mutates the input slice in place; safe here but can surprise callers if reused.
- Regex and limit constants are strict/lowercase-oriented for DNS paths; callers must normalize input when appropriate (as done for annotation keys).

**Study notes**
- Error API returns `[]string` rather than `error`, enabling multi-violation reporting per field.
- The file’s constants and helper text effectively define the validation contract expected across vendored components.

