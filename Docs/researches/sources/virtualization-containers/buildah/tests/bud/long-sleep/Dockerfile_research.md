# Research: sources/virtualization-containers/buildah/tests/bud/long-sleep/Dockerfile

Source group: `group-027412-6032930c7d9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/tests/bud/long-sleep/Dockerfile`

### Purpose
This Dockerfile is a test fixture for Buildah `bud` behavior around terminating/stopping long-running build steps. It intentionally includes a slow `RUN` command so the test harness can interrupt it before completion.

### Important Symbols / Configuration
- `FROM alpine`: minimal base image to keep fixture lightweight and deterministic.
- `RUN sleep 300`: deliberate long-running step (5 minutes) to create a cancellation/timeout window.
- `RUN echo not fully killed`: sentinel step that should **not** execute if interruption works correctly.

### Dependencies
- Requires `alpine` image availability.
- Depends on Buildah test harness logic (outside this file) to trigger kill/timeout during `sleep`.
- Shell behavior is standard `/bin/sh -c` execution for `RUN` in Dockerfile semantics.

### Integration Role
Used under `tests/bud/long-sleep/`, so it likely validates that `buildah bud` correctly handles:
- cancellation signals,
- process cleanup,
- and prevention of subsequent build-step execution after forced termination.

### Risks / Edge Cases
- Timing sensitivity: if interruption is delayed/missed, build may continue and reach sentinel `echo`.
- Environment variability: slow CI/network/image pulls can affect when kill occurs relative to `sleep`.
- If test assertions only check nonzero exit without checking sentinel behavior, partial failures may be missed.

### Study Notes
- The key verification target is whether the second `RUN` is skipped after kill.
- Good companion checks in harness: exit code, logs containing interrupted `sleep`, and absence of `not fully killed` output.
- Fixture is intentionally minimal; most semantics live in the surrounding test script.

