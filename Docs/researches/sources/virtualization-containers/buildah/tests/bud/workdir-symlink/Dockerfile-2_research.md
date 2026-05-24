# Research: sources/virtualization-containers/buildah/tests/bud/workdir-symlink/Dockerfile-2

Source group: `group-027456-8085d2ff161e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/workdir-symlink/Dockerfile`

- **Purpose**: Baseline test case for `buildah bud` handling `WORKDIR` when it points to a symlink whose target directory already exists.
- **Important symbols/config**:
  - `ln -sf /var/lib/tempest /tempest`: creates `/tempest` symlink.
  - `WORKDIR /tempest`: forces later `RUN` commands to execute in symlinked path.
  - `/etc/notareal.conf` + `chmod 664`: simple state-changing operations to ensure build continues after `WORKDIR`.
- **Dependencies**:
  - Base image: `alpine`.
  - Shell/coreutils behavior inside Alpine (`mkdir`, `ln`, `touch`, `chmod`).
- **Integration role**: Acts as the “expected good path” for symlinked `WORKDIR` resolution in Buildah test coverage; likely compared with failure/edge variants (`Dockerfile-2`, `Dockerfile-3`).
- **Risks/edge cases**:
  - If builder resolves symlink incorrectly, commands may run in wrong location or fail unexpectedly.
  - Behavior can differ between strict path validation vs lazy path creation implementations.
- **Study notes**:
  - This file isolates one variable: symlink + existing target.
  - No `COPY` usage here, so it mostly validates `RUN` execution context after `WORKDIR`.

## FILE: `sources/virtualization-containers/buildah/tests/bud/workdir-symlink/Dockerfile-2`

- **Purpose**: Tests `WORKDIR` via symlink when the symlink target directory is **not pre-created**.
- **Important symbols/config**:
  - Missing `mkdir /var/lib/tempest` is the key delta from baseline.
  - `WORKDIR /tempest` followed by `COPY Dockerfile-2 ./Dockerfile-2` checks whether build context writes work in this unresolved/auto-created path scenario.
- **Dependencies**:
  - Base image: `alpine`.
  - Build context must contain `Dockerfile-2` for `COPY`.
- **Integration role**: Edge-case regression test for builder behavior around implicit directory creation through symlinked `WORKDIR`, including both `RUN` and `COPY` phases.
- **Risks/edge cases**:
  - Builder may fail on `WORKDIR` if symlink target doesn’t exist.
  - Potential mismatch between `RUN` succeeding (runtime mkdir behavior) and `COPY` failing (different path handling code path).
- **Study notes**:
  - Good candidate for validating consistency between filesystem mutation by `RUN` and file placement by `COPY`.
  - Useful for detecting implementation differences vs Docker semantics.

## FILE: `sources/virtualization-containers/buildah/tests/bud/workdir-symlink/Dockerfile-3`

- **Purpose**: Extends symlink test to nested `WORKDIR` (`/tempest/lowerdir`) and multiple `COPY` destination styles.
- **Important symbols/config**:
  - `WORKDIR /tempest/lowerdir` with missing pre-created target path.
  - `RUN mkdir -p /tempest/lowerdir` after `WORKDIR`: probes whether explicit creation after context switch affects later `COPY`.
  - Three `COPY` forms:
    - relative to `WORKDIR`: `COPY Dockerfile-3 ./Dockerfile-3`
    - symlink root target path: `COPY Dockerfile-3 /tempest/Dockerfile-3`
    - nested path: `COPY Dockerfile-3 /tempest/lowerdir/Dockerfile-3`
- **Dependencies**:
  - Base image: `alpine`.
  - Build context must contain `Dockerfile-3`.
- **Integration role**: Stresses path canonicalization and destination resolution across relative/absolute paths when `WORKDIR` traverses a symlink plus subdirectory.
- **Risks/edge cases**:
  - Incorrect symlink dereference may place files in wrong layer path.
  - Order sensitivity: `WORKDIR` before `mkdir -p` may expose builder differences in auto-creation rules.
  - Relative vs absolute `COPY` destination may diverge in buggy implementations.
- **Study notes**:
  - This is the strongest coverage file in the group for detecting subtle path-resolution regressions.
  - Compare resulting filesystem tree carefully when debugging failures (especially where each copied file lands).

