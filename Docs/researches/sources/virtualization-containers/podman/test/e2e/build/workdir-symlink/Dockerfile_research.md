# Research: sources/virtualization-containers/podman/test/e2e/build/workdir-symlink/Dockerfile

Source group: `group-034848-822ac1a2d367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/test/e2e/build/workdir-symlink/Dockerfile`

### Purpose
Minimal container build fixture to verify behavior when `WORKDIR` points to a symlink target rather than a real path directly.

### Important Symbols / Configuration
- `FROM alpine`: Uses a small base image for fast e2e test setup.
- `RUN mkdir /tmp/destination`: Creates real destination directory.
- `RUN ln -s /tmp/destination /tmp/link`: Defines symlink path used as working directory.
- `WORKDIR /tmp/link`: Core condition under test; sets working dir through symlink.
- `CMD ["echo", "hello"]`: Simple runtime command, mainly to keep image runnable.

### Dependencies
- Build-time dependency on the `alpine` image.
- Relies on Linux filesystem symlink semantics (`ln -s`).
- Consumed by Podman e2e build test harness under `test/e2e/build`.

### Integration Role
Acts as a regression/behavior test input for Podman build logic (likely around path resolution, metadata, or build step execution in symlinked `WORKDIR`).

### Risks / Edge Cases
- If base image behavior or shell tools differ, symlink creation could fail.
- Symlink handling can vary across runtimes/build engines; this fixture likely guards against those regressions.
- No explicit assertion in this file itself; correctness depends on surrounding test code.

### Study Notes
- Keep focus on `WORKDIR` symlink resolution during build and runtime.
- Compare expected behavior with equivalent Docker behavior if investigating compatibility.
- Useful as a minimal repro pattern for path/symlink-related build issues.

