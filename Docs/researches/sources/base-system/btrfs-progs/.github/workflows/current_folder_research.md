# Folder Research: sources/base-system/btrfs-progs/.github/workflows

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/.github/workflows/artifacts-static-build.yml`

- Status: `OK`
- Build and publish static `btrfs` binaries for x86_64 and ARM64 on pushes to `master`, with checksums as artifacts.
- - Workflow name: `Static binaries`.

### `sources/base-system/btrfs-progs/.github/workflows/codeql.yml`

- Status: `OK`
- Run GitHub CodeQL advanced security analysis for both C/C++ and Python paths on `devel` and `master`.
- - Workflow name: `CodeQL (Advanced)`.

### `sources/base-system/btrfs-progs/.github/workflows/codespell.yml`

- Status: `OK`
- Run typo detection on release-test and dedicated `codespell/**` branches.
- - Workflow name: `Codespell`.

### `sources/base-system/btrfs-progs/.github/workflows/coverage.yml`

- Status: `OK`
- Build with gcov instrumentation, run broad test suites, generate/upload lcov HTML and Codecov report.
- - Workflow name: `Code coverage tests`.

### `sources/base-system/btrfs-progs/.github/workflows/devel.yml`

- Status: `OK`
- Main development CI for `devel` and `ci/**`: multi-compiler/multi-arch builds, documentation checks, and segmented runtime test suites.
- - Workflow name: `Devel build and tests`.

### `sources/base-system/btrfs-progs/.github/workflows/extended-build.yml`

- Status: `OK`
- Run pre-release build matrix checks for various configure combinations using a dedicated helper script.
- - Workflow name: `Extended build tests`.

### `sources/base-system/btrfs-progs/.github/workflows/image-build-test.yml`

- Status: `OK`
- Validate cross-distro/backward-compatibility builds by running `test-build` inside prebuilt Docker images.
- - Workflow name: `CI image tests`.

### `sources/base-system/btrfs-progs/.github/workflows/pull-request.yml`

- Status: `OK`
- Run a simplified but meaningful build-and-test pipeline for pull requests targeting `devel` or `master`.
- - Workflow name: `Pull request build and tests`.

### `sources/base-system/btrfs-progs/.github/workflows/python.yml`

- Status: `OK`
- Validate Python bindings/build compatibility across selected Python versions.
- - Workflow name: `Python bindings tests`.

### `sources/base-system/btrfs-progs/.github/workflows/sanitize.yml`

- Status: `OK`
- Run comprehensive tests with sanitizer builds (UBSAN, ASAN, TSAN) to catch undefined behavior, memory, and threading issues.
- - Workflow name: `Sanitizer checks`.

### `sources/base-system/btrfs-progs/.github/workflows/test.yml`

- Status: `OK`
- Sandbox workflow for CI development on branch `devel-ci` with basic environment checks and a limited build path.
- - Workflow name: `Testing CI build`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
