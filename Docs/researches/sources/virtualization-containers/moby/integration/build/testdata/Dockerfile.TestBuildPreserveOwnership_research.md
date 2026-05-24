# Research: sources/virtualization-containers/moby/integration/build/testdata/Dockerfile.TestBuildPreserveOwnership

Source group: `group-032708-55ca444663f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/integration/build/testdata/Dockerfile.TestBuildMultiStageCopy`

- **Purpose**
  - Defines multi-stage COPY path-shape cases for build integration tests.
  - Verifies how `COPY --from=<stage>` behaves when destination is root, new directory paths, nested new directories, existing directory, and new subdirectory under existing directory.

- **Important symbols / configuration**
  - Stages: `base`, `source`, `copy_to_root`, `copy_to_newdir`, `copy_to_newdir_nested`, `copy_to_existingdir`, `copy_to_newsubdir`.
  - Setup:
    - `base` creates `/existingdir`.
    - `source` creates `/hello`.
  - Key COPY variants:
    - `/hello -> /hello`
    - `/hello -> /newdir/hello`
    - `/hello -> /newdir/newsubdir/hello`
    - `/hello -> /existingdir/hello`
    - `/hello -> /existingdir/newsubdir/hello`

- **Dependencies**
  - `busybox` image.
  - Dockerfile multi-stage build semantics (`FROM ... AS ...`, `COPY --from`).

- **Integration role**
  - Serves as deterministic fixture input for build system tests that assert destination path creation/copy behavior across stage boundaries.

- **Risks / edge cases**
  - No explicit assertions in this file; correctness depends on external test harness inspecting resulting layers/files.
  - Assumes destination parent directories are auto-created for file targets in non-existing paths.
  - If underlying builder behavior changes, this fixture can silently become stale unless test assertions are strict.

- **Study notes**
  - Useful to map expected filesystem outcomes per stage before reading test code.
  - Path intent is purely structural; content (`Hello World`) is incidental.

---

### FILE: `sources/virtualization-containers/moby/integration/build/testdata/Dockerfile.TestBuildPreserveOwnership`

- **Purpose**
  - Integration fixture for ownership semantics during `COPY --from` with and without `--chown`.
  - Tests preservation of source ownership on copied entries, non-modification of pre-existing destination ownership, and override behavior when `--chown` is supplied.

- **Important symbols / configuration**
  - Stages:
    - `source`: creates `/file`, `/dir/subdir/nestedfile` with staged ownerships (`100:200`, `101:201`, `102:202`).
    - `test_base`: pre-creates `/existingdir` tree with ownerships (`500:600`, `501:601`).
    - `copy_from`: COPY without `--chown`.
    - `copy_from_chowned`: COPY with `--chown=300:400`.
  - COPY cases:
    - `/file -> .`
    - `/dir -> /dir` (target absent initially)
    - `/dir/. -> /existingdir` (target exists)
  - Validation:
    - Large `RUN` blocks using `stat -c "%u:%g"` and fail-fast checks (`exit 1`) for each expected path ownership.

- **Dependencies**
  - `busybox` utilities: `touch`, `mkdir`, `chown`, `stat`, shell conditionals.
  - Docker builder support for `COPY --from` and `COPY --chown`.

- **Integration role**
  - Acts as executable spec for nuanced ownership behavior in copy operations, likely consumed by integration tests expecting build success/failure based on these assertions.

- **Risks / edge cases**
  - Relies on numeric UID:GID behavior; environments with differing builder/platform semantics could expose drift.
  - Semantics of copying `/dir` vs `/dir/.` are subtle and easy to regress.
  - Assertions cover selected paths only; unrelated metadata (mtime, mode bits, xattrs) is not validated here.

- **Study notes**
  - Distinguish two guarantees under test:
    - Existing destination entries keep original ownership.
    - Newly introduced entries inherit source ownership unless `--chown` forces new ownership.
  - The comments in file encode intended semantics clearly; they are part of the test contract.

