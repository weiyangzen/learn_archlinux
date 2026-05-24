# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/labels/validate.go

Source group: `group-033188-0d033ff068e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/labels/labels.go`

**Purpose**
Defines canonical containerd label key constants used across content/namespace metadata paths.

**Important symbols / configuration**
- `LabelUncompressed = "containerd.io/uncompressed"`
  - Marks compressed layer content with digest of corresponding uncompressed data.
- `LabelSharedNamespace = "containerd.io/namespace.shareable"`
  - Marks a namespace as shareable.
- `LabelDistributionSource = "containerd.io/distribution.source"`
  - Prefix-style label family for source provenance (example in comment: Docker Hub path).

**Dependencies**
- No imports; pure constant definitions.

**Integration role**
- Centralized key names prevent typo drift across call sites.
- Supports cross-component conventions in content store, namespace handling, and distribution provenance tracking.

**Risks**
- Semantics are comment-defined, not enforced here; misuse can happen if callers set malformed values.
- Any key string change would be a compatibility break for components expecting current names.

**Study notes**
- This file is a contract surface: the key names are stable API-like identifiers.
- Pair with validation/usage sites to understand where each label is required vs optional.

---

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/labels/validate.go`

**Purpose**
Provides a single label size guard: combined key+value must not exceed 4096 bytes.

**Important symbols / configuration**
- `maxSize = 4096`
  - Hard limit for `len(key)+len(value)`.
- `keyMaxLen = 64`
  - Only for error message truncation when oversize occurs.
- `Validate(k, v string) error`
  - Returns `nil` when within limit.
  - Returns wrapped `errdefs.ErrInvalidArgument` when too large.
  - Error includes byte total, max size, and (possibly truncated) key.

**Dependencies**
- `fmt` for formatted error construction.
- `github.com/containerd/errdefs` for typed invalid-argument classification.

**Integration role**
- Shared defensive check likely called before persisting labels in metadata/content APIs.
- Wrapping with `errdefs.ErrInvalidArgument` allows higher layers to map to consistent client/API error behavior.

**Risks**
- Uses `len(string)` (bytes), not rune count; non-ASCII labels hit limits sooner.
- Only total-size checked; key/value format rules are not validated here.
- Truncating key in error improves safety/readability but can reduce debugging precision for long similar prefixes.

**Study notes**
- Error typing is more important than message text for callers.
- If tracing label failures, inspect call sites to see whether `Validate` is universally enforced or selectively applied.

