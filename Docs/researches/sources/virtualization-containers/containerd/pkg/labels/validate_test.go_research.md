# Research: sources/virtualization-containers/containerd/pkg/labels/validate_test.go

Source group: `group-028527-d25bf1a55ea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/labels/labels.go`

**Purpose**
Defines canonical containerd label key constants used across content and namespace metadata.

**Important symbols / configuration**
- `LabelUncompressed = "containerd.io/uncompressed"`  
  Used on compressed layer content; value should be digest of uncompressed blob.
- `LabelSharedNamespace = "containerd.io/namespace.shareable"`  
  Marks a namespace as shareable.
- `LabelDistributionSource = "containerd.io/distribution.source"`  
  Prefix-style label for origin metadata (example in comment shows suffixing by registry domain).

**Dependencies**
- No imports; pure constant definitions.

**Integration role**
- Provides central, typo-safe label names for other containerd components (content store, namespace handling, distribution tracking).

**Risks**
- These are de facto API strings; changing them would break cross-component semantics and existing metadata.
- `LabelDistributionSource` implies a key-pattern convention not enforced here.

**Study notes**
- Track where each constant is read/written to understand lifecycle of content provenance and namespace sharing behavior.

---

### `sources/virtualization-containers/containerd/pkg/labels/validate.go`

**Purpose**
Implements validation guard for label key/value size constraints.

**Important symbols / configuration**
- `maxSize = 4096`: max combined byte length of key + value.
- `keyMaxLen = 64`: truncation limit for key shown in error text (message hygiene only).
- `Validate(k, v string) error`:
  - Accepts when `len(k)+len(v) <= 4096`.
  - On overflow, returns wrapped `errdefs.ErrInvalidArgument` via `fmt.Errorf(... %w ...)`.
  - Truncates displayed key in error if key is long.

**Dependencies**
- Standard: `fmt`
- Internal: `github.com/containerd/errdefs` for typed invalid-argument classification.

**Integration role**
- Common validation primitive likely called before persisting labels in metadata/content APIs to enforce storage and API contract limits.

**Risks**
- Uses Go `len(string)` (bytes), not rune count; multibyte UTF-8 labels hit limits earlier.
- Only total size is checked; no key format, prefix, charset, or reserved-name validation.
- Key truncation is only for error output; debugging may still lose full offending key context.

**Study notes**
- Confirm call sites consistently enforce `Validate` before DB writes and API acceptance.
- Check if other layers add stricter semantic validation (e.g., allowed prefixes).

---

### `sources/virtualization-containers/containerd/pkg/labels/validate_test.go`

**Purpose**
Unit-tests boundary behavior and error typing for `Validate`.

**Important symbols / coverage**
- `TestValidLabels`:
  - Verifies small key/value and exact-boundary-near case (`1 + 4095`) pass.
- `TestInvalidLabels`:
  - Verifies overflow (`4096 + 1`) fails.
  - Confirms classification with `errdefs.IsInvalidArgument`.
- `TestLongKey`:
  - Exercises long-key scenarios around `keyMaxLen` and `maxSize`.
  - Confirms validity at boundary and invalidity when total exceeds max.
  - Uses `assert.ErrorIs(..., errdefs.ErrInvalidArgument)`.

**Dependencies**
- Standard: `strings`, `testing`
- Internal: `github.com/containerd/errdefs`
- External test helper: `github.com/stretchr/testify/assert`

**Integration role**
- Locks in contract: size limit is inclusive at 4096 and invalid argument typing is preserved for callers relying on structured error handling.

**Risks / gaps**
- No assertion on error message content or key truncation behavior.
- No multibyte UTF-8 cases (byte-vs-character expectation remains implicit).
- No table-driven explicit edge for exactly `4096` with varied key/value shapes beyond current cases.

**Study notes**
- Add focused tests if future work depends on message stability or Unicode handling.
- Current tests strongly protect the core error-classification contract.

