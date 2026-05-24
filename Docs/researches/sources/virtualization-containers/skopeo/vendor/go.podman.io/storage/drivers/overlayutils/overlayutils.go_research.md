# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlayutils/overlayutils.go

Source group: `group-037550-c128eda8ddfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlayutils/overlayutils.go`

### Purpose
Linux-only helper in `overlayutils` that builds a standardized, user-facing error when an overlay storage driver detects missing `d_type` support on the backing filesystem.

### Important Symbols / Configuration
- `ErrDTypeNotSupported(driver, backingFs string) error`
  - Constructs an error message explaining that lack of `d_type` support is unsupported.
  - Adds an XFS-specific remediation hint when `backingFs == "xfs"`: reformat with `ftype=1`.
  - Wraps `graphdriver.ErrNotSupported` using `%w` for programmatic error classification.
- Build tag: `//go:build linux`
  - Ensures this file only participates in Linux builds.

### Dependencies
- Standard library: `fmt` for message formatting and wrapping.
- External/internal package alias: `graphdriver "go.podman.io/storage/drivers"`
  - Uses `graphdriver.ErrNotSupported` as the canonical underlying error.

### Integration Role
- Likely called by storage/overlay driver validation paths to fail early on unsupported filesystems.
- Error wrapping enables upstream callers to detect “not supported” via unwrapping/`errors.Is`, while still preserving detailed operator guidance.

### Risks / Edge Cases
- String match for XFS is exact (`"xfs"`); variant casing/naming would miss the targeted hint.
- Message claims incorrect behavior risk; this is strong wording by design, but depends on caller passing accurate `driver`/`backingFs`.
- No localization/internationalization; diagnostics are English-only.

### Study Notes
- This function is policy + UX oriented, not logic-heavy: it standardizes both compatibility stance and remediation text.
- The `%w` wrapping is the key integration detail for robust upstream error handling.

