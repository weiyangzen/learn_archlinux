# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/testutil/loopback/loopback_linux.go

Source group: `group-028757-c7724345f58a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/testutil/loopback/loopback_linux.go`

### Purpose
Linux-only test utility for creating and cleaning up a loopback block device backed by a temporary sparse file. It provides size inspection helpers for logical (`st_size`) vs allocated (`st_blocks*512`) size.

### Important symbols / configuration
- Build constraints: `//go:build linux` and `// +build linux`.
- `func New(size int64) (*Loopback, error)`:
  - Creates temp file (`os.CreateTemp`), truncates to `size`.
  - Attaches file to a loop device via `losetup --find --show`.
  - Returns `Loopback{File, Device, close}` where `close` detaches and deletes backing file.
- `type Loopback`:
  - `File string`: backing sparse file path.
  - `Device string`: loop device path from `losetup` (e.g. `/dev/loopX`).
  - `close func() error`: cleanup closure.
- `SoftSize()`: returns `os.Stat(file).Size()` (`st_size`).
- `HardSize()`: asserts `*syscall.Stat_t` and returns `Blocks * 512` (actual allocated blocks).
- `Close()`: runs cleanup closure.

### Dependencies
- Standard library: `os`, `os/exec`, `bytes`, `strings`, `syscall`, `errors`, `fmt`.
- External: `github.com/containerd/log` for debug logs.
- Runtime/system dependency: `losetup` executable and Linux loop device support.

### Integration role
Located under `vendor/.../testutil/loopback`, so this is test-support infrastructure used by continuity/containerd tests that need a real block device abstraction and sparse-file allocation behavior.

### Risks / edge cases
- Requires `losetup` in PATH and sufficient privileges/capabilities; failures are shell-command/runtime dependent.
- Cleanup is not idempotent-safe by design; repeated `Close()` may fail once device/file is already removed.
- `HardSize()` relies on Linux stat internals; portability intentionally limited by build tags.
- Resource leak risk if caller forgets `Close()` after successful `New()`.

### Study notes
- Good example of wrapping external system tooling in Go with detailed stdout/stderr error propagation.
- Demonstrates sparse-file semantics and difference between logical file size and disk allocation, useful for storage-layer tests.

