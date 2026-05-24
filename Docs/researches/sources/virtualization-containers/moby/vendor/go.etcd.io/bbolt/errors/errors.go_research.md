# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/errors/errors.go

Source group: `group-034087-4cb6c8a4f0d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.etcd.io/bbolt/errors/errors.go`

### Purpose
Defines the canonical exported error values for vendored `bbolt` operations, grouped by lifecycle stage:
- DB open/state errors
- transaction errors
- bucket/key/value mutation errors

These are sentinel errors (`errors.New(...)`) intended for direct comparison and stable API behavior.

### Important symbols / configuration
DB/open state:
- `ErrDatabaseNotOpen`
- `ErrInvalid`
- `ErrInvalidMapping`
- `ErrVersionMismatch`
- `ErrChecksum`
- `ErrTimeout`

Transaction state:
- `ErrTxNotWritable`
- `ErrTxClosed`
- `ErrDatabaseReadOnly`
- `ErrFreePagesNotLoaded`

Bucket/data operations:
- `ErrBucketNotFound`
- `ErrBucketExists`
- `ErrBucketNameRequired`
- `ErrKeyRequired`
- `ErrKeyTooLarge`
- `ErrValueTooLarge`
- `ErrIncompatibleValue`
- `ErrSameBuckets`
- `ErrDifferentDB`

No runtime config/constants here; this file is purely error declarations.

### Dependencies
- Only standard library package: `errors`.

### Integration role
- Central error namespace for vendored `bbolt` internals and callers.
- Supports predictable error handling branches in higher layers (including Moby code paths using this vendor tree).
- Error text is part of diagnostics/logging; exported vars are the stronger contract than message strings.

### Risks
- Sentinel coupling: downstream code may rely on exact variable identity and/or message text.
- Vendor divergence risk: if upstream `bbolt` adds/changes errors, local handling can become stale.
- Wrapping behavior elsewhere (`fmt.Errorf("%w", ...)`) can affect equality checks unless `errors.Is` is used by callers.

### Study notes
- Map each error to its throw sites in vendored `bbolt` for full failure-path understanding.
- Check whether Moby-side code compares by `==` or uses `errors.Is`; prefer `errors.Is` for wrapped propagation.
- `ErrDifferentDB`/`ErrSameBuckets` indicate support for bucket move semantics that may be easy to miss when reviewing API usage.

