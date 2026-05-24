# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/continuity/fs/fstest/compare_windows.go

Source group: `group-028752-372b7bb534c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `compare.go`
- Purpose: High-level directory equivalence checks for tests by converting filesystem trees into `continuity` manifests and diffing resources.
- Key symbols: `CheckDirectoryEqual(d1, d2)` builds contexts/manifests and fails on `diffResourceList(...).HasDiff()`. `CheckDirectoryEqualWithApplier(root, a)` materializes an `Applier` into a temp dir, then compares.
- Dependencies: `github.com/containerd/continuity` (`NewContext`, `BuildManifest`), stdlib `os` tempdir lifecycle.
- Integration role: Core assertion utility used by test harnesses to validate filesystem mutation behavior.
- Risks: Comparison fidelity depends on lower-level `compareResource*` logic; temp apply can miss issues if `Applier.Apply` is nondeterministic or environment-sensitive.
- Study notes: Follow into `continuity_util.go` for exact diff semantics and ignored additions behavior.

## `compare_unix.go`
- Purpose: Unix build variant for metadata ignore-list configuration.
- Key symbols: `var metadataFiles map[string]bool` declared but left nil.
- Dependencies: Build tag `//go:build !windows`.
- Integration role: Causes Unix behavior in `HasDiff()` to treat additions strictly (no metadata exceptions).
- Risks: Nil map is safe for reads, but any future write would panic; behavior is implicit (empty/nil means “no ignored additions”).
- Study notes: Compare with Windows map in `compare_windows.go` to understand platform asymmetry.

## `compare_windows.go`
- Purpose: Windows-specific metadata allowlist for files/dirs that may appear in layer mounts but should not fail comparisons.
- Key symbols: `metadataFiles` map with known paths under `System Volume Information`, `WcSandboxState`, `Windows\System32\config\*`.
- Dependencies: Windows-only compile selection (paired with `compare_unix.go`).
- Integration role: `resourceListDifference.HasDiff()` ignores additions if path is in this map.
- Risks: Path matching is exact-string based; path normalization/casing mismatches can produce false diffs.
- Study notes: Keep this list synchronized with actual Windows snapshot/filter behavior.

## `continuity_util.go`
- Purpose: Implements manifest-resource diffing and resource-level equality checks.
- Key symbols: `resourceUpdate`, `resourceListDifference` (`Additions`, `Deletions`, `Updates`), `HasDiff()`, `diffResourceList`, `compareResource`, `compareResourceTypes`, per-type comparers.
- Dependencies: `continuity.Resource` interfaces/types (`RegularFile`, `Directory`, `SymLink`, `NamedPipe`, `Device`).
- Integration role: Comparison engine behind `CheckDirectoryEqual`.
- Risks:
  - `diffResourceList` is merge-style and assumes comparable path ordering between lists.
  - `compareDirectory`/`compareNamedPipe` always return true (only generic metadata checked elsewhere).
  - TODO notes indicate missing xattr checks; potential false negatives for metadata-sensitive tests.
- Study notes: `HasDiff` platform behavior hinges on `metadataFiles`; regular file checks include size, hardlink paths array, and digest arrays.

## `file.go`
- Purpose: Defines composable filesystem mutation primitives for tests (`Applier` pattern).
- Key symbols: `Applier` interface, `applyFn`, constructors (`CreateFile`, `CreateRandomFile`, `Remove`, `RemoveAll`, `CreateDir`, `Rename`, `Chown`, `Chtimes`, `Chmod`, `Symlink`, `Link`, `CreateSocket`), `Apply(...)` combiner.
- Dependencies: stdlib FS/syscall (`os`, `filepath`, `io`, `syscall`, `time`, `math/rand`).
- Integration role: Provides test actions consumed by `testsuite.go` and potentially snapshotter/applier tests.
- Risks:
  - `CreateSocket` is Unix-domain specific; portability constraints.
  - Random-file generation is deterministic only if caller controls seed.
  - Ordering in `Apply(...)` is strict; partial failure leaves prior ops applied.
- Study notes: File creation explicitly `Sync` + `Close` via deferred error propagation for durability in tests.

## `file_unix.go`
- Purpose: Unix-only `Applier` extensions for xattrs, symlink timestamp ops, and device nodes.
- Key symbols: `SetXAttr`, `Lchtimes` (no symlink follow), `CreateDeviceFile`, `Base` (no-op on Unix).
- Dependencies: `github.com/containerd/continuity/devices`, `github.com/containerd/continuity/sysx`, `golang.org/x/sys/unix`.
- Integration role: Enables richer POSIX metadata/device test cases where supported.
- Risks: Requires OS/filesystem capability and permissions (xattr/mknod/root); failures can be environment-driven.
- Study notes: `Lchtimes` uses `unix.UtimesNanoAt(..., AT_SYMLINK_NOFOLLOW)` for precise symlink-safe behavior.

## `file_windows.go`
- Purpose: Windows variant of platform-specific appliers and base layer setup.
- Key symbols: `SetXAttr`, `Lchtimes`, `CreateDeviceFile` return `"Not implemented"`; `Base()` creates minimal Windows system hive layout.
- Dependencies: stdlib `errors`, `os`, `time`.
- Integration role: `Base()` supports Windows container layer test preconditions; unimplemented ops document unsupported semantics.
- Risks: Any test invoking those unimplemented appliers will hard-fail; capability gap vs Unix tests.
- Study notes: `Base()` aligns with metadata exceptions listed in `compare_windows.go`.

## `mkfs_linux.go`
- Purpose: Linux-only helper to run a test function in a fresh loopback-formatted filesystem.
- Key symbols: `WithMkfs(t, f, mkfs...)` performs root check, loopback creation, `mkfs`, mount, sets `TMPDIR`, runs `f`.
- Dependencies: `testutil.RequiresRoot`, `testutil/loopback`, external commands `mkfs` and `mount`.
- Integration role: Supports filesystem-specific behavior validation under real mounted FS.
- Risks:
  - Assumes `mkfs` args are valid and non-empty (`mkfs[0]` usage).
  - Depends on host tools/root privileges; test flakiness possible in constrained CI.
- Study notes: Useful for reproducing FS-dependent metadata behavior not visible on tmpfs/default temp dirs.

## `mkfs_others.go`
- Purpose: Non-Linux stub for `WithMkfs`.
- Key symbols: `WithMkfs` unconditionally `t.Fatal("WithMkfs requires Linux")`.
- Dependencies: Build tag `//go:build !linux`.
- Integration role: Makes platform limitation explicit and prevents silent skips.
- Risks: Cross-platform test suites must guard or branch before calling.
- Study notes: Confirms mkfs-backed tests are intentionally Linux-scoped.

## `testsuite.go`
- Purpose: Defines reusable filesystem conformance test suite driven by abstract `TestApplier`.
- Key symbols:
  - `TestApplier` (`TestContext`, `Apply`).
  - `FSSuite` registering subtests (`Basic`, `Deletion`, `Update`, permissions, hardlink scenarios).
  - `makeTest` loop: apply action to system under test and local expected dir, then `CheckDirectoryEqual`.
  - Scenario fixtures: `baseApplier`, `basicTest`, `deletionTest`, `updateTest`, `directoryPermissionsTest`, `parentDirectoryPermissionsTest`, `hardlink*`.
- Dependencies: `context`, `testing`, `os`, plus all applier/diff helpers in this package.
- Integration role: Central contract test harness for implementations that apply filesystem changes (e.g., snapshot/apply pipelines).
- Risks:
  - Cleanup from `ta.Apply` is optional (`c` nil-check); implementers must manage resource lifecycle correctly.
  - Comparison semantics inherit known blind spots (xattrs/timestamps unless represented in manifest logic).
- Study notes: Test data heavily exercises hardlinks, rename/delete/recreate, and directory permission stability, making it useful as regression baseline for apply engines.

