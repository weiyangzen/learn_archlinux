# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/overlayutils/overlayutils.go

Source group: `group-035742-2d81902d05d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/overlayutils/overlayutils.go`

**Purpose**
- Linux-only helper in `overlayutils` that builds a standardized “filesystem lacks `d_type`” error for storage drivers.

**Important symbols / configuration**
- `ErrDTypeNotSupported(driver, backingFs string) error`
- Uses `backingFs == "xfs"` special-case to append remediation text: reformat with `ftype=1`.
- Wraps returned error with `graphdriver.ErrNotSupported` via `%w`, so callers can detect capability failure programmatically.

**Dependencies**
- Standard lib: `fmt` for message formatting and wrapping.
- Internal dependency: `go.podman.io/storage/drivers` imported as `graphdriver` for `ErrNotSupported`.

**Integration role**
- Acts as shared error-construction logic for overlay/storage driver checks.
- Ensures consistent operator-facing guidance and consistent unsupported-feature signaling across call sites.

**Risks / caveats**
- String match on `"xfs"` is exact; any casing/alias differences must be normalized by caller.
- Guidance says “Reformat…”, which is destructive and operationally heavy; downstream UX/docs should contextualize this.
- Only one known FS-specific hint (`xfs`); other filesystems get generic message.

**Study notes**
- This function is mostly about error semantics and UX consistency, not detection logic itself.
- Key behavior to remember: error is both human-readable and machine-checkable due to `%w` + `ErrNotSupported`.

