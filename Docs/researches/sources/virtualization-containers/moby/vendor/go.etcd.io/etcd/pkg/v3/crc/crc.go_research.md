# Research: sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/crc/crc.go

Source group: `group-034101-f37694156300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/go.etcd.io/etcd/pkg/v3/crc/crc.go`

### Purpose
Small utility package that provides a `hash.Hash32` implementation for CRC-32, with one key tweak versus standard constructors: it can start from a previous CRC value (`prev`) to continue checksum computation across chunks/records.

### Important symbols / configuration
- `const Size = 4`: CRC-32 output size in bytes.
- `type digest struct { crc uint32; tab *crc32.Table }`: internal hash state + polynomial table.
- `New(prev uint32, tab *crc32.Table) hash.Hash32`:
  - Creates a seeded CRC hasher (`prev` initial state).
  - Comment notes this is a modification from standard behavior.
- Methods implementing `hash.Hash32`:
  - `Size()`, `BlockSize()` (reports `1`),
  - `Reset()` (sets `crc` to `0`),
  - `Write(p)` updates with `crc32.Update`,
  - `Sum32()` returns current checksum,
  - `Sum(in)` appends checksum bytes in big-endian order.

### Dependencies
- Standard library only:
  - `hash` (interface),
  - `hash/crc32` (table + update routine).

### Integration role
Acts as a thin adapter around `crc32.Update` so callers can treat seeded/incremental CRC as a normal `hash.Hash32`. In vendored etcd/moby code, this is likely used where CRC must continue from prior state rather than always starting fresh.

### Risks / edge cases
- `Reset()` discards original seed and resets to `0`; callers expecting reset-to-initial-seed may be surprised.
- `tab` validity is caller-controlled; bad/nil table can break behavior.
- Not concurrency-safe (mutable internal state).
- `Sum()` byte order is fixed (big-endian); consumers must interpret consistently.

### Study notes
- Compare with `hash/crc32.New` to understand why seeded initialization is needed.
- `Sum()` does not alter internal state; `Write()` is the only mutating data path.
- This package is intentionally minimal: policy (which polynomial/table, when to seed/reset) is left to callers.

