# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/manifest_windows.go

Source group: `group-034533-964bb02fb649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/file.go`
- **Purpose**: Defines concrete filesystem-backed `Path` implementations (`File`, `Dir`) and constructors for test temp resources.
- **Important symbols/config**:
  - `Path` interface: `Path() string`, `Remove()`.
  - `NewFile`, `NewDir`: create temp resources and apply `PathOp`s.
  - `DirFromPath`: wraps an existing directory without auto-cleanup.
  - `cleanPrefix`: normalizes prefix for OS path separator constraints (special Windows handling).
- **Dependencies**: `os`, `filepath`, `runtime`, `strings`, `gotest.tools/v3/assert`, `gotest.tools/v3/internal/cleanup`.
- **Integration role**: Entry point for test fixtures; connects runtime filesystem objects to shared `PathOp` pipeline (`applyPathOps` in `ops.go`).
- **Risks**:
  - Cleanup relies on test lifecycle hooks; `DirFromPath` is manual-cleanup only.
  - `Remove()` ignores errors, which can mask cleanup failures.
- **Study notes**: This file is the “real FS” side; compare with `path.go` where the same ops mutate manifest expectations instead of disk.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/manifest.go`
- **Purpose**: Defines manifest data model for expected filesystem state and builds manifests from real directories.
- **Important symbols/config**:
  - `Manifest{root *directory}` root tree.
  - Resource node types: `file`, `directory`, `symlink` implementing `dirEntry`.
  - `ManifestFromDir` / `manifestFromDir` / `newDirectory` recursively scan filesystem.
  - `file` includes content reader and matching flags/hooks (`ignoreCariageReturn`, `compareContentFunc`).
- **Dependencies**: `os`, `io`, `filepath`, `fmt`, `gotest.tools/v3/assert`.
- **Integration role**: “Actual-state loader” for comparisons (`report.go`) and structure mirror used by manifest builders (`path.go`).
- **Risks**:
  - Opens each file (`os.Open`) during manifest creation; many files can increase open FD pressure.
  - Typo field `ignoreCariageReturn` is API-internal but suggests maintenance hazard.
- **Study notes**: `manifestFromDir` validates path is a directory early; symlink handling preserves link target, not dereferenced content.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/manifest_unix.go`
- **Purpose**: Unix-specific manifest defaults and metadata extraction.
- **Important symbols/config**:
  - Build tag `!windows`.
  - `defaultRootDirMode = os.ModeDir|0700`.
  - `defaultSymlinkMode` default `0777`, but `darwin` override `0755`.
  - `newResourceFromInfo`: captures `mode`, `uid`, `gid` via `syscall.Stat_t`.
  - `SetMode` behavior for `filePath` / `directoryPath` (directory forces `os.ModeDir` bit).
- **Dependencies**: `os`, `runtime`, `syscall`.
- **Integration role**: Supplies platform-correct ownership/mode semantics used by manifest creation and expected manifests.
- **Risks**:
  - Direct type assertion `info.Sys().(*syscall.Stat_t)` can panic if unexpected `Sys()` payload.
- **Study notes**: This file is where UID/GID matching is enabled; Windows variant omits this.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/manifest_windows.go`
- **Purpose**: Windows-specific mode defaults and mode normalization logic.
- **Important symbols/config**:
  - `defaultRootDirMode = os.ModeDir|0777`, `defaultSymlinkMode = os.ModeSymlink|0666`.
  - `newResourceFromInfo`: mode-only resource (no uid/gid).
  - `filePath.SetMode`: maps owner bits to group/other.
  - `directoryPath.SetMode`: ignores requested mode, forces default root dir mode.
- **Dependencies**: `os`.
- **Integration role**: Prevents Unix ownership assumptions from breaking manifest comparisons on Windows.
- **Risks**:
  - Comment notes uncertainty: directory mode handling may be effectively ignored on Windows.
  - Permission mapping is lossy by design.
- **Study notes**: Combined with `report.go` symlink target lowercasing, this is key portability behavior.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/ops.go`
- **Purpose**: Defines `PathOp` mutation/composition API used both for real filesystem setup and manifest expectation setup.
- **Important symbols/config**:
  - `PathOp func(Path) error`.
  - Content ops: `WithContent`, `WithBytes`, `WithReaderContent`.
  - Metadata ops: `WithMode`, `AsUser`, `WithTimestamps`.
  - Structure ops: `WithFile`, `WithFiles`, `WithDir`, `WithSymlink`, `WithHardlink`, `FromDir`.
  - `Apply` / `applyPathOps` executor.
- **Dependencies**: `os`, `io`, `bytes`, `filepath`, `strings`, `time`, `fmt`, `gotest.tools/v3/assert`.
- **Integration role**: Core abstraction layer: same op callsite can target `File`/`Dir` (real FS) or `filePath`/`directoryPath` (manifest tree).
- **Risks**:
  - Some ops unsupported for manifest mode (`WithHardlink`, `WithTimestamps`, `FromDir`) and return runtime errors.
  - `WithReaderContent` opens file with `os.O_WRONLY` only; assumes file already exists.
  - `WithSymlink` for real FS joins both sides to root; can differ from native symlink creation expectations.
- **Study notes**: This dual-dispatch pattern (type assertions against manifest interfaces) is central to package ergonomics.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/path.go`
- **Purpose**: Manifest-side `Path` adapters and helpers for building expected trees.
- **Important symbols/config**:
  - `resourcePath` dummy `Path` for non-filesystem manifest nodes.
  - `filePath`, `directoryPath` implement manifest mutation methods used by `PathOp`s.
  - `Expected(t, ops...)`: builds a manifest root from ops.
  - Matching helpers: `MatchAnyFileContent`, `MatchContentIgnoreCarriageReturn`, `MatchExtraFiles`, `MatchFileContent`, `MatchFilesWithGlob`, `MatchAnyFileMode`.
  - Sentinel values: `anyFileContent`, `anyFile="*"`, `anyFileMode=4294967295`.
- **Dependencies**: `os`, `io`, `bytes`, `gotest.tools/v3/assert`.
- **Integration role**: Bridges generic ops (`ops.go`) to expected-state tree consumed by comparator (`report.go`).
- **Risks**:
  - Broad wildcards (`MatchExtraFiles`, `MatchAnyFileMode`, any-content) can hide real regressions.
  - Spelling inconsistency `Cariage` appears in flag naming and helper.
- **Study notes**: UID/GID defaults come from current process (`os.Getuid/Getgid`) and normalize negative IDs to `0` (Windows compatibility).

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/fs/report.go`
- **Purpose**: Performs deep equality comparison between actual directory manifest and expected manifest; formats detailed diff output.
- **Important symbols/config**:
  - `Equal(path, expected) cmp.Comparison`.
  - Recursive comparators: `eqDirectory`, `eqEntry`, `eqFile`, `eqSymlink`, `eqResource`.
  - Diff/render helpers: `diffContent`, `formatFailures`, glob support via `matchGlob`.
- **Dependencies**: `os`, `io`, `bytes`, `filepath`, `runtime`, `sort`, `strings`, `fmt`, `gotest.tools/v3/assert/cmp`, `gotest.tools/v3/internal/format`.
- **Integration role**: Assertion engine used by tests to validate filesystem fixtures created via `file.go`/`ops.go` or external directories via `ManifestFromDir`.
- **Risks**:
  - Likely bug: on actual-content read error, code appends `xErr` instead of `yErr` (`failed to read actual content` path), degrading diagnostics.
  - `eqFile` consumes and closes `ReadCloser`s; manifest file content readers are one-shot.
  - Glob matching applies only against item names in current directory level.
- **Study notes**: On Windows, symlink targets are compared case-insensitively (`strings.ToLower`), reducing false mismatches across platform behavior.

