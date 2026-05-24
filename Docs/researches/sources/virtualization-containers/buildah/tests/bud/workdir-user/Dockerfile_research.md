# Research: sources/virtualization-containers/buildah/tests/bud/workdir-user/Dockerfile

Source group: `group-027457-5426995d5c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/bud/workdir-user/Dockerfile`

**Purpose**
- Minimal test Dockerfile for `buildah bud` behavior when `USER` is set before `WORKDIR`.
- Verifies ownership/permission context of the working directory and writeability for the non-root user.

**Important symbols / configuration**
- `FROM alpine`: lightweight base image.
- `RUN adduser -D http -h /home/http`: creates user `http` with home `/home/http`.
- `USER http`: switches subsequent instructions to non-root execution.
- `WORKDIR /home/http/public`: sets current directory after user switch; may trigger directory creation semantics.
- `RUN stat -c '%u:%g %n' $PWD`: records UID:GID and path of active workdir for assertion.
- `RUN touch foobar`: confirms file creation is allowed in `$PWD`.

**Dependencies**
- Alpine userspace tools: `adduser`, `stat`, `touch`.
- Build engine behavior under test (`buildah bud`) for `USER` + `WORKDIR` interaction.

**Integration role**
- Part of Buildah test suite (`tests/bud/workdir-user`), likely used to assert parity with Dockerfile semantics for non-root workdir handling.
- Expected to provide deterministic output for harness checks (ownership/path, then successful write).

**Risks / edge cases**
- `stat -c` formatting is GNU-style; compatibility depends on Alpine’s `stat` implementation in the pinned/base image version.
- Test assumptions may break if base image changes default UID/GID behavior or `adduser` flags semantics.
- If `WORKDIR` creation ownership differs across builders, `touch foobar` may fail due to permissions.

**Study notes**
- Key behavior to confirm: whether `WORKDIR` created after `USER http` is owned/writable by `http` (or otherwise still writable).
- The `stat` line is the primary observable for ownership expectations; `touch` is functional verification.

